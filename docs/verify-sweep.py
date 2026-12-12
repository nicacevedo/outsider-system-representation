"""Exact multi-resource separation with aggregate evidence. Python + NumPy.
Fixed synthetic seeds; each mode = (local factors, lower count, upper count).
Local type s = (count contribution, resource 1, resource 2, reward slope).
"""
from itertools import product
from random import Random
from time import perf_counter
from statistics import median
import numpy as np


def dot(x,y): return sum(a*b for a,b in zip(x,y))


def worlds(E):
    return tuple(sorted({w for S,L,U in E for w in product(*S) if L<=sum(s[0] for s in w)<=U}))


def separate(E,B,a,kind):
    # kind 0,1: maximum actual resource; kind 2: worst same-world regret.
    best=None
    for S,L,U in E:
        D={(0,0,0):(0,(),())}
        for i,T in enumerate(S):
            N={}
            for (c,x,y),(v,w,b) in D.items():
                for s in T:
                    t,r,h,g=s
                    if c+t>U: continue
                    for j in (range(3) if kind==2 else (0,)):
                        z=(c+t,x+r*j,y+h*j)
                        if z[1]>B[0] or z[2]>B[1]: continue
                        d=g*(j-a[i]) if kind==2 else s[kind+1]*a[i]
                        rec=(v+d,w+(s,),b+(j,))
                        if z not in N or rec[0]>N[z][0]: N[z]=rec
            D=N
        for (c,x,y),rec in D.items():
            if L<=c<=U and (best is None or rec[0]>best[0]): best=rec
    if best is None: raise ValueError('inconsistent evidence')
    v,w,b=best
    assert any(L<=sum(s[0] for s in w)<=U and all(s in T for s,T in zip(w,S)) for S,L,U in E)
    if kind==2:
        assert all(dot([s[j+1] for s in w],b)<=B[j] for j in range(2))
        assert v==dot([s[3] for s in w],[y-x for x,y in zip(a,b)])
    else: assert v==dot([s[kind+1] for s in w],a)
    return best


def signature_groups(E):
    n=len(E[0][0]); keys=[tuple(S[i] for S,L,U in E) for i in range(n)]
    return tuple(max((j for j in range(i) if keys[j]==keys[i]),default=-1) for i in range(n))


def master(n,rows,prev):
    """Exact integer threshold feasibility; each row is c*a<=rhs."""
    suffix=[]
    for c,rhs in rows:
        m=[0]*(n+1)
        for i in range(n-1,-1,-1): m[i]=m[i+1]+min(0,2*c[i])
        suffix.append(m)
    nodes=0
    def dfs(a,slack):
        nonlocal nodes
        nodes+=1; i=len(a)
        if any(s<m[i] for s,m in zip(slack,suffix)): return None
        if i==n: return a
        for x in range(2,-1 if prev[i]<0 else a[prev[i]]-1,-1):
            out=dfs(a+(x,),tuple(s-c[i]*x for s,(c,r) in zip(slack,rows)))
            if out is not None: return out
        return None
    a=dfs((),tuple(r for c,r in rows))
    if a is not None: assert all(dot(c,a)<=r for c,r in rows)
    return a,nodes


def exchange(E,B,sym=True):
    n=len(E[0][0]); prev=signature_groups(E) if sym else (-1,)*n
    incumbent=(0,)*n; ub=separate(E,B,incumbent,2)[0]
    safe=set(); regret=set(); calls=1; nodes=0; trials=0
    while ub>0:
        rows=tuple(sorted(safe))+tuple((c,ub-1-v) for c,v in sorted(regret))
        a,nn=master(n,rows,prev); nodes+=nn
        if a is None: break
        trials+=1; violated=False
        for j in range(2):
            v,w,b=separate(E,B,a,j); calls+=1
            if v>B[j]:
                row=(tuple(s[j+1] for s in w),B[j]); assert row not in safe
                safe.add(row); violated=True
        if violated: continue
        v,w,b=separate(E,B,a,2); calls+=1
        if v<ub: incumbent,ub=a,v
        else:
            row=(tuple(-s[3] for s in w),dot([s[3] for s in w],b))
            assert row not in regret; regret.add(row)
    assert ub>=0
    return ub,incumbent,(trials,calls,nodes,len(safe),len(regret))


def baseline(E,B):
    W=worlds(E); n=len(E[0][0]); A=np.array(tuple(product(range(3),repeat=n)),dtype=np.int64)
    R=np.array([[s[1:3] for s in w] for w in W],dtype=np.int64)
    G=np.array([[s[3] for s in w] for w in W],dtype=np.int64)
    use=np.einsum('wnr,an->war',R,A)
    feasible=(use<=np.array(B)).all(axis=2)
    reward=G@A.T
    oracle=np.where(feasible,reward,-10**9).max(axis=1)
    common=feasible.all(axis=0)
    regret=(oracle[:,None]-reward).max(axis=0)
    opt=int(regret[common].min())
    other=(use<=np.array((B[0]+1,B[1]))).all(axis=2)
    gain=np.where(other,reward,-10**9).max(axis=1)-oracle
    return opt,W,A,common,regret,gain


def outer(E,mode):
    n=len(E[0][0])
    if mode=='count': return tuple((S,0,n) for S,L,U in E)
    return ((tuple(tuple(sorted({s for S,L,U in E for s in S[i]})) for i in range(n)),0,n),)


def generated(seed,n,noise):
    rng=Random(seed); E=[]; m=n//2
    for k in range(2):
        S=tuple(tuple((t,rng.randint(1,3),rng.randint(1,3),rng.randint(-3,12)) for t in (0,1)) for i in range(n))
        E.append((S,max(0,m-noise),min(n,m+noise)))
    return tuple(E),(n+1,n+2)


def structured(n):
    return tuple((tuple(tuple((t,1 if (i<n//2)==(k==0) else 2,2 if (i<n//2)==(k==0) else 1,8+2*t if (i<n//2)==(k==0) else 4+2*t) for t in (0,1)) for i in range(n)),n//2,n//2) for k in (0,1)),(n+1,n+2)


def audit():
    stats=[]; tests=0; safe_tests=0
    for seed in range(12):
        n=3+seed%4; last=None
        for noise in (0,1,n):
            E,B=generated(1000+seed,n,noise); b=baseline(E,B)
            val,a,log=exchange(E,B)
            assert val==b[0] and all(separate(E,B,a,j)[0]<=B[j] for j in range(2))
            assert separate(E,B,a,2)[0]==val
            ids=range(len(b[2])) if n<=4 else range(0,len(b[2]),17)
            for i in ids:
                x=tuple(map(int,b[2][i])); safe=all(separate(E,B,x,j)[0]<=B[j] for j in range(2))
                assert safe==bool(b[3][i])
                if safe:
                    assert separate(E,B,x,2)[0]==int(b[4][i]); safe_tests+=1
                tests+=1
            if last is not None: assert last<=val
            last=val
            Ec=outer(E,'count'); Er=outer(E,'all')
            vc,ac,_=exchange(Ec,B); vr,ar,_=exchange(Er,B)
            actual=separate(E,B,ar,2)[0]; countactual=separate(E,B,ac,2)[0]
            assert val<=countactual<=vc<=vr and val<=actual<=vr
            assert all(separate(E,B,ar,j)[0]<=B[j] for j in range(2))
            w=b[1][0]; nominal=((tuple((s,) for s in w),0,n),)
            vn,an,_=exchange(nominal,B); assert vn==0
            bad=any(separate(E,B,an,j)[0]>B[j] for j in range(2))
            stats.append((seed,n,noise,len(b[1]),int(b[3].sum()),val,vc,vr,actual,int(bad),*log,int(b[5].min()),int(b[5].max()),countactual))
    print('cases',len(stats),'candidate safety checks',tests,'safe regret checks',safe_tests)
    print('seed,n,noise,worlds,safe,opt,count_outer,rect_outer,rect_actual,nominal_unsafe,trials,calls,nodes,safety_cuts,regret_cuts,gain_min,gain_max,count_actual')
    for row in stats: print(','.join(map(str,row)))
    for j in (6,7,8,17): print('gap column',j,'positive',sum(r[j]>r[5] for r in stats),'max',max(r[j]-r[5] for r in stats),'mean',sum(r[j]-r[5] for r in stats)/len(stats))
    print('nominal unsafe cases',sum(r[9] for r in stats))
    print('exact master trials total/max',sum(r[10] for r in stats),max(r[10] for r in stats))
    V={x for x in product((0,1),repeat=3) if sum(x)%2==0}
    assert len(V)==4 and all(len({(x[i],x[j]) for x in V})==4 for i,j in ((0,1),(0,2),(1,2)))
    print('parity: all pairwise projections full, product adds four impossible tuples')


def scaling():
    for n in (4,6,8,10,12):
        E,B=structured(n); times=[]
        for _ in range(3):
            t=perf_counter(); v,a,log=exchange(E,B); times.append(perf_counter()-t)
        if n<=8:
            t=perf_counter(); b=baseline(E,B); direct_time=perf_counter()-t
            assert v==b[0]
        else: direct_time=None
        if n<=6: assert exchange(E,B,False)[0]==v
        print('scale',n,'opt',v,'a',a,'trial/call/node/cuts',log,'median seconds',median(times),'direct single seconds',direct_time)


if __name__=='__main__':
    audit(); scaling(); print('All sweep assertions passed.')
