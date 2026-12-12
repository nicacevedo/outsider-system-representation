"""Coupled-network factorization, exact integer finite reference.
Run: python docs/verify-network.py. Optional --timing for local timings.
All feasibility/regret arithmetic is exact; timing is descriptive only.
"""
from itertools import product
from functools import lru_cache
from time import perf_counter
from statistics import median
from fractions import Fraction as F
import sys

WEIGHTS=(0,1,2)


def library(n,k,i):
    # Local type t in {0,1}; the shared regime changes resource and output.
    efficient=(i<n//2)==(k==0)
    r=1 if efficient else 2
    return tuple((r,(4 if efficient else 2)+t,t) for t in (0,1))


def evidence(n,observations=(),known=None):
    # y_i=t_i+k, no extra noise. Unknown shared offset k persists.
    out=[]
    for k in (0,1):
        if known is not None and k!=known: continue
        sets=tuple(tuple(s for s in library(n,k,i) if all(j!=i or s[2]+k==y for j,y in observations)) for i in range(n))
        if all(sets): out.append((k,sets))
    return tuple(out)


def reward(s,a,p): return ((3-p)*s[1]-p*s[0])*a


def conv(a,b):
    # At-most-budget profiles; each includes feasible zero comparator.
    return tuple(max(a[j]+b[i-j] for j in range(i+1)) for i in range(len(a)))


def conv_local(a,b,limit):
    # Local profile b is constant from limit onward: allocate no more than limit.
    return tuple(max(a[i-j]+b[j] for j in range(min(i,limit)+1)) for i in range(len(a)))


def local(s,p,B):
    return tuple(max(reward(s,a,p) for a in range(3) if s[0]*a<=b) for b in range(B+1))


def oracle(world,p,B):
    v=(0,)*(B+1)
    for s in world: v=conv_local(v,local(s,p,B),2*s[0])
    return v


def common_actions(E,B):
    if not E: raise ValueError('inconsistent evidence')
    n=len(E[0][1]); rows=tuple(tuple(max(s[0] for s in S) for S in sets) for k,sets in E)
    return tuple(a for a in product(range(3),repeat=n) if all(sum(x*r for x,r in zip(a,row))<=B for row in rows))


def worlds(E): return tuple(w for k,sets in E for w in product(*sets))


def direct(E,B,p,A):
    W=worlds(E)
    # Cache each world oracle once, then compare all common actions.
    data=tuple((oracle(w,p,B)[B],tuple(reward(s,1,p) for s in w)) for w in W)
    return tuple(max(v-sum(g*x for g,x in zip(G,a)) for v,G in data) for a in A)


def local_regrets(S,p,B):
    return tuple(tuple(max(local(s,p,B)[b]-reward(s,a,p) for s in S) for b in range(B+1)) for a in range(3))


def factored(E,B,p,A,rounding=1):
    def ceil_grid(x): return -((-x)//rounding)*rounding
    tables=tuple(tuple(tuple(tuple(ceil_grid(v) for v in row) for row in local_regrets(S,p,B)) for S in sets) for k,sets in E)
    @lru_cache(None)
    def prefix(k,a):
        if not a: return (0,)*(B+1)
        return conv_local(prefix(k,a[:-1]),tables[k][len(a)-1][a[-1]],2*max(s[0] for s in E[k][1][len(a)-1]))
    result=tuple(max(prefix(k,a)[B] for k in range(len(E))) for a in A)
    return result,prefix.cache_info().currsize


def paired_direct(E,p,B):
    return {oracle(w,p,B+1) for w in worlds(E)}


def paired_factored(E,p,B):
    profiles=set(); counts=[]
    for k,sets in E:
        V={(0,)*(B+2)}; c=[]
        for S in sets:
            V={conv_local(v,u,2*max(s[0] for s in S)) for v in V for u in {local(s,p,B+1) for s in S}}
            c.append(len(V))
        profiles.update(V); counts.append(tuple(c))
    return profiles,counts


def summary(n,E,p,B):
    A=common_actions(E,B)
    exact=direct(E,B,p,A)
    if n<=4:
        W=worlds(E); raw=tuple(product(range(3),repeat=n))
        assert A==tuple(a for a in raw if all(sum(s[0]*x for s,x in zip(w,a))<=B for w in W))
        for w in W:
            curve=oracle(w,p,B+1)
            assert curve==tuple(max(sum(reward(s,x,p) for s,x in zip(w,a)) for a in raw if sum(s[0]*x for s,x in zip(w,a))<=b) for b in range(B+2))
    vals,count=factored(E,B,p,A)
    assert vals==exact
    # Optional vectorized implementation is verified in timing() only.
    opt,a=min(zip(vals,A))
    rounded,_=factored(E,B,p,A,3)
    assert all(x<=y<=x+2*n for x,y in zip(exact,rounded))
    ru,ra=min(zip(rounded,A)); actual=exact[A.index(ra)]
    assert opt<=actual<=ru<=opt+2*n
    P,counts=paired_factored(E,p,B)
    assert P==paired_direct(E,p,B)
    G=[v[B+1]-v[B] for v in P]
    # Incorrectly independent subtraction of value envelopes, for comparison only.
    independent=(min(v[B+1] for v in P)-max(v[B] for v in P),max(v[B+1] for v in P)-min(v[B] for v in P))
    result=(len(worlds(E)),len(A),opt,a,ru,actual,len(P),(min(G),max(G)),independent,count,counts)
    print('n,p',n,p,'worlds,actions,opt,action,roundedUB,actual,profiles,gain,unpaired,prefixes,profile counts',result)
    return result


def checks():
    # All profiles and feasible candidates checked, not just the optimum.
    expected={2:(9,7,5),4:(33,23,11),6:(48,32,16),8:(57,39,21)}
    for n in (2,4,6,8):
        B=n+1
        for p in WEIGHTS:
            row=summary(n,evidence(n),p,B)
            assert row[2]==expected[n][p] and row[7]==((6,9),(2,4),(0,0))[p]
    # Evidence-conditioned joint mode mixture, including falsification.
    n=4; B=5
    for obs in ((),((0,1),),((0,0),),((0,2),),((0,1),(2,1))):
        E=evidence(n,obs)
        for p in WEIGHTS: summary(n,E,p,B)
    assert not evidence(4,((0,0),(1,2)))
    # Fixed evidence design: acquire selected sensors, all possible outcomes.
    from itertools import combinations
    designs=[]
    for m in range(n+1):
        for ids in combinations(range(n),m):
            for cal in (False,True):
                outcomes=sorted({(k if cal else -1,tuple(s[i][2]+k for i in ids)) for k,sets in evidence(n) for s in product(*sets)})
                worst=[]; radii=[]; physical=[]
                for k,y in outcomes:
                    E=evidence(n,tuple(zip(ids,y)),None if k==-1 else k); A=common_actions(E,B)
                    worst.append(max(min(factored(E,B,p,A)[0]) for p in WEIGHTS))
                    radii.append(max(F(max(g)-min(g),2) for p in WEIGHTS for g in [[v[B+1]-v[B] for v in paired_factored(E,p,B)[0]]]))
                    # Physical resource demand of one unit at device 0.
                    r={s[0] for _,sets in E for s in sets[0]}
                    physical.append(F(max(r)-min(r),2))
                val=(max(worst),max(physical),max(radii)); cost=len(ids)+2*cal
                designs.append((cost,ids,cal,val))
                if ids in ((),(0,),(0,2),(0,1,2,3)):
                    print('prospective sensors',ids,'cal',cal,'outcomes',len(outcomes),'losses',val)
    assert len(designs)==32
    lookup={(ids,cal):v for _,ids,cal,v in designs}
    assert lookup[(),False]==(33,F(1,2),F(3,2))
    assert lookup[(0,1,2,3),False]==(24,F(1,2),F(3,2))
    assert lookup[(),True]==(0,0,F(3,2))
    assert lookup[(0,1,2,3),True]==(0,0,0)
    # An oracle curve is not a complete physical model: permute two local types.
    W=worlds(evidence(n,known=0)); w0,w1=next((w,v) for w in W for v in W
        if w[0][1]!=v[0][1] and all(oracle(w,p,B+1)==oracle(v,p,B+1) for p in WEIGHTS))
    assert reward(w0[0],1,0)!=reward(w1[0],1,0)
    print('Equal oracle profiles, distinct device-0 output',w0[0][1],w1[0][1])
    for tol in ((24,F(1,2),F(3,2)),(24,0,F(3,2)),(0,0,0)):
        best=min((cost,ids,cal) for cost,ids,cal,v in designs if all(x<=y for x,y in zip(v,tol)))
        assert best==(6,(0,1,2,3),True) if tol==(0,0,0) else best==(2,(),True)
        print('design tolerance',tol,'best',best)

    # Rectangularize regime dependence: original type tuples remain, but mix freely.
    E=evidence(n); R=((0,tuple(tuple(sorted(set(E[0][1][i]+E[1][1][i]))) for i in range(n))),)
    A=common_actions(E,B); AR=common_actions(R,B)
    assert set(AR)<=set(A)
    for p in WEIGHTS:
        v,a=min(zip(factored(E,B,p,A)[0],A)); vr,ar=min(zip(factored(R,B,p,AR)[0],AR))
        actual=factored(E,B,p,(ar,))[0][0]
        assert v<=actual<=vr
        assert (v,actual,vr)==((33,48,54),(23,32,34),(11,12,15))[p]
        print('rectangular p',p,'joint',v,a,'outer',vr,ar,'actual on joint',actual,'safe counts',len(A),len(AR))
    # An omitted shared-regime failure: all devices use two resource units.
    omitted=tuple((2,2,0) for i in range(n))
    viol=[a for a in A if sum(s[0]*x for s,x in zip(omitted,a))>B]
    assert (len(A),len(AR),len(viol))==(27,15,12) and all(a not in AR for a in viol)
    print('held-out resource regime violations',len(viol),'of',len(A),'example',viol[0])
    print('All coupled-network assertions passed.')


def direct_numpy(E,B,p,A,batch=1024):
    import numpy as np
    W=worlds(E)
    # Reuse identical world prefixes in the full-world oracle calculation.
    @lru_cache(None)
    def prefix(w):
        return conv_local(prefix(w[:-1]),local(w[-1],p,B),2*w[-1][0]) if w else (0,)*(B+1)
    G=np.array([[reward(s,1,p) for s in w] for w in W],dtype=np.int64)
    v=np.array([prefix(w)[B] for w in W],dtype=np.int64)
    # In the tested sizes all rewards and sums are far inside int64 bounds.
    out=[]
    for start in range(0,len(A),batch):
        block=np.asarray(A[start:start+batch],dtype=np.int64)
        out.extend(map(int,(v[:,None]-G@block.T).max(axis=0)))
    return tuple(out)


def factored_numpy(E,B,p,A,batch=1024):
    """Exact int64 batching for the bounded benchmark, no world expansion."""
    import numpy as np
    tables=[[(np.asarray(local_regrets(S,p,B),dtype=np.int64),2*max(s[0] for s in S)) for S in sets] for k,sets in E]
    out=[]
    for start in range(0,len(A),batch):
        block=np.asarray(A[start:start+batch],dtype=np.int64)
        result=None
        for T in tables:
            v=np.zeros((len(block),B+1),dtype=np.int64)
            for i,(table,limit) in enumerate(T):
                row=table[block[:,i]]
                new=v+row[:,0,None]
                for j in range(1,min(B,limit)+1):
                    np.maximum(new[:,j:],v[:,:-j]+row[:,j,None],out=new[:,j:])
                v=new
            result=v[:,-1].copy() if result is None else np.maximum(result,v[:,-1])
        out.extend(map(int,result))
    return tuple(out)


def timing():
    import numpy as np
    for n in (4,6,8,10):
        E=evidence(n); B=n+1; A=common_actions(E,B); p=1
        times=[]
        funcs=(lambda:direct_numpy(E,B,p,A),lambda:factored(E,B,p,A)[0],lambda:factored_numpy(E,B,p,A))
        if n<=8: funcs=(lambda:direct(E,B,p,A),)+funcs
        for fn in funcs:
            t=[]
            for _ in range(3):
                t0=perf_counter(); v=fn(); t.append(perf_counter()-t0)
            times.append(median(t))
        reference=funcs[0]()
        assert all(fn()==reference for fn in funcs[1:])
        print('timing n',n,'worlds',len(worlds(E)),'actions',len(A),'median seconds',('direct','vectorized','factored','factored-vectorized') if n<=8 else ('vectorized','factored','factored-vectorized'),times)
        # Measured serialized payload, same protocol and actual objects.
        import pickle
        print('serialized world/factor payload bytes',len(pickle.dumps(worlds(E),protocol=5)),len(pickle.dumps(E,protocol=5)))


if __name__=='__main__':
    checks()
    if '--timing' in sys.argv: timing()
