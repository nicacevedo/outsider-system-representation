"""Measurement-conditioned factored design and independent certificate replay.
Synthetic integer sensors, binary mechanisms/actions, one resource. Standard library.
The producer imports the prior exact solver; the checker does not call its search.
"""
from itertools import product, combinations
from functools import lru_cache
from pathlib import Path
from runpy import run_path
from random import Random
from time import perf_counter
import json

m=run_path(str(Path(__file__).with_name('verify-factored-refinement.py')))
scan,master,rows_for,hit,holds=(m[k] for k in ('scan','master','rows_for','hit','holds'))

# Sensor (scope, coefficients, bias coefficient, reading, residual bound).
def compile_modes(n,measurements,biases):
    out=[]
    for b in biases:
        P=[]
        for S,w,c,y,e in measurements:
            T=frozenset(x for x in product((0,1),repeat=len(S)) if abs(sum(a*z for a,z in zip(w,x))+c*b-y)<=e)
            P.append((S,T))
        out.append((b,tuple(P)))
    return tuple(out)


def union_scan(L,E,B,a=None,q=0,kind='count',pin=()):
    vals=[scan(L,P,B,a,q,kind,pin) for _,P in E]
    if kind=='count': return sum(vals) # augmented (bias,x) count, NOT projection cardinality
    return max((v for v in vals if v is not None),default=None)


def project(L,E,scopes):
    M=[]; counts=[]; n=len(L)
    for S in scopes:
        values=tuple(product((0,1),repeat=len(S))) if S else tuple(range(n+1))
        row=[]
        for v in values:
            if S: c=union_scan(L,E,0,pin=tuple(zip(S,v)))
            else: c=union_scan(L,tuple((b,P+(((),frozenset((v,))),)) for b,P in E),0)
            row.append((v,c))
        M.append((S,frozenset(v for v,c in row if c))); counts.append(row)
    return tuple(M),counts


def endpoints(L,E,B,kind,q):
    l=union_scan(L,E,B,q=q,kind=kind+'-min'); h=union_scan(L,E,B,q=q,kind=kind+'-max')
    return (-l[0],h[0]),(l[1],h[1])


def decision(L,E,B,q,t):
    rows=set(); W=[]
    while True:
        a,_=master(len(L),tuple(sorted(rows)))
        if a is None: return None,tuple(dict.fromkeys(W))
        for k,lim in [('resource',B),('regret',t)]:
            v,w,_,_=union_scan(L,E,B,a,q,k)
            if v>lim:
                row=rows_for(L,w,B,q,t)[k=='regret']; assert row not in rows
                rows.add(row); W.append(w); break
        else: return a,()


def make_certificate(L,B,measurements,biases,scopes,cost):
    E=compile_modes(len(L),measurements,biases)
    assert union_scan(L,E,0)>0
    M,counts=project(L,E,scopes)
    # Last menu element is an exact implicit fallback, not a world list.
    fallback=len(M); assert len(cost)==fallback+1 and all(c>0 for c in cost)
    floors=[]; lower=[]
    for q in (0,1):
        lo=-1; hi=union_scan(L,E,B,(0,)*len(L),q,'regret')[0]
        while hi-lo>1:
            t=(hi+lo)//2
            if decision(L,E,B,q,t)[0] is None: lo=t
            else: hi=t
        floors.append(hi); lower.append(decision(L,E,B,q,hi-1)[1] if hi else ())
    targets=[(k,q,*endpoints(L,E,B,k,q)) for k,q in [('probe',0),('gain',0),('gain',1)]]
    def rejects(j,w):
        return not any(all(holds(p,w) for p in P) for b,P in E) if j==fallback else not holds(M[j],w)
    cuts=[]; proofs=[]
    while True:
        H=hit(cost,cuts); assert H is not None
        Z=E if fallback in H else ((0,tuple(M[j] for j in H)),)
        actions=[]; fail=None
        for q,t in enumerate(floors):
            a,W=decision(L,Z,B,q,t)
            if a is None: fail=('decision',q,W); break
            actions.append(a)
        if fail is None:
            for j,(k,q,iv,_) in enumerate(targets):
                got,W=endpoints(L,Z,B,k,q)
                if got!=iv: fail=('target',j,W); break
        if fail is None: break
        typ,j,W=fail
        C=frozenset(i for i in range(len(cost)) if any(rejects(i,w) for w in W))
        assert C and not C.intersection(H) and C not in cuts
        cuts.append(C); proofs.append((typ,j,W,tuple(sorted(C))))
    return dict(floors=floors,lower=lower,targets=targets,counts=counts,selected=H,actions=actions,conflicts=proofs)

# INDEPENDENT CHECKER. Rebuild local residual factors directly from sensor
# equations, not compile_modes. Use suffix recursion rather than forward scan.
def independent_modes(n,measurements,biases):
    E=[]
    for b in biases:
        P=[]
        for S,w,c,y,e in measurements:
            T=tuple(z for z in product((0,1),repeat=len(S)) if y-e<=c*b+sum(w[j]*z[j] for j in range(len(S)))<=y+e)
            P.append((tuple(S),T))
        E.append(tuple(P))
    return E


def shrink(P,x):
    out=[]
    for S,T in P:
        if S[0]==0:
            T=tuple(z[1:] for z in T if z[0]==x); S=S[1:]
        if not T: return None
        if S: out.append((tuple(i-1 for i in S),T))
    return tuple(out)


def independent_count(n,P,pin=(),allowed=None):
    pin=dict(pin); allowed=None if allowed is None else frozenset(allowed)
    @lru_cache(None)
    def rec(i,P,c):
        if i==n: return int(allowed is None or c in allowed)
        total=0
        for x in (0,1) if i not in pin else (pin[i],):
            Q=shrink(P,x)
            if Q is not None: total+=rec(i+1,Q,c+x if allowed is not None else 0)
        return total
    return rec(0,tuple(P),0)


def binary_vector(w,n):
    return isinstance(w,(tuple,list)) and len(w)==n and all(type(x) is int and x in (0,1) for x in w)


def value(L,w,B,q):
    # Exact-used-resource recursion, then max over <= capacity. Independent
    # of the producer's at-most-capacity update implementation.
    D={0:0}
    for i,x in enumerate(w):
        r,g=L[i][x]; N=dict(D)
        for z,v in D.items():
            if z+r<=B:
                k=z+r; candidate=v+g-q*r
                if k not in N or candidate>N[k]: N[k]=candidate
        D=N
    return max(D.values())


def verify_conflict(L,B,q,t,W):
    if type(q) is not int or q not in (0,1) or type(t) is not int: return False
    if not W or not all(binary_vector(w,len(L)) for w in W): return False
    rows=[]
    for w in W:
        r=tuple(L[i][x][0] for i,x in enumerate(w)); g=tuple(L[i][x][1]-q*r[i] for i,x in enumerate(w))
        rows.extend(((r,B),(tuple(-z for z in g),t-value(L,w,B,q))))
    # Different feasibility checker: group columns, then DP over residuals,
    # using per-row suffix minima. No producer master or learned constraints.
    G={}
    for i in range(len(L)):
        c=tuple(row[i] for row,rhs in rows); G[c]=G.get(c,0)+1
    groups=tuple(G.items()); k=len(groups)
    mins=[tuple(0 for _ in rows) for _ in range(k+1)]
    for i in range(k-1,-1,-1):
        c,m=groups[i]; mins[i]=tuple(v+min(0,m*x) for v,x in zip(mins[i+1],c))
    @lru_cache(None)
    def feasible(i,s):
        if any(x<y for x,y in zip(s,mins[i])): return False
        if i==k: return True
        c,m=groups[i]
        return any(feasible(i+1,tuple(x-z*y for x,y in zip(s,c))) for z in range(m+1))
    return not feasible(0,tuple(rhs for row,rhs in rows))


def independent_max(L,P,B,a,q,kind,allowed=None):
    n=len(L); allowed=None if allowed is None else frozenset(allowed)
    @lru_cache(None)
    def rec(i,P,c,z):
        if i==n: return 0 if allowed is None or c in allowed else None
        vals=[]
        for x in (0,1):
            Q=shrink(P,x)
            if Q is None: continue
            r,g=L[i][x]; g-=q*r
            for b in (0,1) if kind=='regret' else (0,):
                if z+r*b>B: continue
                v=rec(i+1,Q,c+x if allowed is not None else 0,z+r*b)
                if v is not None: vals.append(v+(g*(b-a[i]) if kind=='regret' else r*a[i]))
        return max(vals,default=None)
    return rec(0,tuple(P),0,0)


def independent_targets(L,P,B,kind,q,allowed=None):
    n=len(L); allowed=None if allowed is None else frozenset(allowed)
    # Exact used-resource profiles, with unreachable entries None.
    D={(tuple(P),0,(0,)+(None,)*(B+1),None)}
    for i in range(n):
        N=set()
        for Q,c,V,probe in D:
            for x in (0,1):
                T=shrink(Q,x)
                if T is None: continue
                r,g=L[i][x]; g-=q*r; W=list(V)
                if kind=='gain':
                    for z,v in enumerate(V):
                        if v is not None and z+r<=B+1:
                            k=z+r; W[k]=max(v+g,W[k]) if W[k] is not None else v+g
                N.add((T,c+x if allowed is not None else 0,tuple(W),r if i==0 and kind=='probe' else probe))
        D=N
    vals=[]
    for Q,c,V,probe in D:
        if allowed is not None and c not in allowed: continue
        vals.append(probe if kind=='probe' else max(v for v in V if v is not None)-max(v for v in V[:-1] if v is not None))
    return vals


def verify_certificate(L,B,measurements,biases,scopes,cost,cert):
    if not __debug__: raise RuntimeError('Certificate verification requires enabled assertions (no -O).')
    n=len(L)
    assert n>0 and type(B) is int and B>=0
    assert all(len(T)==2 and all(len(s)==2 and all(type(x) is int for x in s) and s[0]>0 for s in T) for T in L)
    assert biases and all(type(b) is int for b in biases) and len(set(biases))==len(biases)
    def valid_scope(S): return all(type(i) is int and 0<=i<n for i in S) and tuple(S)==tuple(sorted(set(S)))
    assert all(valid_scope(S) for S in scopes)
    assert all(S and valid_scope(S) and len(S)==len(w) and all(type(x) is int for x in (*w,c,y,e)) and e>=0 for S,w,c,y,e in measurements)
    assert len(cost)==len(scopes)+1 and all(type(x) is int and x>0 for x in cost)
    E=independent_modes(n,measurements,biases); assert sum(independent_count(n,P) for P in E)>0
    M=[]
    assert len(cert['counts'])==len(scopes) and len(cost)==len(scopes)+1
    for S,row in zip(scopes,cert['counts']):
        values=list(product((0,1),repeat=len(S))) if S else list(range(n+1))
        got=[]; assert len(row)==len(values)
        for v,(claim,count) in zip(values,row):
            assert (binary_vector(claim,len(S)) if S else type(claim) is int) and v==(tuple(claim) if S else claim)
            assert type(count) is int and count>=0
            z=sum(independent_count(n,P,tuple(zip(S,v)) if S else (),None if S else (v,)) for P in E)
            assert z==count
            if z: got.append(v)
        M.append((S,tuple(got)))
    def in_original(w):
        return binary_vector(w,n) and any(all(abs(sum(a*w[i] for i,a in zip(S,v))+c*b-y)<=e for S,v,c,y,e in measurements) for b in biases)
    def reject(j,w):
        if j==len(M): return not in_original(w)
        S,T=M[j]; return (tuple(w[i] for i in S) if S else sum(w)) not in T
    def target(w,k,q): return L[0][w[0]][0] if k=='probe' else value(L,w,B+1,q)-value(L,w,B,q)
    def interval(E,allowed,k,q):
        vals=[v for P in E for v in independent_targets(L,P,B,k,q,allowed)]
        return min(vals),max(vals)
    assert len(cert['targets'])==3 and len(cert['floors'])==len(cert['lower'])==len(cert['actions'])==2
    for (k,q,iv,W),(kk,qq) in zip(cert['targets'],(('probe',0),('gain',0),('gain',1))):
        assert (k,q)==(kk,qq) and type(q) is int and len(W)==2 and all(in_original(w) for w in W)
        assert len(iv)==2 and all(type(x) is int for x in iv)
        assert tuple(iv)==interval(E,None,k,q)==tuple(target(w,k,q) for w in W)
    for q,(t,W) in enumerate(zip(cert['floors'],cert['lower'])):
        assert type(t) is int and t>=0
        if t: assert all(in_original(w) for w in W) and verify_conflict(L,B,q,t-1,W)
        else: assert not W
    cuts=[]
    for typ,j,W,C in cert['conflicts']:
        assert W and all(binary_vector(w,n) for w in W)
        assert type(j) is int
        if typ=='decision':
            assert 0<=j<len(cert['floors']) and verify_conflict(L,B,j,cert['floors'][j],W)
        else:
            assert typ=='target' and 0<=j<len(cert['targets'])
            k,q,iv,_=cert['targets'][j]; vals=[target(w,k,q) for w in W]
            assert max(vals)-min(vals)>iv[1]-iv[0]
        assert C and all(type(i) is int for i in C)
        assert tuple(C)==tuple(i for i in range(len(cost)) if any(reject(i,w) for w in W))
        cuts.append(frozenset(C))
    assert all(type(j) is int for j in cert['selected'])
    H=frozenset(cert['selected']); assert len(H)==len(cert['selected']) and H<=set(range(len(cost)))
    assert all(H&C for C in cuts)
    price=sum(cost[j] for j in H)
    # Lower bound via independent bounded-cost search over necessary cuts.
    @lru_cache(None)
    def cheaper(H,left):
        if left<0: return False
        missing=next((C for C in cuts if not C&H),None)
        if missing is None: return True
        return any(cheaper(H|{j},left-cost[j]) for j in missing if cost[j]<=left)
    assert not cheaper(frozenset(),price-1)
    allowed=None
    if len(M) in H: Z=E
    else:
        Z=[tuple(M[j] for j in H if M[j][0])]
        counts=[set(M[j][1]) for j in H if not M[j][0]]
        if counts: allowed=set.intersection(*counts)
    for q,(t,a) in enumerate(zip(cert['floors'],cert['actions'])):
        assert binary_vector(a,n)
        for k,lim in [('resource',B),('regret',t)]:
            vals=[independent_max(L,P,B,a,q,k,allowed) for P in Z]
            assert max(v for v in vals if v is not None)<=lim
    for k,q,iv,W in cert['targets']: assert tuple(iv)==interval(Z,allowed,k,q)
    return price


def instance(n,seed=None,b=0,cal=True):
    rng=Random(seed); L=tuple(((1,4),(2,4)) if seed is None else ((1,rng.randint(1,7)),(2,rng.randint(1,7))) for i in range(n))
    # Raw measurement of each pair's count plus one shared bias. Actual
    # hidden pair assignment is (0,1); calibration reveals bias if selected.
    Y=tuple(((i,i+1),(1,1),1,1+b,0) for i in range(0,n,2))
    biases=(-1,0,1)
    # Reference is a real measurement row (zero coefficient on a dummy local variable).
    if cal: Y+=(((0,),(0,),1,b,0),)
    S=((),)+tuple((i,i+1) for i in range(n-1)); cost=(1,)+(2,)*(n-1)+(n+2,)
    return L,Y,biases,S,cost


def main():
    import copy
    # Same raw readings; with unknown persistent bias the true relation is
    # union of all-high, pair-complementary, all-low modes. Independent biases
    # would allow every binary assignment. Calibration identifies the mode.
    for n in (4,6,12,32):
        L,Y,bs,S,cost=instance(n,cal=False)
        c=union_scan(L,compile_modes(n,Y,bs),0)
        assert c==2**(n//2)+2
        print('raw ambiguity',n,'shared',c,'independent bias outer',2**n,'calibrated',2**(n//2))
    cases=[(4,None,6,False),(6,1,8,True),(6,3,4,True),(8,3,8,True),(12,1,12,True),(32,None,48,True)]
    for n,seed,B,cal in cases:
        L,Y,bs,S,cost=instance(n,seed,cal=cal); t=perf_counter(); cert=make_certificate(L,B,Y,bs,S,cost); prod=perf_counter()-t
        # JSON round trip is part of the certificate interface.
        raw=json.dumps(cert,separators=(',',':')); cert=json.loads(raw); t=perf_counter(); price=verify_certificate(L,B,Y,bs,S,cost,cert); check=perf_counter()-t
        print('certificate',n,seed,B,cal,'floor',cert['floors'],'targets',[x[2] for x in cert['targets']],'key',cert['selected'],'cost',price,'cuts',len(cert['conflicts']),'bytes',len(raw),'seconds producer/check',round(prod,4),round(check,4),flush=True)
        # Tamper with support count, action, claimed floor and repair cut.
        if n==6 and seed==1:
            edits=[]
            z=copy.deepcopy(cert); z['counts'][0][0][1]+=1; edits.append(z)
            z=copy.deepcopy(cert); z['actions'][0]=[1]*n; edits.append(z)
            z=copy.deepcopy(cert); z['floors'][0]-=1; edits.append(z)
            z=copy.deepcopy(cert); z['conflicts'][0][3]=[]; edits.append(z)
            for z in edits:
                try: verify_certificate(L,B,Y,bs,S,cost,z)
                except AssertionError: pass
                else: raise AssertionError('tampered certificate accepted')
            print('four tampered certificates rejected')
    # Noisy, overlapping raw measurement stress, including negative weights.
    rng=Random(2026)
    for j in range(30):
        n=5; L=tuple(((1,3),(2,4)) for _ in range(n)); bs=(-1,0,1)
        x=tuple(rng.randrange(2) for _ in range(n)); b=rng.choice(bs); Y=[]
        for S in ((0,2,4),(1,2),(0,3),(3,4)):
            w=tuple(rng.choice((-2,-1,1,2)) for _ in S); c=rng.choice((-1,0,1)); e=rng.randrange(2)
            y=sum(a*x[i] for i,a in zip(S,w))+c*b+rng.randint(-e,e); Y.append((S,w,c,y,e))
        Y=tuple(Y); E=compile_modes(n,Y,bs); Q=independent_modes(n,Y,bs)
        W=[(v,z) for v in bs for z in product((0,1),repeat=n) if all(abs(sum(a*z[i] for i,a in zip(S,w))+c*v-y)<=e for S,w,c,y,e in Y)]
        assert (b,x) in W and len(W)==union_scan(L,E,0)==sum(independent_count(n,P) for P in Q)
        S=((),(0,4),(1,3)); M,_=project(L,E,S)
        for s,T in M: assert T==frozenset(tuple(z[i] for i in s) if s else sum(z) for v,z in W)
    print('30 noisy overlapping measurement systems checked against raw-equation enumeration')
    # Zero-cost candidate: no evidence restrictions needed for a contract that
    # was already attainable on the entire binary product.
    L=(((1,3),(2,4)),)*2; Y=(); bs=(0,); S=((),(0,1)); cost=(1,2,4)
    cert=make_certificate(L,3,Y,bs,S,cost)
    assert verify_certificate(L,3,Y,bs,S,cost,json.loads(json.dumps(cert)))==0
    print('zero-cost certificate verified')
    # Held-out omitted bias: observed pair count+b=3 can be consistent with
    # wrong bias=1 and all-high; exact calibration b=2 falsifies assumed range.
    L,Y,bs,S,cost=instance(6,b=2,cal=False)
    assert union_scan(L,compile_modes(6,Y,bs),0)==1
    L,Y,bs,S,cost=instance(6,b=2,cal=True)
    assert union_scan(L,compile_modes(6,Y,bs),0)==0
    print('omitted bias: consistent wrong physical mode without reference; falsified with reference')
    print('All measurement-certificate assertions passed.')

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions must remain enabled (no -O).')
    main()
