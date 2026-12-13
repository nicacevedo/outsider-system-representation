"""Certified paired capacity-gain compression via rounded profile keys.
Integer binary-resource network; standard library, exact arithmetic.
"""
from itertools import product
from random import Random
from time import perf_counter
from pathlib import Path
from runpy import run_path

m=run_path(str(Path(__file__).with_name('verify-factored-refinement.py')))
scan=m['scan']


def update(V,r,g):
    return tuple(max(v,V[z-r]+g) if z>=r else v for z,v in enumerate(V))


def envelopes(L,P,B,q,h):
    assert h>=1
    n=len(L); edges=[(s,T) for s,T in P if s]; allowed=set(range(n+1))
    counts=[T for s,T in P if not s]
    for T in counts: allowed.intersection_update(T)
    frontier=[tuple(j for j in range(i) if any(j in s and max(s)>=i for s,T in edges)) for i in range(n+1)]
    ending=[[(s,T) for s,T in edges if max(s)==i] for i in range(n)]
    zero=(0,)*(B+2); D={(0,(),zero):(zero,zero,zero,())}; peak=1
    for i in range(n):
        N={}
        for (c,f,V),(lo,hi,rep,w) in D.items():
            d=dict(zip(frontier[i],f))
            for x in (0,1):
                d[i]=x
                if any(tuple(d[j] for j in s) not in T for s,T in ending[i]): continue
                c1=c+x if counts else 0
                if counts and (c1>max(allowed) or c1+n-i-1<min(allowed)): continue
                r,g=L[i][x]; g-=q*r
                key=(c1,tuple(d[j] for j in frontier[i+1]),update(V,r,(g//h)*h))
                l,u,p=update(lo,r,g),update(hi,r,g),update(rep,r,g)
                if key in N:
                    l0,u0,p0,w0=N[key]
                    N[key]=(tuple(map(min,zip(l,l0))),tuple(map(max,zip(u,u0))),p0,w0)
                else: N[key]=(l,u,p,w+(x,))
        D=N; peak=max(peak,len(D))
    lower=[]; upper=[]; witnesses=[]
    for (c,f,V),(lo,hi,rep,w) in D.items():
        if counts and c not in allowed: continue
        # Rounded local rewards underestimate original by at most h-1 per
        # selected action. At budget z no more than min(n,z) can be active.
        lo=tuple(max(l,v) for l,v in zip(lo,V))
        hi=tuple(min(u,v+min(n,z)*(h-1)) for z,(u,v) in enumerate(zip(hi,V)))
        assert all(l<=p<=u for l,p,u in zip(lo,rep,hi))
        lower.append(max(0,lo[B+1]-hi[B])); upper.append(hi[B+1]-lo[B])
        witnesses.append(rep[B+1]-rep[B])
        assert lower[-1]<=witnesses[-1]<=upper[-1]
        # Independent representative recomputation.
        actual=zero
        for i,x in enumerate(w):
            r,g=L[i][x]; actual=update(actual,r,g-q*r)
        assert actual==rep and all((tuple(w[i] for i in s) if s else sum(w)) in T for s,T in P)
    return (min(lower),min(witnesses)),(max(witnesses),max(upper)),peak


def main():
    # Heterogeneous integer rewards, binding capacity and exact count support.
    # Independent exact profile oracle from previous stage, 24 cases.
    for seed in range(12):
        rng=Random(500+seed); n=8+2*(seed%2); B=n//2+1
        L=tuple(((1,rng.randint(-8,55)),(2,rng.randint(-8,55))) for _ in range(n))
        P=(((),frozenset((n//2-1,n//2+1))),)
        if seed%2: P+=(((0,3),frozenset(((0,1),(1,0)))),)
        for q in (0,1):
            exact=(-scan(L,P,B,q=q,kind='gain-min')[0],scan(L,P,B,q=q,kind='gain-max')[0])
            for h in (1,2,4,8,16,32):
                l,u,peak=envelopes(L,P,B,q,h)
                assert l[0]<=exact[0]<=l[1]<=u[0]<=exact[1]<=u[1]
                assert l[1]-l[0]<= (min(n,B)+min(n,B+1))*(h-1)
                assert u[1]-u[0]<= (min(n,B)+min(n,B+1))*(h-1)
                if h==1: assert l==(exact[0],)*2 and u==(exact[1],)*2
    print('144 exact endpoint bracket comparisons passed (24 cases x 6 grids)')
    for n in (10,12,14,16):
        rng=Random(108); B=n//2+1; L=tuple(((1,rng.randint(1,100)),(2,rng.randint(1,100))) for _ in range(n))
        P=(((),frozenset((n//2,))),)
        for h in (1,2,4,8,16,32):
            t=perf_counter(); l,u,peak=envelopes(L,P,B,0,h); elapsed=perf_counter()-t
            if h==1: exact=l[0],u[0]; base=peak
            assert l[0]<=exact[0]<=l[1] and u[0]<=exact[1]<=u[1]
            print('scale',n,'grid',h,'exact',exact,'min bracket',l,'max bracket',u,'states',peak,'relative',round(peak/base,3),'seconds',round(elapsed,4),flush=True)
    print('All profile-envelope assertions passed.')

if __name__=='__main__': main()
