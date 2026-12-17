"""Extra practice feeders in the benchmark's format. Built only from the public practice fleet and data card.
Load and source series are resampled from the practice fleet; networks, errors and noise are drawn fresh."""
import json, numpy as np, solver as S
class Bank:
    def __init__(s, path):
        d = json.load(open(path))["instances"]; s.d = d; s.sh = []; s.gen = []
        for r in d:
            met = r["meter_load_idx"]; pm = np.array(r["meter_p"]); own = []
            for k, i in enumerate(met):
                l = r["loads"][i]
                if l["pv_kw"] == 0: own.append(pm[k] / l["mean_kw"])
            s.sh.append(np.clip(np.array(own), 0, None)); av = s.sh[-1].mean(0)
            g = [(r["loads"][i]["mean_kw"] * av - pm[k]) / r["loads"][i]["pv_kw"] for k, i in enumerate(met) if r["loads"][i]["pv_kw"] > 0]
            s.gen.append(np.clip(np.median(g, 0), 0, None) if g else None)
        s.gen = [g if g is not None else s.gen[(i + 1) % len(d)] for i, g in enumerate(s.gen)]
    def make(s, seed):
        g = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261217, int(seed)]))); r0 = s.d[g.integers(12)]
        order = r0["catalog_order"]; nt = int(g.integers(4, 6)); segs = []
        def add(a, b, lo, hi): segs.append(dict(id=len(segs), fb=a, tb=b, km=round(float(g.uniform(.41, 1.2)), 3), rec_code=order[int(g.integers(lo, hi + 1))]))
        for i in range(nt): add(f"t{i}", f"t{i+1}", 0, 2)
        for j, b in enumerate(sorted(g.choice(np.arange(1, nt + 1), int(g.integers(2, 4)), replace=False))):
            add(f"t{b}", f"l{j}_0", 2, 4)
            if g.random() < .6: add(f"l{j}_0", f"l{j}_1", 2, 4)
        buses = [e["tb"] for e in segs]; w = np.array([1. if b[0] == "t" else 1.6 for b in buses]); L = int(g.integers(27, 35))
        sb = int(g.integers(12)); SH = s.sh[sb]; T = r0["T"]; loads = []; P = np.zeros((L, T)); met = []
        allkw = [l["mean_kw"] for r in s.d for l in r["loads"]]; allpf = [l["pf"] for r in s.d for l in r["loads"]]; pvr = g.uniform(.03, .22)
        tp = g.permutation(np.arange(L) % 3)
        for i in range(L):
            kw = float(g.choice(allkw)); pv = round(kw * float(g.uniform(.8, 1.5)), 2) if g.random() < pvr else 0.
            bank = s.sh[int(g.integers(12))] if g.random() < .5 else SH
            P[i] = kw * np.roll(bank[int(g.integers(len(bank)))], 0) - pv * s.gen[sb]
            m = bool(g.random() < .82); loads.append(dict(bus=str(g.choice(buses, p=w / w.sum())), gis_phase=int(tp[i]), mean_kw=kw, pf=float(g.choice(allpf)), metered=m, pv_kw=pv))
            if m: met.append(i)
        for i in g.choice(L, int(round(L * .14)), replace=False): loads[i]["gis_phase"] = int((tp[i] + g.integers(1, 3)) % 3)
        code = [e["rec_code"] for e in segs]
        for i in g.choice(len(segs), int(g.integers(1, 3)), replace=False):
            k = order.index(code[i]); o = [q for q in (k - 1, k + 1) if 0 <= q < len(order)]; code[i] = order[int(g.choice(o))]
        com = float(g.uniform(.85, 1.1)); scale = (com * np.exp(g.normal(0, .045, len(segs)))).round(4).tolist(); tap = int(g.integers(4, 9) * g.choice([-1, 1]))
        rec = dict(id=f"g{seed}", kv_ll=r0["kv_ll"], segments=segs, catalog=r0["catalog"], catalog_order=order, reg=r0["reg"], loads=loads, T=T, meter_load_idx=met, noise=r0["noise"])
        H = np.array(s.d[int(g.integers(12))]["head_v"]); n = S.Net(rec); V = n.sim(P, tp, np.array([order.index(c) for c in code]), np.array(scale), tap, H, 5)
        rec["meter_v"] = (V[n.lbus[met], tp[met]] + g.normal(0, .0015, (len(met), T))).round(5).tolist()
        rec["meter_p"] = (P[met] * (1 + g.normal(0, .01, (len(met), T)))).round(3).tolist()
        rec["head_v"] = (H + g.normal(0, s.hn, T)).round(5).tolist(); rec["head_p"] = (P.sum(0) * 1.015 * (1 + g.normal(0, .01, T))).round(2).tolist()
        rec["truth"] = dict(phase=[int(x) for x in tp], code=code, scale=scale, tap_steps=tap); return rec
    hn = .0006
