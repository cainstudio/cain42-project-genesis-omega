"""Scores tuned policies on feeders never used for tuning. usage: test.py FIRSTSEED N FILE...  (generated test feeders have seeds >= 1.5e9; practice streams stay below 1e9)"""
import sys, numpy as np
sys.path.insert(0,'/app'); sys.path.insert(0,'/s')
import selfcheck as C, solver as S, gen
B=gen.Bank('/app/data/practice/instances.json'); a,n=int(sys.argv[1]),int(sys.argv[2]); assert a>=1500000000
pol={'START_0':S.DEFAULT}
for f in sys.argv[3:]:
    p=open(f).read().split('\t'); pol[p[0]+'_'+p[1]]=[float(x) for x in p[5].strip().strip(',').split(',')]
for k in list(range(a,a+n))+list(range(-12,0)):
    r=B.d[-k-1] if k<0 else B.make(k); f={x:y for x,y in r.items() if x!='truth'}
    for nm,g in pol.items():
        try: s=C.score_instance(r,C.validate_pred(C.serialize_pred(S.calibrate(f,g)),f))
        except Exception as e: s=dict(score=0,phase_score=0,imp_score=0,tap_score=0)
        print(nm,k,*('%.5f'%s[q] for q in('score','phase_score','imp_score','tap_score')),sep='\t',flush=True)
