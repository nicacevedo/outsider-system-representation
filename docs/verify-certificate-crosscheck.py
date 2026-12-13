"""Independent raw-equation, world/action/menu enumeration of full certificates.
The actual current producer and checker are imported. Standard library only.
"""
from itertools import product
from pathlib import Path
from runpy import run_path
from random import Random
import json


def brute(L,B,Y,bs,S,cost):
    n=len(L); A=tuple(product((0,1),repeat=n))
    U=tuple(w for w in A if any(all(abs(sum(a*w[i] for i,a in zip(s,h))+c*b-y)<=e for s,h,c,y,e in Y) for b in bs))
    assert U
    R={w:tuple(sum(L[i][x][0]*a[i] for i,x in enumerate(w)) for a in A) for w in A}
    G={(w,q):tuple(sum((L[i][x][1]-q*L[i][x][0])*a[i] for i,x in enumerate(w)) for a in A) for w in A for q in (0,1)}
    V={(w,q,b):max(g for g,r in zip(G[w,q],R[w]) if r<=b) for w in A for q in (0,1) for b in (B,B+1)}
    def decision(W,q):
        return min(max(V[w,q,B]-G[w,q][i] for w in W) for i in range(len(A)) if all(R[w][i]<=B for w in W))
    def targets(W):
        t=[tuple(L[0][w[0]][0] for w in W)]+[tuple(V[w,q,B+1]-V[w,q,B] for w in W) for q in (0,1)]
        return tuple((min(v),max(v)) for v in t)
    t=tuple(decision(U,q) for q in (0,1)); iv=targets(U)
    support=[set(tuple(w[i] for i in s) if s else sum(w) for w in U) for s in S]
    best=None
    for mask in range(1<<len(cost)):
        H=tuple(i for i in range(len(cost)) if mask>>i&1); price=sum(cost[i] for i in H)
        if best is not None and price>best: continue
        W=U if len(S) in H else tuple(w for w in A if all((tuple(w[i] for i in S[j]) if S[j] else sum(w)) in support[j] for j in H))
        if tuple(decision(W,q) for q in (0,1))==t and targets(W)==iv:
            best=price if best is None else min(best,price)
    return t,iv,best,U


def checks():
    if not __debug__: raise RuntimeError('Run with assertions enabled.')
    m=run_path(str(Path(__file__).with_name('verify-measurement-certificates.py')))
    rng=Random(20261213); fallback=zero=multi=0
    for trial in range(96):
        n=2+trial%4; B=trial%(2*n+1); bs=(-1,0,1)
        L=tuple(tuple((rng.randrange(1,5),rng.randrange(-6,10)) for _ in range(2)) for _ in range(n))
        w=tuple(rng.randrange(2) for _ in range(n)); b=rng.choice(bs); Y=[]
        for k in range(trial%5):
            s=tuple(sorted(rng.sample(range(n),rng.randrange(1,n+1))))
            h=tuple(rng.choice((-2,-1,0,1,2)) for _ in s); c=rng.choice((-1,0,1)); e=rng.randrange(2)
            y=sum(a*w[i] for i,a in zip(s,h))+c*b+rng.randint(-e,e); Y.append((s,h,c,y,e))
        Y=tuple(Y)
        S=((),)+tuple((i,i+1) for i in range(n-1)); cost=tuple(rng.randrange(1,5) for _ in S)+(rng.randrange(1,10),)
        t,iv,best,U=brute(L,B,Y,bs,S,cost)
        cert=json.loads(json.dumps(m['make_certificate'](L,B,Y,bs,S,cost)))
        assert tuple(cert['floors'])==t
        assert tuple(tuple(v[2]) for v in cert['targets'])==iv
        price=m['verify_certificate'](L,B,Y,bs,S,cost,cert)
        assert price==best==sum(cost[i] for i in cert['selected'])
        fallback+=len(S) in cert['selected']; zero+=price==0
        multi+=any(sum(all(abs(sum(a*x[i] for i,a in zip(s,h))+c*b0-y)<=e for s,h,c,y,e in Y) for b0 in bs)>1 for x in U)
    print('96 complete raw-equation, floor, interval and cost crosschecks passed')
    print('exact fallback selected',fallback,'zero-cost designs',zero,'overlapping bias projections',multi)
    assert fallback>0 and zero>0 and multi>0


if __name__=='__main__': checks()
