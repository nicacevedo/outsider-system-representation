"""Exact finite-system benchmark; Python standard library only.
All physical actions are discrete; fractions provide exact arithmetic.
Run: python docs/verify-coupled.py
"""
from fractions import Fraction as F
from itertools import product, combinations

WORLDS = tuple(product((0, 1), (4, 6)))  # orientation, capacity
WEIGHTS = tuple(F(i, 5) for i in (1, 2, 3, 4))
CONDITIONS = (0, 1)  # increase shared capacity by one unit
QUERIES = tuple(product(WEIGHTS, CONDITIONS))
ACTIONS = tuple(product(range(5), repeat=2))
# sensor cost, observation function; exact, safe, nonadaptive tests by assumption
TESTS = {'orientation': (2, lambda s: s[0]),
         'capacity': (1, lambda s: s[1]),
         'aggregate': (1, lambda s: 4)}  # sum of both effectiveness coefficients


def feasible(a, s, c):
    return sum(a) <= s[1] + c


def features(a, s):
    g = (3, 1) if s[0] == 0 else (1, 3)
    return a[0] + 2*a[1], 24-g[0]*a[0]-g[1]*a[1]


def cost(a, s, p):
    y = features(a, s)
    return p*y[0] + (1-p)*y[1]


def value(s, q):
    p, c = q
    return min(cost(a,s,p) for a in ACTIONS if feasible(a,s,c))


VALUES = {(s,q):value(s,q) for s in WORLDS for q in QUERIES}


def regret(a, s, q):
    p,c=q
    assert feasible(a,s,c)
    return cost(a,s,p)-VALUES[s,q]


def minimax(V,q,architecture):
    p,c=q
    common=[a for a in ACTIONS if all(feasible(a,s,c) for s in V)]
    if architecture=='balanced':
        common=[a for a in common if a[0]==a[1]]
    elif architecture=='first_only':
        common=[a for a in common if a[1]==0]
    elif architecture!='full':
        raise ValueError(architecture)
    return min((max(regret(a,s,q) for s in V),a) for a in common)


def interval(vals):
    return min(vals),max(vals)


def response_radii(V):
    # fixed feasible probes at baseline (2,0),(0,2); capacity value at p=1/5,2/5,3/5,4/5
    effects=[interval([features(a,s)[1]-24 for s in V]) for a in [(2,0),(0,2)]]
    gains=[interval([VALUES[s,(p,0)]-VALUES[s,(p,1)] for s in V]) for p in WEIGHTS]
    return max((b-a)/F(2) for a,b in effects),max((b-a)/F(2) for a,b in gains)


def cells(tests):
    out={}
    for s in WORLDS:
        obs=tuple(TESTS[t][1](s) for t in tests)
        out.setdefault(obs,[]).append(s)
    return tuple(tuple(v) for v in out.values())


def evaluate(tests,arch):
    V=cells(tests)
    return (sum(TESTS[t][0] for t in tests),
            max(minimax(v,q,arch)[0] for v in V for q in QUERIES),
            max(response_radii(v)[0] for v in V),
            max(response_radii(v)[1] for v in V))


def all_designs():
    for n in range(len(TESTS)+1):
        for t in combinations(TESTS,n):
            for arch in ('full','balanced','first_only'):
                yield t,arch,evaluate(t,arch)


def main():
    print('tests | architecture | acquisition cost | regret | physical radius | capacity-gain radius')
    for t,arch,r in all_designs():
        print('+'.join(t) or 'none',arch,*map(str,r),sep=' | ')
    print('\nDetailed full-evidence-class decisions for no tests:')
    for q in QUERIES:
        print(q, minimax(WORLDS,q,'full'), [VALUES[s,q] for s in WORLDS])
    print('\nPhysical and economic query ranges by world:')
    for s in WORLDS:
        print(s, [features(a,s)[1]-24 for a in [(2,0),(0,2)]], [VALUES[s,(p,0)]-VALUES[s,(p,1)] for p in WEIGHTS])
    for t,arch,r in all_designs():
        if arch=='full':
            assert r[1] <= evaluate(t,'balanced')[1]
            assert r[1] <= evaluate(t,'first_only')[1]
        if 'aggregate' in t:
            assert r[1:] == evaluate(tuple(x for x in t if x!='aggregate'),arch)[1:]
    assert evaluate(('orientation','capacity'),'full')[1:] == (0,0,0)


def check_joint_designs():
    # Illustrative accounting, not measured runtime or cost.
    architecture_cost = {'full':2,'balanced':1,'first_only':1}
    contracts = [('loose',F(41,10),F(2),F(1,10)),
                 ('tight',F(3,2),F(0),F(0)),
                 ('exact',F(0),F(0),F(0))]
    expected = [(2,('capacity',),'balanced'),
                (4,('orientation',),'full'),
                (5,('orientation','capacity'),'full')]
    for (name,r,p,e),target in zip(contracts,expected):
        feasible_designs=[(v[0]+architecture_cost[m],t,m)
                          for t,m,v in all_designs()
                          if v[1]<=r and v[2]<=p and v[3]<=e]
        best=min(feasible_designs)
        assert best==target,(name,best,target)
        print(name,'contract conditional on full response evaluator:',best)


def check_mccormick():
    # theta in [0,1], b in [0,theta], maximize b-theta*b.
    # Exact rational value of each piece LP relaxation (derivation in note).
    for n in (1,2,4,8,16,32):
        bounds=[(1-l)*u/(1+u-l) for j in range(n)
                for l,u in [(F(j,n),F(j+1,n))]]
        upper=max(bounds)
        assert F(1,4)<=upper<=F(1,4)+F(1,4*n)
        print('McCormick pieces',n,'upper',upper,'gap',upper-F(1,4))


if __name__=='__main__':
    main()
    check_joint_designs()
    check_mccormick()


def restricted_value(s,q,m):
    p,c=q
    return min(cost(a,s,p) for a in ACTIONS if feasible(a,s,c)
               and (m=='full' or (m=='balanced' and a[0]==a[1])
                    or (m=='first_only' and a[1]==0)))


def check_native_signals():
    # Restricted models predict their OWN capacity benefit, not the full system's.
    for m in ('balanced','first_only'):
        errors=[]
        for s in WORLDS:
            for p in WEIGHTS:
                modeled=restricted_value(s,(p,0),m)-restricted_value(s,(p,1),m)
                actual=VALUES[s,(p,0)]-VALUES[s,(p,1)]
                assert modeled==0
                errors.append(abs(modeled-actual))
        assert max(errors)==F(3,5)
        print(m,'native max economic response error even with exact knowledge:',max(errors))
    # Native reduced models cannot support both probes with a common lifting.
    # Charge a separate full-query evaluation module when using reduced decoders.
    arch_cost={'full':2,'balanced':1,'first_only':1}
    for external_cost in (0,1,2):
        ranked=[]
        for t,m,v in all_designs():
            if v[1]<=F(41,10) and v[2]<=2 and v[3]<=F(1,10):
                ranked.append((v[0]+arch_cost[m]+(external_cost if m!='full' else 0),t,m))
        best=min(v[0] for v in ranked)
        print('external response module cost',external_cost,'best designs', [v for v in ranked if v[0]==best])


if __name__=='__main__':
    check_native_signals()


def staged_regret(early,late):
    """First device irrevocably set before the late observation; second after."""
    out=F(0)
    for V in cells(early):
        for q in QUERIES:
            p,c=q
            branch={}
            for s in V:
                key=tuple(TESTS[t][1](s) for t in late)
                branch.setdefault(key,[]).append(s)
            candidates=[]
            for u in range(5):
                worst=F(0)
                for vset in branch.values():
                    rs=[max(regret((u,v),s,q) for s in vset)
                        for v in range(5) if all(feasible((u,v),s,c) for s in vset)]
                    if not rs:
                        break
                    worst=max(worst,min(rs))
                else:
                    candidates.append(worst)
            out=max(out,min(candidates))
    return out


def check_timing():
    for e,l in [((),()),((),('capacity',)),((),('orientation',)),
                ((),('orientation','capacity')),
                (('orientation',),('capacity',)),
                (('capacity',),('orientation',)),
                (('orientation','capacity'),())]:
        val=staged_regret(e,l)
        print('early',e,'late',l,'worst regret',val)
        assert val>=evaluate(e+l,'full')[1]
        assert val<=evaluate(e,'full')[1]
    assert staged_regret((),())==evaluate((),'full')[1]
    assert staged_regret(('orientation','capacity'),())==0


if __name__=='__main__':
    check_timing()


def check_coverage_stress():
    # Deliberately expanded family, justified only for this synthetic stress test.
    expanded=tuple(product((0,1,2),range(3,8)))
    def f(a,s):
        g=((3,1),(1,3),(2,2))[s[0]]
        return a[0]+2*a[1],24-g[0]*a[0]-g[1]*a[1]
    def j(a,s,q):
        p,c=q; y=f(a,s)
        return p*y[0]+(1-p)*y[1]
    opt={(s,q):min(j(a,s,q) for a in ACTIONS if feasible(a,s,q[1]))
         for s in expanded for q in QUERIES}
    old_actions={q:minimax(WORLDS,q,'full')[1] for q in QUERIES}
    violations=[(s,q,old_actions[q]) for s in expanded for q in QUERIES
                if not feasible(old_actions[q],s,q[1])]
    assert violations
    new_actions={q:min((max(j(a,s,q)-opt[s,q] for s in expanded),a)
                         for a in ACTIONS if all(feasible(a,s,q[1]) for s in expanded))
                 for q in QUERIES}
    assert all(feasible(new_actions[q][1],s,q[1]) for s in expanded for q in QUERIES)
    max_reg=max(r for r,a in new_actions.values())
    assert max_reg>=evaluate((),'full')[1]
    print('coverage stress: original decoder violations',len(violations),'of',len(expanded)*len(QUERIES))
    print('expanded family worlds',len(expanded),'exact worst regret',max_reg)
    print('one omitted-world violation',violations[0])
    # At baseline a=(0,0), every expanded world has the same output (0,24).
    assert all(f((0,0),s)==(0,24) for s in expanded)
    # If direct noiseless capacity test yields 3, original model library is empty.
    assert not any(s[1]==3 for s in WORLDS)

if __name__=='__main__':
    check_coverage_stress()
