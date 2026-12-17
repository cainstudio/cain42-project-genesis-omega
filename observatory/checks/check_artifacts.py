"""Exact checks of mathematical objects published by FunSearch and AlphaEvolve. Integer arithmetic only, standard library only.
It reads their data files and runs none of their code. A pass means the published object has the claimed property.
It does NOT reproduce the search that found the object.
usage: check_artifacts.py FUNSEARCH_CLONE ALPHAEVOLVE_RESULTS_CLONE"""
import sys,ast,json,re,itertools,collections
F,A=sys.argv[1:3]; rows=lambda p:[tuple(json.loads(l)) for l in open(f'{F}/{p}') if l.strip()]; bad=0
def say(ok,name): global bad; bad+=not ok; print('PASS' if ok else 'FAIL',name,flush=True)
# cap set: no three different points of F_3^8 on a line, which means a+b+c = 0 in every coordinate
def capset(v,n): s=set(v); return len(s)==len(v) and all(len(x)==n and set(x)<={0,1,2} for x in v) and not any(tuple(-(p+q)%3 for p,q in zip(a,b)) in s for a,b in itertools.combinations(v,2))
v=rows('cap_set/n8_size512.txt'); say(len(v)==512 and capset(v,8),'FunSearch cap set: 512 points in 8 dimensions, no three on a line')
w=list(v); w[0]=tuple(-(p+q)%3 for p,q in zip(v[1],v[2])); say(not capset(w,8),'  control: the checker rejects a copy with one point changed')
# independent set in the 4th strong power of an 11-cycle: any two points differ by at least 2 around the cycle in some coordinate
def indep(v,m,n): return len(set(v))==len(v) and all(len(x)==n and all(0<=c<m for c in x) for x in v) and all(any((p-q)%m not in(0,1,m-1) for p,q in zip(a,b)) for a,b in itertools.combinations(v,2))
v=rows('cyclic_graphs/nodes11_n4_size754.txt'); say(len(v)==754 and indep(v,11,4),'FunSearch independent set: 754 points in the 4th power of the 11-cycle')
w=list(v); w[0]=(w[1][0],w[1][1],w[1][2],(w[1][3]+1)%11); say(not indep(w,11,4),'  control: the checker rejects a copy with one point moved next to another')
# admissible set I(12,7): weight 7, all supports different, and every three vectors have a coordinate holding {0,1,2}, {0,0,1} or {0,0,2}
def admissible(v,n,k):
    if len(set(v))!=len(v) or any(len(x)!=n or not set(x)<={0,1,2} or sum(c>0 for c in x)!=k for x in v) or len({tuple(c>0 for c in x) for x in v})!=len(v): return False
    M=[[sum((x[i]==s)<<i for i in range(n)) for s in(0,1,2)] for x in v]
    for (a0,a1,a2),(b0,b1,b2) in itertools.combinations(M,2):
        # coordinates where a third vector holding 0, 1 or 2 completes an allowed triple
        z=(a0&(b1|b2))|(b0&(a1|a2))|(a1&b2)|(a2&b1); o=(a0&b0)|(a0&b2)|(a2&b0); t=(a0&b0)|(a0&b1)|(a1&b0); 
        for c0,c1,c2 in M:
            if not(c0&z or c1&o or c2&t) and (c0,c1,c2) not in((a0,a1,a2),(b0,b1,b2)): return False
    return True
v=rows('admissible_set/admissible_set_n12_w7_size792.txt'); say(len(v)==792 and admissible(v,12,7),'FunSearch admissible set I(12,7): all 792 vectors, every triple')
w=list(v); w[0]=tuple({0:0,1:2,2:1}[c] for c in v[0]); say(not admissible(w,12,7),'  control: the checker rejects a copy with one vector changed')
# tensor decompositions, scaled by 2 to whole Gaussian integers
nb=json.load(open(f'{A}/mathematical_results.ipynb'))['cells']; src=[''.join(c['source']) for c in nb]
def g(x):
    x=complex(x)*2; r=(round(x.real),round(x.imag)); assert complex(*r)==x,'entry is not a half-integer'; return r
def tensor(U,V,W,n,m,p,R):
    if [(len(X),len(X[0])) for X in(U,V,W)]!=[(n*m,R),(m*p,R),(p*n,R)]: return False
    T=collections.defaultdict(lambda:[0,0])
    for r in range(R):
        a,b,c=([(i,g(row[r])) for i,row in enumerate(X) if row[r]!=0] for X in(U,V,W))
        for i,(ar,ai) in a:
            for j,(br,bi) in b:
                xr,xi=ar*br-ai*bi,ar*bi+ai*br
                for k,(cr,ci) in c: t=T[i,j,k]; t[0]+=xr*cr-xi*ci; t[1]+=xr*ci+xi*cr
    want={(i*m+j,j*p+k,k*n+i) for i in range(n) for j in range(m) for k in range(p)}
    return {q for q,t in T.items() if t!=[0,0]}==want and all(T[q]==[8,0] for q in want)
seen=0
for i,s in enumerate(src):
    h=re.match(r'##\s*Rank-(\d+) decomposition of <(\d),(\d),(\d)>',s)
    if not h or 'np.array' not in src[i+1]: continue
    R,n,m,p=map(int,h.groups()); lit=src[i+1].split('=',1)[1]; lit=re.sub(r',\s*dtype=np\.\w+','',lit).replace('np.array','')
    U,V,W=ast.literal_eval(lit.strip()); seen+=1
    say(tensor(U,V,W,n,m,p,R),f'AlphaEvolve: {n}x{m} times {m}x{p} matrices in {R} multiplications (school method {n*m*p})')
    if (n,m,p)==(4,4,4): U=[list(r) for r in U]; U[0][0]+=0.5; say(not tensor(U,V,W,n,m,p,R),'  control: the checker rejects a copy with one number changed')
say(seen>0,f'{seen} decompositions found in the notebook'); sys.exit(bool(bad))
