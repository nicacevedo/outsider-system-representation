"""Factored predicate construction and nested exact conflict separation.
Standard library only. Finite binary mechanisms and actions; one resource.
No full world/action enumeration in the construction or synthesis path.
"""
from itertools import product, combinations
from functools import lru_cache
from collections import defaultdict
from random import Random
from time import perf_counter

# Local mechanism type bit x determines (resource, reward).
# Predicate = (scope, support); empty scope denotes global type-count support.
def holds(p,w):
    scope,S=p
    return (tuple(w[i] for i in scope) if scope else sum(w)) in S


def scan(L,P,B,a=None,q=0,kind='count',pin=()):
    """Frontier DP; return count or (extremum, witness, peak states).
    Scalar kinds: resource, regret, probe-min/max; profile: paired gain min/max.
    A profile is an entire fixed-mechanism at-most-budget value curve.
    """
    if not __debug__:
        raise RuntimeError('Separation verification requires enabled assertions (no -O).')
    n=len(L)
    if n==0 or type(B) is not int or B<0 or type(q) is not int:
        raise ValueError('Expected nonempty local library, nonnegative integer capacity and integer objective.')
    if not all(len(T)==2 and all(len(s)==2 and all(type(v) is int for v in s) and s[0]>0 for s in T) for T in L):
        raise ValueError('Expected two positive-resource integer local alternatives per module.')
    if kind not in ('count','resource','regret','probe-min','probe-max','gain-min','gain-max'):
        raise ValueError('Unknown separation kind.')
    if kind in ('resource','regret') and (not isinstance(a,(list,tuple)) or len(a)!=n or not all(type(x) is int and x in (0,1) for x in a)):
        raise ValueError('Expected a binary candidate action of length n.')
    # Materialize once: validation and later inference must see the same factors.
    P=tuple((tuple(S),tuple(T)) for S,T in P)
    for S,T in P:
        if not all(type(i) is int and 0<=i<n for i in S) or S!=tuple(sorted(set(S))):
            raise ValueError('Invalid factor scope.')
        if S:
            if not all(isinstance(z,tuple) and len(z)==len(S) and all(type(x) is int and x in (0,1) for x in z) for z in T):
                raise ValueError('Invalid binary factor support.')
        elif not all(type(c) is int and 0<=c<=n for c in T):
            raise ValueError('Invalid count support.')
    P=tuple((S,frozenset(T)) for S,T in P)
    pin=tuple(pin)
    if not all(type(i) is int and 0<=i<n and type(x) is int and x in (0,1) for i,x in pin) or len({i for i,x in pin})!=len(pin):
        raise ValueError('Invalid or duplicate pinned variable.')
    pinned=dict(pin); edges=[(s,T) for s,T in P if s]
    counts=[T for s,T in P if not s]; allowed=set(range(n+1))
    for T in counts: allowed.intersection_update(T)
    if not allowed: return 0 if kind=='count' else None
    track=bool(counts)
    frontier=[tuple(j for j in range(i) if any(j in s and max(s)>=i for s,T in edges)) for i in range(n+1)]
    ending=[[ (s,T) for s,T in edges if max(s)==i] for i in range(n)]
    profile=kind.startswith('gain'); regret=kind=='regret'; counting=kind=='count'
    init=(0,(),(0,)*(B+2) if profile else 0)
    D={init:1 if counting else (0,(),())}; peak=1
    for i in range(n):
        N={}
        for (c,f,z),rec in D.items():
            d=dict(zip(frontier[i],f))
            for x in range(2):
                if i in pinned and pinned[i]!=x: continue
                d[i]=x
                if any(tuple(d[j] for j in s) not in T for s,T in ending[i]): continue
                c1=c+x if track else 0
                if track and (c1>max(allowed) or c1+n-i-1<min(allowed)): continue
                f1=tuple(d[j] for j in frontier[i+1]); r,g=L[i][x]; g-=q*r
                for b in (range(2) if regret else (0,)):
                    if regret and z+r*b>B: continue
                    if profile:
                        z1=tuple(max(v,z[k-r]+g) if k>=r else v for k,v in enumerate(z))
                    else: z1=z+r*b if regret else 0
                    key=(c1,f1,z1)
                    if counting: N[key]=N.get(key,0)+rec; continue
                    v,w,bb=rec
                    delta=(r*a[i] if kind=='resource' else g*(b-a[i]) if regret else
                           (r if kind=='probe-max' else -r) if i==0 and kind.startswith('probe') else 0)
                    new=(v+delta,w+(x,),bb+(b,))
                    if key not in N or new[0]>N[key][0]: N[key]=new
        D=N; peak=max(peak,len(D))
    valid=[(z,rec) for (c,f,z),rec in D.items() if not track or c in allowed]
    if counting: return sum(rec for z,rec in valid)
    if not valid: return None
    sign=-1 if kind=='gain-min' else 1
    v,w,b=max(((sign*(z[B+1]-z[B]) if profile else rec[0],rec[1],rec[2]) for z,rec in valid))
    assert all(holds(p,w) for p in P)
    return v,w,b,peak


def oracle(L,w,B,q):
    V=[0]*(B+1)
    for i,x in enumerate(w):
        r,g=L[i][x]; g-=q*r
        V=[max(v,V[k-r]+g) if k>=r else v for k,v in enumerate(V)]
    return V[-1]


def rows_for(L,w,B,q,t):
    r=tuple(L[i][x][0] for i,x in enumerate(w)); g=tuple(L[i][x][1]-q*r[i] for i,x in enumerate(w))
    return (r,B),(tuple(-x for x in g),t-oracle(L,w,B,q))


def master(n,rows):
    # Identical columns may be grouped in the *current master*, not the model.
    # The complete search over group cardinalities is an exact feasibility test.
    groups=defaultdict(list)
    for i in range(n): groups[tuple(c[i] for c,r in rows)].append(i)
    G=list(groups.items()); rhs=tuple(r for c,r in rows); nodes=0
    tail=[tuple(0 for _ in rows)]*(len(G)+1)
    for k in range(len(G)-1,-1,-1):
        c,I=G[k]; tail[k]=tuple(v+min(0,x*len(I)) for v,x in zip(tail[k+1],c))
    @lru_cache(None)
    def dfs(k,slack):
        nonlocal nodes
        nodes+=1
        if any(x<y for x,y in zip(slack,tail[k])): return None
        if k==len(G): return ()
        c,I=G[k]
        for z in range(len(I),-1,-1):
            out=dfs(k+1,tuple(s-z*x for s,x in zip(slack,c)))
            if out is not None: return (z,)+out
        return None
    out=dfs(0,rhs)
    if out is None: return None,nodes
    a=[0]*n
    for (c,I),z in zip(G,out):
        for i in I[:z]: a[i]=1
    assert all(sum(x*y for x,y in zip(a,c))<=r for c,r in rows)
    return tuple(a),nodes


def decision(L,P,B,q,t):
    W=[]; rows=set(); trials=0; peak=0
    while True:
        a,nodes=master(len(L),tuple(sorted(rows)))
        if a is None:
            # A conflict of true candidate mechanisms; independently re-solve
            # using both full per-world rows rather than just generated cuts.
            assert master(len(L),tuple({row for w in W for row in rows_for(L,w,B,q,t)}))[0] is None
            return None,tuple(W),trials,peak
        trials+=1
        for kind,lim in [('resource',B),('regret',t)]:
            v,w,b,p=scan(L,P,B,a,q,kind); peak=max(peak,p)
            if v>lim:
                row=rows_for(L,w,B,q,t)[kind=='regret']
                assert row not in rows
                rows.add(row); W.append(w); break
        else: return a,(),trials,peak


def floor(L,P,B,q):
    lo=-1; hi=scan(L,P,B,(0,)*len(L),q,'regret')[0]
    while hi-lo>1:
        mid=(hi+lo)//2
        if decision(L,P,B,q,mid)[0] is None: lo=mid
        else: hi=mid
    return hi


def endpoints(L,P,B,kind,q=0):
    hi=scan(L,P,B,q=q,kind=kind+'-max'); lo=scan(L,P,B,q=q,kind=kind+'-min')
    return (-lo[0],hi[0]),(lo[1],hi[1]),max(lo[3],hi[3])


def derive(L,P,scopes):
    # Compute projected supports by conditional satisfiability, not world lists.
    menu=[]; n=len(L)
    for s in scopes:
        if s:
            T=frozenset(x for x in product((0,1),repeat=len(s)) if scan(L,P,0,pin=tuple(zip(s,x))))
        else:
            T=frozenset(c for c in range(n+1) if scan(L,P+(((),frozenset((c,))),),0))
        menu.append((s,T))
    return tuple(menu)


def hit(cost,cuts):
    """Branch on an unhit repair set, no precomputed subset list."""
    best=None; seen=set()
    def dfs(H):
        nonlocal best
        if H in seen: return
        seen.add(H); v=sum(cost[j] for j in H)
        if best is not None and v>best[0]: return
        missing=[C for C in cuts if not C&H]
        if not missing:
            key=(v,sum(1<<j for j in H))
            if best is None or key<best: best=key
            return
        for j in sorted(min(missing,key=len),key=lambda j:(cost[j],j)): dfs(H|frozenset((j,)))
    dfs(frozenset())
    return None if best is None else tuple(j for j in range(len(cost)) if best[1]>>j&1)


def contract(L,P,B,tol,targets):
    trials=peak=0
    for q,t in enumerate(tol):
        a,W,k,p=decision(L,P,B,q,t); trials+=k; peak=max(peak,p)
        if a is None: return W,trials,peak
    for kind,q,interval in targets:
        got,W,p=endpoints(L,P,B,kind,q); peak=max(peak,p)
        if got!=interval:
            assert got[0]<=interval[0]<=interval[1]<=got[1]
            # A width conflict, because the candidate contains the maintained set.
            return W,trials,peak
    return (),trials,peak


def refine(L,M,cost,B,tol,targets):
    cuts=[]; calls=trials=peak=largest=0
    while True:
        H=hit(cost,cuts)
        if H is None: return None,calls,trials,peak,largest
        W,k,p=contract(L,tuple(M[j] for j in H),B,tol,targets)
        calls+=1; trials+=k; peak=max(peak,p); largest=max(largest,len(set(W)))
        if not W: return H,calls,trials,peak,largest
        C=frozenset(j for j,p in enumerate(M) if any(not holds(p,w) for w in W))
        assert not C.intersection(H)
        if not C: return None,calls,trials,peak,largest
        assert C not in cuts; cuts.append(C)


def explicit(L,P,B,tol,targets):
    W=[w for w in product((0,1),repeat=len(L)) if all(holds(p,w) for p in P)]
    for q,t in enumerate(tol):
        R=[rows_for(L,w,B,q,t) for w in W]
        if not any(all(sum(x*y for x,y in zip(a,c))<=r for pair in R for c,r in pair) for a in product((0,1),repeat=len(L))): return False
    for kind,q,iv in targets:
        z=[L[0][w[0]][0] if kind=='probe' else oracle(L,w,B+1,q)-oracle(L,w,B,q) for w in W]
        if (min(z),max(z))!=iv: return False
    return True


def instance(n,seed=None):
    rng=Random(seed); L=tuple(((1,4),(2,4)) if seed is None else ((1,rng.randint(1,7)),(2,rng.randint(1,7))) for i in range(n))
    # Disjoint blocks with exactly one high-resource device per block.
    P=tuple(((i,i+1),frozenset(((0,1),(1,0)))) for i in range(0,n,2))
    scopes=((),)+tuple((i,i+1) for i in range(n-1)); M=derive(L,P,scopes)
    assert scan(L,P,0)==scan(L,M,0)==2**(n//2)
    return L,P,M,(1,)+(2,)*(n-1),3*n//2


def frontier_checks():
    # Overlapping, nonadjacent predicates and noninterval count support.
    rng=Random(31415); checks=0
    for case in range(24):
        n=5; B=5; L=tuple(((1,rng.randrange(-2,7)),(2,rng.randrange(-2,7))) for _ in range(n))
        # Ensure nonempty by retaining a randomly selected witness in every factor.
        w0=tuple(rng.randrange(2) for _ in range(n)); P=[]
        for s in ((0,3),(1,3),(1,4)):
            P.append((s,frozenset(x for x in product((0,1),repeat=2) if x==tuple(w0[i] for i in s) or rng.randrange(2))))
        P.append(((),frozenset(x for x in range(n+1) if x==sum(w0) or rng.randrange(2)))); P=tuple(P)
        W=[w for w in product((0,1),repeat=n) if all(holds(p,w) for p in P)]
        assert scan(L,P,B)==len(W)
        a=tuple(rng.randrange(2) for _ in range(n)); A=tuple(product((0,1),repeat=n))
        rmax=max(sum(L[i][x][0]*a[i] for i,x in enumerate(w)) for w in W)
        assert scan(L,P,B,a,0,'resource')[0]==rmax
        for q in (0,1):
            def brute(w,cap):
                return max(sum((L[i][x][1]-q*L[i][x][0])*b[i] for i,x in enumerate(w)) for b in A if sum(L[i][x][0]*b[i] for i,x in enumerate(w))<=cap)
            vals=[brute(w,B) for w in W]
            assert vals==[oracle(L,w,B,q) for w in W]
            reg=max(v-sum((L[i][x][1]-q*L[i][x][0])*a[i] for i,x in enumerate(w)) for w,v in zip(W,vals))
            assert scan(L,P,B,a,q,'regret')[0]==reg
            gain=[brute(w,B+1)-v for w,v in zip(W,vals)]
            assert endpoints(L,P,B,'gain',q)[0]==(min(gain),max(gain)); checks+=1
        # Verify a projected nonadjacent scope independently.
        s=(0,4); assert derive(L,P,(s,))[0][1]==frozenset(tuple(w[i] for i in s) for w in W)
    print('frontier stress: 24 relations,',checks,'regret/gain comparisons, explicit brute-force oracle checks')


def run():
    frontier_checks()
    additional=0
    for n in (4,6):
        for seed in range(6):
            L,P,M,cost,B=instance(n,seed); tol=tuple(floor(L,P,B,q) for q in (0,1)); targets=tuple((kind,q,endpoints(L,P,B,kind,q)[0]) for kind,q in [('probe',0),('gain',0),('gain',1)])
            for T in ((),targets):
                H,k,tr,peak,w=refine(L,M,cost,B,tol,T)
                candidates=sorted((sum(cost[j] for j in H),sum(1<<j for j in H),H) for m in range(len(M)+1) for H in combinations(range(len(M)),m))
                ref=next(H for c,mask,H in candidates if explicit(L,tuple(M[j] for j in H),B,tol,T))
                assert H==ref
            additional+=len(H)>1
            print('small',n,seed,'floor',tol,'joint key',H,'calls',k,'peak',peak,flush=True)
    assert additional==3
    print('joint contracts requiring more than count alone:',additional)
    # A genuinely nontrivial larger heterogeneous case. No explicit universe.
    L,P,M,cost,B=instance(10,1); tol=tuple(floor(L,P,B,q) for q in (0,1))
    targets=tuple((kind,q,endpoints(L,P,B,kind,q)[0]) for kind,q in [('probe',0),('gain',0),('gain',1)])
    H,k,tr,peak,w=refine(L,M,cost,B,tol,targets)
    assert H is not None and not contract(L,tuple(M[j] for j in H),B,tol,targets)[0]
    print('heterogeneous scale',10,'floor',tol,'joint key',H,'targets',targets,'calls',k,'trials',tr,'peak',peak,'witness',w)
    # Binding capacities: genuinely nonzero paired responses, and a query-driven
    # refinement that decision-only optimization would not discover.
    for n,seed,B in ((6,0,5),(6,1,8),(6,3,4),(8,3,8),(10,1,10),(12,1,12)):
        L,P,M,cost,_=instance(n,seed); tol=tuple(floor(L,P,B,q) for q in (0,1))
        targets=tuple((kind,q,endpoints(L,P,B,kind,q)[0]) for kind,q in [('probe',0),('gain',0),('gain',1)])
        d=refine(L,M,cost,B,tol,()); j=refine(L,M,cost,B,tol,targets)
        assert d[0] is not None and j[0] is not None
        dc,jc=(sum(cost[i] for i in h[0]) for h in (d,j)); assert dc<=jc
        assert any(iv[1]>0 for kind,q,iv in targets if kind=='gain')
        if n==6:
            assert dc<jc
            menu=sorted((sum(cost[i] for i in H),sum(1<<i for i in H),H) for k in range(len(M)+1) for H in combinations(range(len(M)),k))
            for h,T in ((d,()),(j,targets)):
                assert h[0]==next(H for c,mask,H in menu if explicit(L,tuple(M[i] for i in H),B,tol,T))
        print('binding',n,seed,B,'floor',tol,'targets',targets,'decision/joint',d,j,'costs',dc,jc,'worlds',scan(L,P,0),scan(L,tuple(M[i] for i in j[0]),0),flush=True)
    for n in (8,12,16,24,32):
        start=perf_counter(); L,P,M,cost,B=instance(n); tol=(0,0)
        # Verify exact floor using a feasible full-service action and regret DP.
        for q in (0,1): assert scan(L,P,B,(1,)*n,q,'regret')[0]==0
        targets=tuple((kind,q,endpoints(L,P,B,kind,q)[0]) for kind,q in [('probe',0),('gain',0),('gain',1)])
        H,k,tr,peak,w=refine(L,M,cost,B,tol,targets)
        assert H==(0,)
        print('scale',n,'original',scan(L,P,0),'outer',scan(L,(M[0],),0),'key',H,'calls',k,'trials',tr,'peak',peak,'witness',w,'seconds',round(perf_counter()-start,3),flush=True)
    print('All factored refinement assertions passed.')

if __name__=='__main__': run()
