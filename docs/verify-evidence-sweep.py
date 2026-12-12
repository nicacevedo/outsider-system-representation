"""Prospective sensor design and misspecification sweep. Python + NumPy.
All results are finite synthetic enumerations, not empirical frequencies.
"""
from itertools import product, combinations
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from runpy import run_path
import numpy as np

m=run_path(str(Path(__file__).with_name('verify-sweep.py')))
dot,baseline,worlds,exchange,separate=(m[k] for k in ('dot','baseline','worlds','exchange','separate'))
N=4; B=(6,7)
S=tuple(tuple(tuple((t,(1 if (i<2)==(k==0) else 2)+t,2 if (i<2)==(k==0) else 1,(8 if (i<2)==(k==0) else 4)+3*t) for t in (0,1)) for i in range(N)) for k in (0,1))
TESTS=('C','R','K','L0','L1','L2','L3'); COST=(2,1,2,1,1,1,1)
W=tuple(product(range(2),product(range(2),repeat=N),(-1,0,1)))


def obs(w,e):
    k,t,b=w
    if e=='C': return sum(t)+b
    if e=='R': return b
    if e=='K': return k
    return t[int(e[-1])]+k


def model(T,y,bound):
    d=dict(zip(T,y)); E=[]
    biases=(d['R'],) if 'R' in d else tuple(range(-bound,bound+1))
    biases=tuple(b for b in biases if abs(b)<=bound)
    for k in (0,1):
        if 'K' in d and d['K']!=k: continue
        factors=tuple(tuple(s for s in S[k][i] if 'L'+str(i) not in d or s[0]+k==d['L'+str(i)]) for i in range(N))
        if not all(factors) or not biases: continue
        L,U=(max(0,d['C']-max(biases)),min(N,d['C']-min(biases))) if 'C' in d else (0,N)
        if max(L,sum(min(s[0] for s in T) for T in factors))<=min(U,sum(max(s[0] for s in T) for T in factors)):
            E.append((factors,L,U))
    return tuple(E)


@lru_cache(None)
def evaluate(E):
    val,W0,A,safe,reg,gain=baseline(E,B)
    i=int(np.flatnonzero(safe & (reg==val))[0]); a=tuple(map(int,A[i]))
    targets=(tuple(w[0][1] for w in W0),tuple(w[0][3] for w in W0),tuple(map(int,gain)))
    ranges=tuple((min(z),max(z)) for z in targets)
    return (val,)+tuple(F(h-l,2) for l,h in ranges),a,ranges,tuple(zip(*targets))


def prospective():
    rows=[]; checks=0; incoherent=0; nsets=set()
    for n in range(len(TESTS)+1):
        for T in combinations(TESTS,n):
            cells={}
            for w in W: cells.setdefault(tuple(obs(w,e) for e in T),[]).append(w)
            vals=[]
            for y,C in cells.items():
                E=model(T,y,1); assert E
                actual={tuple(S[k][i][t[i]] for i in range(N)) for k,t,b in C}
                assert set(worlds(E))==actual
                v,a,ranges,joint=evaluate(E); vals.append(v); checks+=1; nsets.add(E)
                mid=tuple(F(l+h,2) for l,h in ranges)
                if mid not in joint: incoherent+=1
            value=tuple(max(v[j] for v in vals) for j in range(4))
            rows.append((sum(COST[TESTS.index(e)] for e in T),T,value,len(cells)))
    lookup={T:v for c,T,v,n in rows}
    assert lookup[TESTS]==(0,0,0,0)
    for c,T,v,n in rows:
        for e in TESTS:
            if e not in T:
                T1=tuple(x for x in TESTS if x in T or x==e)
                assert all(a>=b for a,b in zip(v,lookup[T1]))
    print('designs',len(rows),'cells',checks,'distinct modeled posteriors',len(nsets),'midpoint outside joint target tuple',incoherent)
    for T in ((),('C',),('R',),('K',),('C','R'),('C','K'),('C','R','K'),('L0','L1','L2','L3'),TESTS):
        print('design',T,'loss',lookup[T])
    for tol in ((30,1,4,4),(15,0,4,3),(10,0,0,2),(0,0,0,0)):
        feasible=[(c,T,v) for c,T,v,n in rows if all(x<=y for x,y in zip(v,tol))]
        print('contract',tol,'best',min(feasible) if feasible else None)
    # Cross-check exact witness master on every distinct posterior in selected designs.
    for T in ((),('C','R'),('C','K'),('C','R','K')):
        for y in {tuple(obs(w,e) for e in T) for w in W}:
            E=model(T,y,1); assert exchange(E,B)[0]==evaluate(E)[0][0]
    return rows


def stress():
    # Independent evaluator uses true mechanism and bias. Vary the assumed
    # bound without changing the stress population: 32 mechanisms x 5 biases.
    X=tuple(product(range(2),product(range(2),repeat=N),range(-2,3)))
    for T in (('C',),('C','K'),('C','R','K')):
        for bound in (0,1,2):
            issue=excluded=unsafe=false=0; maxreg=0
            for k,t,b in X:
                w=tuple(S[k][i][t[i]] for i in range(N)); E=model(T,tuple(obs((k,t,b),e) for e in T),bound)
                if not E: continue
                issue+=1; excluded+=w not in worlds(E)
                val,a,ranges,joint=evaluate(E)
                true=((tuple((s,) for s in w),0,N),)
                gain=int(baseline(true,B)[5][0]); targets=(w[0][1],w[0][3],gain)
                safe=all(dot([s[j+1] for s in w],a)<=B[j] for j in range(2))
                unsafe+=not safe
                r=separate(true,B,a,2)[0] if safe else None
                if safe: maxreg=max(maxreg,r)
                invalid=(not safe or r>val[0] or any(not l<=x<=h for x,(l,h) in zip(targets,ranges)))
                false+=invalid
                if w in worlds(E): assert not invalid
            assert false<=excluded<=issue
            if bound==2: assert issue==len(X) and false==excluded==unsafe==0
            print('stress',T,'bound',bound,'population',len(X),'issued/excluded/unsafe/invalid',issue,excluded,unsafe,false,'max feasible regret',maxreg)


def aggregate_stress():
    # Same marginal sets, one high-consumption module versus arbitrary count.
    for n in (4,6,8):
        S0=tuple(((0,1,1,4),(1,2,1,4)) for i in range(n)); B0=(n+1,n)
        exact=((S0,1,1),); rectangle=((S0,0,n),)
        a=(1,)*n
        assert separate(exact,B0,a,0)[0]==n+1 and separate(rectangle,B0,a,0)[0]==2*n
        ve,ae,_=exchange(exact,B0); vr,ar,_=exchange(rectangle,B0)
        actual=separate(exact,B0,ar,2)[0]
        assert ve<=actual<=vr
        print('aggregate stress',n,'exact/rect actual/rect UB',ve,actual,vr,'actions',ae,ar)


if __name__=='__main__':
    prospective(); stress(); aggregate_stress(); print('All evidence-sweep assertions passed.')
