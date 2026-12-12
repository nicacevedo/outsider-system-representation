"""Finite sequential evidence and exact continuation quotient (standard library).
Run: python docs/verify-sequential.py
All arithmetic is exact. Synthetic worlds include a persistent bounded bias.
"""
from fractions import Fraction as F
from itertools import product, combinations
from functools import lru_cache

W = tuple(product(range(2), (2,3,4), range(2)))  # k, B, bias
S = ('K','C0','C1','R')
COST = {'K':1,'C0':3,'C1':3,'R':1}
P = (F(0),F(1,4),F(1,2))
A = tuple(product(range(3),repeat=2))
ROOT = tuple(range(len(W)))


def observe(i,e):
    k,B,b=W[i]
    if e=='K': return k
    if e=='R': return b
    return B+b if int(e[-1])==k else -1


def physical(V):
    return tuple(sorted({W[i][:2] for i in V}))


def branches(V,e):
    result={}
    for i in V: result.setdefault(observe(i,e),[]).append(i)
    return tuple((y,tuple(v)) for y,v in sorted(result.items()))


def cost(a,k,p):
    g=(3,1) if k==0 else (1,3)
    return p*sum(a)+(1-p)*(8-sum(x*y for x,y in zip(g,a)))


@lru_cache(None)
def oracle(k,B,p):
    return min(cost(a,k,p) for a in A if sum(a)<=B)


@lru_cache(None)
def terminal(signature):
    """Independent query outputs, exact minimax regret, scalar radii."""
    actions=[a for a in A if all(sum(a)<=B for k,B in signature)]
    result=[]
    for p in P:
        result.append(min((max(cost(a,k,p)-oracle(k,B,p) for k,B in signature),a)
                          for a in actions))
    probe=[-3 if k==0 else -1 for k,B in signature]
    # Gain radii must be computed per query, not across different weights.
    er=max((max(oracle(k,B,p)-oracle(k,4,p) for k,B in signature)-
            min(oracle(k,B,p)-oracle(k,4,p) for k,B in signature))/2 for p in P)
    return (max(r for r,a in result),F(max(probe)-min(probe),2),er),tuple(a for r,a in result)


def adequate(V,tol):
    return all(x<=y for x,y in zip(terminal(physical(V))[0],tol))


def static(tol):
    choices=[]
    for n in range(len(S)+1):
        for E in combinations(S,n):
            cells={}
            for i in ROOT: cells.setdefault(tuple(observe(i,e) for e in E),[]).append(i)
            if all(adequate(tuple(V),tol) for V in cells.values()):
                choices.append((sum(COST[e] for e in E),E))
    return min(choices) if choices else (float('inf'),())


def adaptive(tol):
    @lru_cache(None)
    def dp(V,R):
        if adequate(V,tol): return 0,'stop'
        options=[]
        for e in R:
            R1=tuple(x for x in R if x!=e)
            options.append((COST[e]+max(dp(V1,R1)[0] for y,V1 in branches(V,e)),e))
        return min(options) if options else (float('inf'),'unresolved')
    paths=[]
    for i in ROOT:
        V,R=ROOT,S; h=[]; spent=0
        while True:
            val,e=dp(V,R)
            if e=='stop':
                assert adequate(V,tol) and i in V
                paths.append((W[i],spent,tuple(h),physical(V)))
                break
            if e=='unresolved': raise RuntimeError('unresolved contract')
            y=observe(i,e); spent+=COST[e]; h.append((e,y))
            V=dict(branches(V,e))[y]; R=tuple(x for x in R if x!=e)
    assert max(x[1] for x in paths)==dp(ROOT,S)[0]
    return dp(ROOT,S),paths,dp


def quotient():
    # Uncompressed history tree (different experiment orders are different histories).
    levels=[[((),ROOT,S)]]
    for _ in S:
        next_level=[]
        for h,V,R in levels[-1]:
            for e in R:
                for y,V1 in branches(V,e):
                    next_level.append((h+((e,y),),V1,tuple(x for x in R if x!=e)))
        levels.append(next_level)
    labels={}; representatives={}; counts=[]
    for level in reversed(levels):
        ids={}; phys=set(); augmented=set()
        for h,V,R in level:
            # Include scientific signature, remaining actions, costs, and successor classes.
            key=(physical(V),tuple((e,COST[e],tuple((y,labels[h+((e,y),)])
                         for y,V1 in branches(V,e))) for e in R))
            phys.add((physical(V),R)); augmented.add((V,R))
            if key not in ids:
                ids[key]=len(ids); representatives[(len(h),ids[key])]=(h,V,R)
            labels[h]=ids[key]
        counts.append((len(level),len(phys),len(augmented),len(ids)))
    counts.reverse()
    # Two bias-only histories with equal physical posterior but different updates.
    h0,h1=(('R',0),),(('R',1),)
    V0,V1=dict(branches(ROOT,'R'))[0],dict(branches(ROOT,'R'))[1]
    assert physical(V0)==physical(V1) and labels[h0]!=labels[h1]
    assert physical(dict(branches(V0,'C0'))[3])==((0,3),)
    assert physical(dict(branches(V1,'C0'))[3])==((0,2),)
    # Independently solve each full history and quotient class for four contracts.
    for tol in [(0,0,0),(1,0,F(1,2)),(2,1,1),(F(1,2),0,0)]:
        values={}; qvalues={}
        for level in reversed(levels):
            for h,V,R in level:
                value=0 if adequate(V,tol) else min((COST[e]+max(values[h+((e,y),)] for y,V1 in branches(V,e)) for e in R),default=float('inf'))
                values[h]=value
            for (d,j),(h,V,R) in representatives.items():
                if d!=len(level[0][0]): continue
                qvalues[d,j]=0 if adequate(V,tol) else min((COST[e]+max(qvalues[d+1,labels[h+((e,y),)]] for y,V1 in branches(V,e)) for e in R),default=float('inf'))
        assert all(values[h]==qvalues[len(h),labels[h]] for h in values)
    return counts


def commitment(deadline):
    """p=0, exact joint answers, at most deadline tests before irrevocable a1.
    An experiment costs the same before/after commitment; no extra physical
    observation or disruption occurs. The second action is chosen at stopping.
    """
    @lru_cache(None)
    def dp(V,R,u):
        sig=physical(V)
        if u is not None:
            feasible=[(u,v) for v in range(3) if all(u+v<=B for k,B in sig)]
            if (terminal(sig)[0][1:]==(0,0) and
                any(all(cost(a,k,F(0))==oracle(k,B,F(0)) for k,B in sig) for a in feasible)):
                return 0,('stop',)
        options=[]
        if u is None:
            for a1 in range(3):
                if all(a1<=B for k,B in sig):
                    options.append((dp(V,R,a1)[0],('commit',a1)))
        if u is not None or len(S)-len(R)<deadline:
            for e in R:
                R1=tuple(x for x in R if x!=e)
                options.append((COST[e]+max(dp(V1,R1,u)[0] for y,V1 in branches(V,e)),('test',e)))
        return min(options) if options else (float('inf'),('unresolved',))
    value,choice=dp(ROOT,S,None)
    if value==float('inf'): return value,choice,()
    costs=[]
    for i in ROOT:
        V,R,u,spent=ROOT,S,None,0
        while True:
            _,act=dp(V,R,u)
            if act[0]=='stop':
                assert u is not None and terminal(physical(V))[0][1:]==(0,0)
                costs.append(spent); break
            if act[0]=='commit':
                assert u is None and len(S)-len(R)<=deadline
                u=act[1]; continue
            assert act[0]=='test'
            e=act[1]; spent+=COST[e]; V=dict(branches(V,e))[observe(i,e)]
            R=tuple(x for x in R if x!=e)
    assert max(costs)==value
    return value,choice,tuple(sorted(set(costs)))


def main():
    for tol in [(0,0,0),(1,0,F(1,2)),(2,1,1),(F(1,2),0,0)]:
        st=static(tol); ad,paths,dp=adaptive(tol)
        print('contract',tol,'static',st,'adaptive',ad,'path costs',sorted({x[1] for x in paths}))
        assert ad[0]<=st[0]
        if tol==(0,0,0):
            assert st[0]==7 and ad==(5,'K')
            for row in paths: print('  ',row)
    for d,wanted in enumerate((float('inf'),float('inf'),7,5,5)):
        result=commitment(d)
        assert result[0]==wanted,(d,result,wanted)
        print('commitment deadline',d,'exact contract',result)
    counts=quotient()
    print('depth | histories | current signature+menu | augmented posterior+menu | continuation quotient')
    for d,row in enumerate(counts): print(d,*row)
    print('totals',tuple(map(sum,zip(*counts))))
    print('All sequential design and quotient assertions passed.')


if __name__=='__main__': main()
