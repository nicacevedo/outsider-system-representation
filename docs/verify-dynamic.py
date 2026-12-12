"""Exact finite dynamic physical decision benchmark; Python standard library.
All costs integer, all uncertainty set-valued, no probabilities.
"""
from functools import lru_cache
from itertools import product

DEMAND=(1,2,3)
CAP=4
# world = (efficiency, persistent bias, initial stock)
W=tuple(product((1,2),(0,1,2),(0,1)))
# augmented state = (efficiency,bias,initial_stock,current_stock,accrued_cost)
ROOT=tuple((e,b,x,x,0) for e,b,x in W)


def actions(t):
    return tuple(product(range(3),range(DEMAND[t]+1)))


def feasible(s,a):
    e,b,x0,x,c=s; q,v=a
    return v<=x+e*q<=CAP


def step(s,a,t):
    assert feasible(s,a)
    e,b,x0,x,c=s; q,v=a
    xn=x+e*q-v
    # Mechanism-dependent expense is not observed until the terminal evaluation.
    cn=c+(4-e)*q+4*(DEMAND[t]-v)
    return (e,b,x0,xn,cn)


@lru_cache(None)
def oracle(t,e,x):
    if t==len(DEMAND): return 0
    s=(e,0,x,x,0)
    return min(step(s,a,t)[4]+oracle(t+1,e,step(s,a,t)[3])
               for a in actions(t) if feasible(s,a))


def regret(s):
    e,b,x0,x,c=s
    return c-oracle(0,e,x0)


def signature(V):
    return tuple(sorted({(e,x0,x,c) for e,b,x0,x,c in V}))


def close(V,mode):
    if mode=='exact': return V
    bs=tuple(sorted({s[1] for s in V})) if mode=='rect' else (0,1,2)
    return tuple(sorted((e,b,x0,x,c) for (e,x0,x,c),b in product(signature(V),bs)))


def transitions(V,t,a):
    d={}
    for s in V:
        sn=step(s,a,t); y=sn[3]+sn[1]
        d.setdefault(y,set()).add(sn)
    return tuple((y,tuple(sorted(z))) for y,z in sorted(d.items()))


def solver(mode):
    @lru_cache(None)
    def dp(t,V):
        if t==len(DEMAND): return max(map(regret,V)),None
        options=[]
        for a in actions(t):
            if all(feasible(s,a) for s in V):
                val=max(dp(t+1,close(Z,mode))[0] for y,Z in transitions(V,t,a))
                options.append((val,a))
        return min(options)
    return dp


def replay(dp,mode):
    out=[]
    for s0 in ROOT:
        s=s0; V=ROOT; E=ROOT; hist=[]
        for t in range(len(DEMAND)):
            assert s in E and set(E)<=set(V)
            val,a=dp(t,V)
            assert all(feasible(z,a) for z in V)
            s=step(s,a,t); y=s[3]+s[1]
            E=dict(transitions(E,t,a))[y]
            V=close(dict(transitions(V,t,a))[y],mode)
            hist.append((a,y))
        assert s in E and set(E)<=set(V)
        out.append((regret(s),s0,tuple(hist),s))
    return out


def main():
    print('oracles',[(e,x,oracle(0,e,x)) for e,x in product((1,2),(0,1))])
    vals={}
    for mode in ('exact','rect','forget'):
        dp=solver(mode); ub,a=dp(0,ROOT); out=replay(dp,mode); actual=max(z[0] for z in out)
        print(mode,'certificate',ub,'actual',actual,'first',a,'cache',dp.cache_info())
        print('worst',max(out))
        vals[mode]=(ub,actual)
        assert actual<=ub
    assert vals=={'exact':(6,6),'rect':(12,10),'forget':(12,12)}
    assert vals['exact'][0]==vals['exact'][1]
    assert vals['exact'][0]<=vals['rect'][0]<=vals['forget'][0]


# Exact synthesis of a deterministic compressed-state policy, evaluated only on
# genuine paths. Require safety on the outer set at each reached summary.
def restricted(mode, threshold, true_root=ROOT):
    @lru_cache(None)
    def search(t, groups):
        if t==len(DEMAND):
            return () if all(regret(s)<=threshold for Z,V in groups for s in V) else None
        choices=[]
        for Z,V in groups:
            opt=[]
            for a in actions(t):
                if not all(feasible(s,a) for s in Z): continue
                nxt=[step(s,a,t) for s in V]
                # Optimistic known-mechanism completion is a valid pruning bound.
                if any(s[4]+oracle(t+1,s[0],s[3])-oracle(0,s[0],s[2])>threshold for s in nxt): continue
                branches=dict(transitions(Z,t,a)); dd={}
                for s in nxt:
                    Z1=close(branches[s[3]+s[1]],mode)
                    dd.setdefault(Z1,set()).add(s)
                opt.append((a,dd))
            if not opt: return None
            choices.append(opt)
        for selection in product(*choices):
            merged={}
            for a,dd in selection:
                for Z,V in dd.items(): merged.setdefault(Z,set()).update(V)
            G=tuple(sorted((Z,tuple(sorted(V))) for Z,V in merged.items()))
            tail=search(t+1,G)
            if tail is not None:
                return (tuple((Z,a) for (Z,V),(a,dd) in zip(groups,selection)),)+tail
        return None
    ans=search(0,((ROOT,true_root),))
    return ans,search.cache_info().currsize


def check_restricted():
    for mode in ('exact','rect','forget'):
        for threshold in range(6,13):
            policy,n=restricted(mode,threshold)
            print('restricted',mode,threshold,policy is not None,'states',n)
            if policy is not None:
                def dp(t,V): return threshold,dict(policy[t])[V]
                actual=max(z[0] for z in replay(dp,mode))
                assert actual==threshold=={'exact':6,'rect':10,'forget':12}[mode]
                break
        else: raise AssertionError('No feasible restricted threshold found')

def witness_check():
    # Removing true worlds from the evaluation is a relaxation; keep ROOT as
    # the controller's initial uncertainty. Greedily find small lower witnesses.
    for mode,threshold in [('rect',9),('forget',11)]:
        V=ROOT
        for s in ROOT:
            candidate=tuple(z for z in V if z!=s)
            if candidate and restricted(mode,threshold,candidate)[0] is None:
                V=candidate
        assert restricted(mode,threshold,V)[0] is None
        assert all(restricted(mode,threshold,tuple(z for z in V if z!=s))[0] is not None for s in V)
        print('inclusion-minimal infeasibility witness',mode,threshold, V)


@lru_cache(None)
def value_with_cap(t,e,x,cap):
    if t==len(DEMAND): return 0
    return min((4-e)*q+4*(DEMAND[t]-v)+value_with_cap(t+1,e,x+e*q-v,cap)
               for q,v in actions(t) if v<=x+e*q<=cap)


def query_checks():
    # Paired optimized cost gain from capacity 3 to 4, same initial world.
    def target(s):
        e,b,x0,x,c=s
        return value_with_cap(0,e,x0,3)-oracle(0,e,x0)
    assert { (e,x):target((e,0,x,x,0)) for e,x in product((1,2),(0,1)) } == {(1,0):0,(1,1):0,(2,0):0,(2,1):2}
    # Independent brute force of all open-loop schedules for each oracle.
    for e,x0 in product((1,2),(0,1)):
        vals=[]
        for seq in product(*(actions(t) for t in range(len(DEMAND)))):
            s=(e,0,x0,x0,0)
            for t,a in enumerate(seq):
                if not feasible(s,a): break
                s=step(s,a,t)
            else: vals.append(s[4])
        assert min(vals)==oracle(0,e,x0)
    # Compare exact per-history, actual grouped-summary and outer-set radii
    # along each outer-DP optimal policy. Query: final stock and paired gain.
    from fractions import Fraction as F
    def rad(V,f): return F(max(map(f,V))-min(map(f,V)),2)
    for mode in ('exact','rect','forget'):
        dp=solver(mode); grouped={}; history=[]
        for s in ROOT:
            V=E=ROOT
            for t in range(len(DEMAND)):
                a=dp(t,V)[1]; s=step(s,a,t); y=s[3]+s[1]
                E=dict(transitions(E,t,a))[y]
                V=close(dict(transitions(V,t,a))[y],mode)
            grouped.setdefault(V,set()).add(s); history.append(E)
        results=[]
        for f in (lambda s:s[3],target):
            row=(max(rad(V,f) for V in history),max(rad(V,f) for V in grouped.values()),max(rad(V,f) for V in grouped))
            assert row[0]<=row[1]<=row[2]
            results.append(row)
        print('terminal radii (history, grouped, outer)',mode,results)


def branch_checks():
    expected={'exact':(8,8,6,None,6), 'rect':(8,28,10,12,10),
              'forget':(8,27,12,12,12)}
    for mode in expected:
        dp=solver(mode); outer={ROOT}; true={ROOT:set(ROOT)}
        for t in range(len(DEMAND)):
            outer={close(Z,mode) for V in outer for y,Z in transitions(V,t,dp(t,V)[1])}
            groups={}
            for V,S in true.items():
                a=dp(t,V)[1]; branches=dict(transitions(V,t,a))
                for s in S:
                    sn=step(s,a,t); z=close(branches[sn[3]+sn[1]],mode)
                    groups.setdefault(z,set()).add(sn)
            true=groups
        assert set(true)<=outer
        assert all(S<=set(Z) for Z,S in true.items())
        got=(len(true),len(outer),max(max(map(regret,z)) for z in true),
             max((max(map(regret,z)) for z in outer-set(true)),default=None),
             max(max(map(regret,s)) for s in true.values()))
        assert got==expected[mode]
        print('terminal branches (genuine, outer, reached UB, artificial UB, actual)',mode,got)


if __name__=='__main__':
    main(); check_restricted(); witness_check(); query_checks()
    branch_checks()
    print('All dynamic assertions passed.')
