"""Exact sign-flip p values (all 2^24 sign patterns) for the IMPROVER-1 tests, in place of random draws. Written AFTER the scores were opened; it changes no verdict.
usage: exact.py SCOREFILE...   lines: seed name kind score (either scoring)"""
import sys,collections,statistics as st,numpy as np
D=collections.defaultdict(lambda:collections.defaultdict(list))
for f in sys.argv[1:]:
    for l in open(f):
        t=l.split()
        if len(t)==4:D[t[1].split('.')[0]][int(t[0]),int(t[2])].append(float(t[3]))
S=sorted({s for s,_ in D['I0']});val=lambda n,s,K:st.mean(st.mean(D[n][s,k]) for k in K)*100
def exact(x):
    x=np.array(x);h=len(x)//2
    def f(y):
        o=np.zeros(1)
        for v in y:o=np.concatenate([o+v,o-v])
        return o
    a=f(x[:h]);b=np.sort(f(x[h:]));return float((len(b)-np.searchsorted(b,x.sum()-1e-9-a)).sum()/2**len(x))
P,X=(0,1),(2,3,4)
for F in ([('C1','CAPH','CAP0',P)],[('P1','CAP8','CAP0',P),('P2','CAP8','CAPF',P)],[('S1','A8','I0',P),('S2','A8','I0',X),('S3','CAP8','CAP0',X),('S4','A8','F8',P),('S5','CAP8','CAP4',P),('S6','CAP8','LONG',P)]):
    R=[]
    for n,a,b,K in F:x=[val(a,s,K)-val(b,s,K) for s in S];R.append((n,st.mean(x),exact(x)))
    adj={};m=0
    for r,i in enumerate(sorted(range(len(R)),key=lambda i:R[i][2])):m=max(m,min(1,R[i][2]*(len(R)-r)));adj[i]=m
    for i,(n,v,p) in enumerate(R):print(f'{n} mean {v:+.4f}  exact p {p:.5f}  corrected {adj[i]:.5f}')
