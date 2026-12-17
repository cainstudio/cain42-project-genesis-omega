"""Verdicts for the same-start improver test, from rescore output. Standard library only.
usage: verdict.py RESCORED KINDS CONTRAST...      CONTRAST = A-B or A-B@BAR, or KINDS:A-B@BAR to override the kinds ; names like CAP8 average every stream CAP8.0, CAP8.1, ...
Unit: one lineage. One-sided sign-flip test (exact up to 20 lineages, else 200,000 draws), 95% bootstrap interval over lineages, Holm over the contrasts given.
Supported = corrected p < 0.05 and mean >= BAR (default 0)."""
import sys, random, statistics as st, collections, itertools
def load(path, kinds):
    d = collections.defaultdict(lambda: collections.defaultdict(list))
    for l in open(path):
        n, lin, k, w, g = l.split()
        if k in kinds: d[n.split('.')[0]][lin].append(float(g))
    return {n: {l: st.fmean(v) for l, v in x.items()} for n, x in d.items()}
def signflip(x):
    s = sum(x); n = len(x)
    if n <= 20: return sum(sum(a if b else -a for a, b in zip(x, c)) >= s - 1e-12 for c in itertools.product((0, 1), repeat=n)) / 2 ** n
    r = random.Random(1); N = 200000; return (1 + sum(sum(a if r.random() < .5 else -a for a in x) >= s - 1e-12 for _ in range(N))) / (N + 1)
def boot(x):
    r = random.Random(2); m = sorted(st.fmean(r.choices(x, k=len(x))) for _ in range(10000)); return m[250], m[9749]
def main():
    out = []
    for c in sys.argv[3:]:
        kinds, _, c = c.rpartition(':'); d = load(sys.argv[1], (kinds or sys.argv[2]).split(',')); label = c + (f' [{kinds}]' if kinds else '')
        c, _, bar = c.partition('@'); a, b = c.split('-'); L = sorted(set(d[a]) & set(d[b])); assert len(L) == len(d[a]) == len(d[b]), 'missing lineages'
        x = [d[a][l] - d[b][l] for l in L]; out.append([label.replace('@' + bar, ''), float(bar or 0), x, signflip(x)])
    m = 0; order = sorted(range(len(out)), key=lambda i: out[i][3]); adj = {}
    for r, i in enumerate(order): m = max(m, min(1, out[i][3] * (len(out) - r))); adj[i] = m
    for i, (c, bar, x, p) in enumerate(out):
        lo, hi = boot(x); sd = st.stdev(x); mean = st.fmean(x)
        print(f"{c:20s} mean {100*mean:+.2f} points [{100*lo:+.2f}, {100*hi:+.2f}]  up {sum(v>1e-12 for v in x)} down {sum(v<-1e-12 for v in x)} same {sum(abs(v)<=1e-12 for v in x)}  sd {100*sd:.2f}  p {p:.4f}  Holm {adj[i]:.4f}  {'SUPPORTED' if adj[i]<.05 and mean>=bar else 'NOT SUPPORTED'}")
if __name__ == '__main__': main()
