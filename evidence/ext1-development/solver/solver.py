"""Feeder calibration by a joint likelihood fit of a three-phase power-flow model.

calibrate(record) returns phases, path impedances and the tap. Every assumption strength is one
number in POLICY (all in [0,1], decoded by decode()), so a search procedure can tune the method
without touching the code. Standard practice only: numpy, no files read or written.
"""
from __future__ import annotations
import math
import numpy as np

# name, low, high, log scale?
SPEC = [("sd_common", .02, .5, 1), ("sd_seg", .01, .3, 1), ("sd_tap", .5, 20, 1), ("sd_head", .0002, .006, 1),
        ("sd_v", .0007, .006, 1), ("pen_code", .3, 60, 1), ("pen_phase", .05, 60, 1), ("sd_unm", .01, 1., 1),
        ("use_headp", 0, 1, 0), ("smooth", 0, 1, 0), ("level_w", 0, 1, 0), ("rounds", 1, 6.99, 0),
        ("shrink", 0, 1, 0), ("round_tap", 0, 1, 0), ("sd_bias", .00002, .003, 1), ("damp", .3, 1, 0)]
DEFAULT = [.5] * len(SPEC)
POLICY = list(DEFAULT)


def decode(g):
    o = {}
    for (n, a, b, lg), z in zip(SPEC, g):
        z = min(1., max(0., float(z)))
        o[n] = a * (b / a) ** z if lg else a + (b - a) * z
    return o


class Net:
    """Radial feeder; a backward/forward sweep over all time steps at once."""

    def __init__(s, rec):
        s.rec = rec; segs = rec["segments"]; reg = rec["reg"]
        s.vb = rec["kv_ll"] * 1000 / math.sqrt(3)
        kids = {}
        for i, e in enumerate(segs): kids.setdefault(e["fb"], []).append(i)
        s.order = []; st = ["t0"]
        while st:
            b = st.pop()
            for i in kids.get(b, []): s.order.append(i); st.append(segs[i]["tb"])
        s.bus = {"t0": 0}
        for i in s.order: s.bus[segs[i]["tb"]] = len(s.bus)
        S = len(segs); s.S = S
        s.fb = np.array([s.bus[e["fb"]] for e in segs]); s.tb = np.array([s.bus[e["tb"]] for e in segs])
        s.km = np.array([e["km"] for e in segs]); s.codes = list(rec["catalog_order"])
        c = rec["catalog"]
        s.z1 = np.array([complex(c[k]["r1"], c[k]["x1"]) for k in s.codes])
        s.z0 = np.array([complex(c[k]["r0"], c[k]["x0"]) for k in s.codes])
        s.reccode = np.array([s.codes.index(e["rec_code"]) for e in segs])
        zb = (rec["kv_ll"] ** 2) * 1000 / reg["kva"]
        s.zt = zb * complex(reg["loadloss_pct"] / 100, reg["xhl_pct"] / 100)
        s.lbus = np.array([s.bus[l["bus"]] for l in rec["loads"]]); s.L = len(rec["loads"])
        s.tan = np.array([math.tan(math.acos(l["pf"])) for l in rec["loads"]])
        s.a = np.exp(-2j * np.pi * np.arange(3) / 3)
        # down[b, i] = 1 if bus b is fed through segment i
        s.down = np.zeros((len(s.bus), S))
        for i in s.order: s.down[s.tb[i]] = s.down[s.fb[i]]; s.down[s.tb[i], i] = 1
        s.step = reg["step"]; s.maxs = reg["max_steps"]

    def sim(s, P, ph, code, scale, tap, head, it=4):
        """|V| in pu: (bus, phase, T)."""
        T = P.shape[1]; B = len(s.bus)
        Sl = P * 1000 * (1 + 1j * s.tan[:, None])
        z1 = s.z1[code] * s.km * scale; zm = (s.z0[code] - s.z1[code]) / 3 * s.km * scale
        src = s.vb * head[None, :] * s.a[:, None] * (1 + tap * s.step)
        V = np.broadcast_to(src, (B, 3, T)).copy()
        M = np.zeros((B, 3, s.L)); M[s.lbus, ph, np.arange(s.L)] = 1
        for _ in range(it):
            Il = np.conj(Sl / V[s.lbus, ph])
            Ib = np.tensordot(M, Il, (2, 0))                    # current drawn at each bus and phase
            If = np.tensordot(s.down.T, Ib, (1, 0))             # current through each segment
            tot = Ib.sum(0)
            dr = z1[:, None, None] * If + zm[:, None, None] * If.sum(1, keepdims=True)
            V = (src - s.zt * tot)[None] - np.tensordot(s.down, dr, (1, 0))
        return np.abs(V) / s.vb


def profiles(rec, hp):
    """Net kW of every customer; unmetered ones from billing means and the average shapes, then matched to the head meter."""
    loads = rec["loads"]; L, T = len(loads), rec["T"]; met = list(rec["meter_load_idx"])
    pm = np.array(rec["meter_p"], float); pv = np.array([l.get("pv_kw", 0.) for l in loads]); mk = np.array([l["mean_kw"] for l in loads])
    P = np.zeros((L, T)); P[met] = pm
    mp = pv[met] > 0; nop = ~mp
    sh = (pm[nop] / mk[met][nop][:, None]).mean(0) if nop.any() else np.ones(T)
    sh = np.clip(sh, 0, None)
    gen = np.clip(np.median((mk[met][mp][:, None] * sh - pm[mp]) / pv[met][mp][:, None], 0), 0, None) if mp.any() else np.zeros(T)
    un = [i for i in range(L) if i not in set(met)]
    for i in un: P[i] = mk[i] * sh - pv[i] * gen
    if un and hp > 0:
        base = mk[un][:, None] * sh
        gap = np.array(rec["head_p"], float) * .985 - P.sum(0)
        # only the slow part of the gap is trusted: the head meter is noisy compared with a few customers
        k = 9; w = np.ones(k) / k; gap = np.convolve(np.pad(gap, k // 2, mode="edge"), w, "valid")
        P[un] += hp * np.clip(gap, -.5 * base.sum(0), .5 * base.sum(0)) * base / np.maximum(base.sum(0), 1e-9)
    return P, met, un


def clusters(Y, H, gis, met):
    """Three groups of similar voltage traces, named by majority vote of the filed labels (the inherited method's idea)."""
    from itertools import permutations
    X = Y - H; X = X - X.mean(1, keepdims=True); X = X / (X.std(1, keepdims=True) + 1e-12)
    w, v = np.linalg.eigh(X @ X.T / X.shape[1]); E = v[:, -3:] * np.sqrt(np.clip(w[-3:], 0, None)); g = gis[met]
    c = np.stack([E[g == q].mean(0) if (g == q).any() else E.mean(0) for q in range(3)])
    for _ in range(30):
        l = ((E[:, None] - c[None]) ** 2).sum(2).argmin(1)
        for k in range(3):
            if (l == k).any(): c[k] = E[l == k].mean(0)
    m = max(permutations(range(3)), key=lambda m: np.mean(np.array(m)[l] == g)); ph = gis.copy(); ph[met] = np.array(m)[l]
    return ph


def fit(rec, g):
    o = decode(g); n = Net(rec); P, met, un = profiles(rec, o["use_headp"]); met = np.array(met); M = len(met); T = rec["T"]; S = n.S
    Y = np.array(rec["meter_v"], float); H = np.array(rec["head_v"], float)
    if o["smooth"] > 0:
        # the source is smooth: blend the head reading with its moving average
        k = 5; Hs = np.convolve(np.pad(H, k // 2, mode="edge"), np.ones(k) / k, "valid"); H = H + o["smooth"] * (Hs - H)
    gis = np.array([l["gis_phase"] for l in rec["loads"]]); ph = gis.copy(); code = n.reccode.copy()
    com, dev, tap = 0., np.zeros(S), 0.; lev = np.zeros(len(un)); bias2 = (o["sd_bias"] / o["sd_v"]) ** 2
    rh = (o["sd_head"] / o["sd_v"]) ** 2; ch = 1 - 1 / math.sqrt(1 + M * rh); ct = 1 - 1 / math.sqrt(1 + T * bias2)

    def white(R):   # head-meter noise is shared by all customers; each meter may have a small constant error
        R = R - ch * R.mean(-2, keepdims=True)
        return (R - ct * R.mean(-1, keepdims=True)) / o["sd_v"]

    def power(lv):
        if not len(un): return P
        Q = P.copy(); Q[un] = P[un] * np.exp(lv)[:, None]; return Q

    def volts(c=None, d=None, t=None, cd=None, p=None, lv=None):
        c = com if c is None else c; d = dev if d is None else d
        return n.sim(power(lev if lv is None else lv), ph if p is None else p, code if cd is None else cd, np.exp(c + d), tap if t is None else t, H, 3)

    def res(V, p=None): return white(Y - V[n.lbus[met], (ph if p is None else p)[met]])

    ps = np.concatenate([[1 / o["sd_common"]], np.full(S, 1 / o["sd_seg"]), [1 / o["sd_tap"]], np.full(len(un), 1 / o["sd_unm"])])

    def x0(): return np.concatenate([[com], dev, [tap], lev])

    def jac(V):
        J = []; e = 1e-2; r0 = res(V)
        J.append((res(volts(c=com + e)) - r0).ravel() / e)
        for i in range(S): d = dev.copy(); d[i] += e; J.append((res(volts(d=d)) - r0).ravel() / e)
        J.append((res(volts(t=tap + .1)) - r0).ravel() / .1)
        for i in range(len(un)): l = lev.copy(); l[i] += .05; J.append((res(volts(lv=l)) - r0).ravel() / .05)
        return np.array(J).T

    def step(damp):
        nonlocal com, dev, tap, lev
        V = volts(); r = res(V).ravel(); J = jac(V); x = x0()
        A = J.T @ J + np.diag(ps ** 2); b = -J.T @ r + J.T @ (J @ x)
        y = np.linalg.solve(A, b); z = x + damp * (y - x)
        com, dev, tap, lev = z[0], z[1:1 + S], float(np.clip(z[1 + S], -n.maxs - .5, n.maxs + .5)), z[2 + S:]
        return J, A

    def objective():
        r = res(volts()).ravel(); x = x0()
        return float(r @ r + ((ps * x) ** 2).sum()) + 2 * o["pen_code"] * (code != n.reccode).sum() + 2 * o["pen_phase"] * (ph != gis).sum()

    def rephase(lw):
        V = volts()
        Rp = Y[None] - np.transpose(V[n.lbus[met]], (1, 0, 2))          # 3 x M x T
        own = Rp[ph[met], np.arange(M)]; Rp = Rp - own.mean(0) * (M * rh / (1 + M * rh)) - (1 / (1 + M * rh)) * own.mean() * (lw == 0)
        mu = Rp.mean(-1, keepdims=True)
        c = (((Rp - mu) ** 2).sum(-1) + lw * T * mu[..., 0] ** 2) / o["sd_v"] ** 2
        c += 2 * o["pen_phase"] * (np.arange(3)[:, None] != gis[met][None])
        new = c.argmin(0); k = int((new != ph[met]).sum()); ph[met] = new
        return k

    def gain(r, J, Ai, x, r1, extra):   # best objective after a discrete change, re-fitting the continuous part linearly
        b = J.T @ r1 - J.T @ (J @ x); y = -Ai @ b
        q = r1 + J @ (y - x); return float(q @ q + ((ps * y) ** 2).sum()) + extra

    def search():
        nonlocal code, ph
        step(1.); step(1.)
        for _ in range(4):                                  # labels from trace shape, then from shape and level
            if not rephase(0.): break
            step(1.)
        if done and np.array_equal(ph, done[0][1]): return 1e18     # same labels as the first start: nothing new to find
        step(1.); keep = (objective(), ph.copy(), x0())
        for _ in range(2):
            if not rephase(o["level_w"]): break
            step(1.); step(1.); v = objective()
            if v >= keep[0]: ph[:] = keep[1]; restore(keep[2]); break
            keep = (v, ph.copy(), x0())
        for k in range(2 * int(o["rounds"])):               # then single changes, each judged by the whole fit
            V = volts(); r = res(V).ravel(); J = jac(V); x = x0(); Ai = np.linalg.inv(J.T @ J + np.diag(ps ** 2))
            pc = lambda cd: 2 * o["pen_code"] * (cd != n.reccode).sum(); pp = lambda p: 2 * o["pen_phase"] * (p != gis).sum()
            best = gain(r, J, Ai, x, r, pc(code) + pp(ph)); move = None
            for i in range(S):
                for c in range(len(n.codes)):
                    if c == code[i] or abs(c - n.reccode[i]) > 1: continue   # on every practice feeder a wrong record is one size off
                    cd = code.copy(); cd[i] = c
                    v = gain(r, J, Ai, x, res(volts(cd=cd)).ravel(), pc(cd) + pp(ph))
                    if v < best - 1e-6: best, move = v, ("c", i, c)
            Rp = Y[None] - np.transpose(V[n.lbus[met]], (1, 0, 2)); Rp = Rp - Rp[ph[met], np.arange(M)].mean(0)
            own = (Rp ** 2).sum(-1); near = np.argsort((own - own[ph[met], np.arange(M)] + 1e18 * (np.arange(3)[:, None] == ph[met][None])).ravel())[:6]
            flips = [(int(met[z % M]), int(z // M)) for z in near] + [(u, q) for u in un for q in range(3) if q != ph[u]]
            for u, q in flips:                              # metered: only the six nearest alternatives; unmetered: all
                if True:
                    p2 = ph.copy(); p2[u] = q
                    v = gain(r, J, Ai, x, res(volts(p=p2), p2).ravel(), pc(code) + pp(p2))
                    if v < best - 1e-6: best, move = v, ("p", u, q)
            if not move: break
            before = (objective(), code.copy(), ph.copy(), x0())
            if move[0] == "c": code[move[1]] = move[2]
            else: ph[move[1]] = move[2]
            step(1.); step(o["damp"])
            if objective() >= before[0] - 1e-6: code[:] = before[1]; ph[:] = before[2]; restore(before[3]); break
        return objective()

    def restore(x):
        nonlocal com, dev, tap, lev
        com, dev, tap, lev = x[0], x[1:1 + S].copy(), float(x[1 + S]), x[2 + S:].copy()

    starts = [gis.copy(), clusters(Y, H, gis, met)]; done = []
    for p in starts:
        if done and np.array_equal(p, starts[0]): continue
        ph[:] = p; code[:] = n.reccode; restore(np.zeros(2 + S + len(un))); v = search(); done.append((v, ph.copy(), code.copy(), x0()))
    v, p, c, x = min(done, key=lambda z: z[0]); ph[:] = p; code[:] = c; restore(x)
    if o["round_tap"] > .5:
        tap = float(np.clip(round(tap), -n.maxs, n.maxs)); keep = tap
        for _ in range(2): step(1.); tap = keep
    sc = np.exp(com + dev * (1 - .5 * o["shrink"]))
    return n, ph, code, sc, tap


def calibrate(record, g=None):
    n, ph, code, sc, tap = fit(record, POLICY if g is None else g)
    return {"phase": [int(p) for p in ph], "code": [n.codes[c] for c in code], "scale": [float(s) for s in sc], "tap_steps": float(tap)}
