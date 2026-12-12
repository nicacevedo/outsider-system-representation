"""Exact relation refinement and joint dynamic contracts; standard library.
Run alongside verify-dynamic.py. Storage counts are explicit tuple payloads,
not memory or runtime measurements.
"""
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
from runpy import run_path
from fractions import Fraction as F
from math import inf

m=run_path(str(Path(__file__).with_name('verify-dynamic.py')))
ROOT,DEMAND,actions,feasible,step,transitions,regret,oracle,value_with_cap=(m[k] for k in ('ROOT','DEMAND','actions','feasible','step','transitions','regret','oracle','value_with_cap'))
# Physical projection is (efficiency,initial stock,current stock,accrued cost).
FIELDS=('e','x0','x','c')
KEYS=tuple(k for n in range(5) for k in combinations(range(4),n))

def phys(s):
    return (s[0],s[2],s[3],s[4])

def key(p,K):
    return tuple(p[i] for i in K)

def encode(V,K):
    P=tuple(sorted({phys(s) for s in V}))
    B=tuple(sorted({(key(phys(s),K),s[1]) for s in V}))
    return P,B

def decode(z,K):
    P,B=z
    return tuple(sorted((p[0],b,*p[1:]) for p in P for q,b in B if q==key(p,K)))

def close(V,K): return decode(encode(V,K),K)

def gain(s): return value_with_cap(0,s[0],s[2],3)-oracle(0,s[0],s[2])

def radius(V,f): return F(max(map(f,V))-min(map(f,V)),2)

def terminal(V): return max(map(regret,V)),radius(V,lambda s:s[3]),radius(V,gain)

def solver(K,tol=(inf,inf)):
    @lru_cache(None)
    def dp(t,z):
        V=decode(z,K)
        if t==len(DEMAND):
            r,x,g=terminal(V)
            return (r if x<=tol[0] and g<=tol[1] else inf),None
        return min((max(dp(t+1,encode(Z,K))[0] for y,Z in transitions(V,t,a)),a)
                   for a in actions(t) if all(feasible(s,a) for s in V))
    return dp

def evaluate(K,dp):
    z0=encode(ROOT,K); groups={z0:set(ROOT)}
    # Count retained integer slots of each deployed summary, including key copies.
    slots=[]
    for t in range(len(DEMAND)+1):
        slots.extend(4*len(z[0])+(len(K)+1)*len(z[1]) for z in groups)
        if t==len(DEMAND): break
        nxt={}
        for z,V in groups.items():
            Z=decode(z,K); a=dp(t,z)[1]
            assert V<=set(Z) and all(feasible(s,a) for s in Z)
            branches=dict(transitions(Z,t,a))
            for s in V:
                sn=step(s,a,t); zn=encode(branches[sn[3]+sn[1]],K)
                nxt.setdefault(zn,set()).add(sn)
        groups=nxt
    actual=tuple(max(terminal(V)[j] for V in groups.values()) for j in range(3))
    outer=tuple(max(terminal(decode(z,K))[j] for z in groups) for j in range(3))
    assert all(a<=b for a,b in zip(actual,outer))
    return actual,outer,max(slots),sum(slots)

def calibration(when):
    # One exact nondisruptive bias measurement at specified stage boundary.
    # t=3 is after final operation but before scientific answers.
    def cells(V):
        return tuple(tuple(s for s in V if s[1]==b) for b in sorted({s[1] for s in V}))
    @lru_cache(None)
    def dp(t,V,done):
        if not done and t==when:
            return max(dp(t,Z,True)[0] for Z in cells(V)),None
        if t==len(DEMAND):
            r,x,g=terminal(V)
            return (r if x==g==0 else inf),None
        return min((max(dp(t+1,Z,done)[0] for y,Z in transitions(V,t,a)),a)
                   for a in actions(t) if all(feasible(s,a) for s in V))
    ub=dp(0,ROOT,False)[0]
    actual=[]
    for s in ROOT:
        V=ROOT; done=False
        for t in range(len(DEMAND)+1):
            if t==when:
                V=tuple(v for v in V if v[1]==s[1]); done=True
            assert s in V
            if t==len(DEMAND):
                assert terminal(V)[1:]==(0,0)
                actual.append(regret(s)); break
            a=dp(t,V,done)[1]
            assert all(feasible(v,a) for v in V)
            s=step(s,a,t); V=dict(transitions(V,t,a))[s[3]+s[1]]
    assert max(actual)==ub
    return ub


def compact_fiber(V):
    ys={s[3]+s[1] for s in V}
    assert len(ys)==1
    y=next(iter(ys)); P=tuple(sorted({phys(s) for s in V}))
    assert tuple(sorted((p[0],y-p[2],*p[1:]) for p in P))==V
    return 4*len(P)+1


def name(K): return '+'.join(FIELDS[i] for i in K) or 'none'

def main():
    # Exact relation hierarchy for all nonempty subsets of initial worlds.
    for mask in range(1,1<<len(ROOT)):
        V=tuple(s for i,s in enumerate(ROOT) if mask>>i&1)
        for K in KEYS:
            Z=close(V,K)
            assert set(V)<=set(Z) and close(Z,K)==Z
            assert {phys(s) for s in Z}=={phys(s) for s in V}
            for j in set(range(4))-set(K):
                assert set(close(V,tuple(sorted(K+(j,)))))<=set(Z)
    # Exactness for all one-observation fibers from physical histories.
    level={ROOT}; levels=[level]
    for t in range(len(DEMAND)):
        level={Z for V in level for a in actions(t) if all(feasible(s,a) for s in V)
               for y,Z in transitions(V,t,a)}
        assert all(close(V,(2,))==V for V in level)
        assert all(compact_fiber(V)==4*len(V)+1 for V in level)
        print('exact reachable sets at depth',t+1,len(level))
        levels.append(level)
    # Each absent (p,b) must stay absent: hit all coordinate differences
    # to an actually present (p_prime,b). This is an exact join criterion.
    H=set()
    for level in levels:
        for V in level:
            for p,b in product({phys(s) for s in V},{s[1] for s in V}):
                if (p[0],b,*p[1:]) in V: continue
                for s in V:
                    if s[1]==b:
                        d=frozenset(i for i in range(4) if p[i]!=phys(s)[i])
                        assert d; H.add(d)
    valid=[K for K in KEYS if all(set(K)&d for d in H)]
    for K in KEYS:
        assert (K in valid)==all(close(V,K)==V for level in levels for V in level)
    minimal=[K for K in valid if not any(set(J)<set(K) for J in valid)]
    assert minimal==[(2,),(0,1),(1,3)]
    assert {h for h in H if not any(g<h for g in H)}=={frozenset((0,2,3)),frozenset((1,2))}
    print('Minimal exact relation keys:',[name(K) for K in minimal])
    direct=5*len(ROOT)+sum(5*len(V) for level in levels[1:] for V in level)
    compact=4*len({phys(s) for s in ROOT})+len({s[1] for s in ROOT})+sum(compact_fiber(V) for level in levels[1:] for V in level)
    print('Scalar payload slots across all exact state-depth pairs (direct, compact)',direct,compact)
    for tol in ((inf,inf),(F(1,2),1),(F(0),1),(F(1,2),0)):
        results={}
        print('contract stock,gain',tol)
        for K in KEYS:
            dp=solver(K,tol); ub=dp(0,encode(ROOT,K))[0]; n=dp.cache_info().currsize
            result=evaluate(K,dp) if ub!=inf else None
            results[K]=ub
            print(name(K),ub,n,result)
        for K in KEYS:
            for j in set(range(4))-set(K): assert results[tuple(sorted(K+(j,)))]<=results[K]
        assert results[(2,)]==results[tuple(range(4))]
        for K,val in results.items():
            wanted=(6 if 1 in K or 2 in K else (12 if tol==(inf,inf) else 14)) if tol in ((inf,inf),(F(1,2),1)) else inf
            assert val==wanted
    # Joint-query obstruction: same efficiency and initial stock+bias.
    # For every common action, observations agree and the stock gap persists.
    s0=(2,1,0,0,0); s1=(2,0,1,1,0)
    assert gain(s0)==0 and gain(s1)==2
    pairs={(s0,s1)}
    for t in range(len(DEMAND)):
        pairs={(step(s,a,t),step(v,a,t)) for s,v in pairs for a in actions(t)
               if feasible(s,a) and feasible(v,a)}
        assert pairs and all(v[3]-s[3]==1 and s[3]+s[1]==v[3]+v[1] for s,v in pairs)
    # All genuine terminal pairs force stock radius >=1/2 and gain radius >=1.
    print('Irreducible query radii',F(1,2),F(1))
    results=[calibration(t) for t in range(4)]
    assert results==[1,1,4,6]
    print('Exact stock and gain, calibration at t=0,1,2,3:',results)
    print('All relation-refinement assertions passed.')

if __name__=='__main__': main()
