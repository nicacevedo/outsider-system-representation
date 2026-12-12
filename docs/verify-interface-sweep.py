"""Finite relation-discovery and joint multi-resource profile regression.
Requires NumPy. Exact arithmetic on small synthetic integer inputs.
"""
from itertools import product, combinations
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from runpy import run_path
from collections import Counter
import numpy as np

m=run_path(str(Path(__file__).with_name('verify-sweep.py')))
worlds,generated,structured=(m[k] for k in ('worlds','generated','structured'))


def discover(V,K,mode):
    n=len(next(iter(V))); fibers={}
    for x in V: fibers.setdefault(tuple(x[i] for i in K),set()).add(x)
    J=tuple(i for i in range(n) if i not in K); total=0; decoded=set()
    for key,H in fibers.items():
        M=tuple(tuple(sorted({x[i] for x in H})) for i in J)
        allowed={sum(x[i] for i in J) for x in H}
        if mode=='interval': allowed=set(range(min(allowed),max(allowed)+1))
        if mode=='none': allowed=set(range(len(J)+1))
        # Exact count of product assignments in allowed additive states.
        counts={0:1}
        for A in M:
            nxt=Counter()
            for c,v in counts.items():
                for a in A: nxt[c+a]+=v
            counts=nxt
        total+=sum(v for c,v in counts.items() if c in allowed)
        # Brute force only for the validation oracle, not the count test.
        for z in product(*M):
            if sum(z) in allowed:
                d=dict(zip(K,key)); d.update(zip(J,z)); decoded.add(tuple(d[i] for i in range(n)))
    assert V<=decoded and total==len(decoded)
    assert (total==len(V))==(V==decoded)
    return total==len(V)


def relation_checks():
    A=tuple(product((0,1),repeat=3)); keys=[k for j in range(4) for k in combinations(range(3),j)]
    counts=Counter(); checks=0
    for mask in range(1,256):
        V={x for i,x in enumerate(A) if mask>>i&1}
        sizes=[]
        for mode in ('none','interval','support'):
            good=[]
            for K in keys:
                if discover(V,K,mode): good.append(len(K))
                checks+=1
            sizes.append(min(good)); counts[mode,min(good)]+=1
        assert sizes[0]>=sizes[1]>=sizes[2]
    print('relation checks',checks,'minimum key size distribution',sorted(counts.items()))
    for name,V in [('parity',{x for x in A if sum(x)%2==0}),('one-hot',{x for x in A if sum(x)==1}),('equality',{x for x in A if x[0]==x[1]})]:
        sizes=tuple(min(len(K) for K in keys if discover(V,K,mode)) for mode in ('none','interval','support'))
        print('relation',name,'min key without count/interval/support',sizes)
    assert discover({x for x in A if sum(x)%2==0},(),'support')
    assert not discover({x for x in A if sum(x)%2==0},(),'interval')


def update(profile,s,p,shape):
    # At-most-capacity curve on a 2D grid. Same mechanism across all curves.
    r,h,g=s[1:]; old=np.asarray(profile,dtype=np.int64).reshape(shape)
    v=old.copy()
    for a in (1,2):
        if r*a<shape[0] and h*a<shape[1]:
            np.maximum(v[r*a:,h*a:],old[:shape[0]-r*a,:shape[1]-h*a]+(g-p*r)*a,out=v[r*a:,h*a:])
    return tuple(map(int,v.ravel()))


def target(p0,p1,probe,B,shape):
    x,y=B; idx=lambda i,j:i*shape[1]+j
    return probe+tuple(v[idx(i,j)]-v[idx(x,y)] for v in (p0,p1) for i,j in ((x+1,y),(x,y+1)))


def compose(E,B):
    shape=(B[0]+2,B[1]+2); zero=(0,)*(shape[0]*shape[1]); out=set(); peak=0
    for S,L,U in E:
        V={(0,zero,zero,())}
        for i,T in enumerate(S):
            V={(c+s[0],update(p0,s,0,shape),update(p1,s,1,shape),(s[1],s[3]) if i==0 else probe)
               for c,p0,p1,probe in V for s in T if c+s[0]<=U}
            peak=max(peak,len(V))
        out.update(target(p0,p1,probe,B,shape) for c,p0,p1,probe in V if L<=c<=U)
    return out,peak


def full(E,B):
    W=worlds(E); A=np.array(tuple(product(range(3),repeat=len(E[0][0]))),dtype=np.int64)
    out=set(); unpaired=[]
    for w in W:
        R=np.array([s[1:3] for s in w],dtype=np.int64); use=A@R
        gs=np.array([s[3] for s in w],dtype=np.int64)
        v=[]; base=[]
        for p in (0,1):
            f=A@(gs-p*R[:,0]); vals=[int(f[(use<=np.array(b)).all(axis=1)].max()) for b in (B,(B[0]+1,B[1]),(B[0],B[1]+1))]
            v.extend([vals[1]-vals[0],vals[2]-vals[0]]); base.extend(vals)
        out.add((w[0][1],w[0][3],*v)); unpaired.append(base)
    gaps=[]
    for j in (0,3):
        for k in (1,2):
            independent=max(v[j+k] for v in unpaired)-min(v[j] for v in unpaired) - (min(v[j+k] for v in unpaired)-max(v[j] for v in unpaired))
            exact=max(v[2+(j//3)*2+k-1] for v in out)-min(v[2+(j//3)*2+k-1] for v in out)
            assert independent>=exact; gaps.append(independent-exact)
    return out,gaps


def coherent(V,scale):
    lo=tuple(map(min,zip(*V))); hi=tuple(map(max,zip(*V)))
    # Independent scalar midpoint minimizes weighted max absolute loss.
    r=max(F(h-l,2*d) for l,h,d in zip(lo,hi,scale))
    # If the estimate must be a possible JOINT target tuple, optimize over V.
    s=min(max(F(max(x-l,h-x),d) for x,l,h,d in zip(v,lo,hi,scale)) for v in V)
    assert s>=r
    return r,s


def profile_checks():
    rows=[]
    for seed in range(12):
        for noise in (0,1,3+seed%4):
            E,B=generated(1000+seed,3+seed%4,noise)
            V,peak=compose(E,B); W,gaps=full(E,B); assert V==W
            r,s=coherent(V,(1,4,3,3,3,3))
            rows.append((len(worlds(E)),len(V),peak,r,s,max(gaps)))
    print('joint profiles',len(rows),'world sums',sum(x[0] for x in rows),'distinct target tuple sums',sum(x[1] for x in rows),'peak profile states',max(x[2] for x in rows))
    print('coherent gap positive',sum(x[4]>x[3] for x in rows),'max gap',max(x[4]-x[3] for x in rows),'unpaired width inflation max',max(x[5] for x in rows))
    for n in (4,6,8):
        E,B=structured(n); V,peak=compose(E,B); W,gaps=full(E,B); assert V==W
        print('symmetric profile',n,'worlds',len(worlds(E)),'joint targets',len(V),'peak states per regime',peak,'coherent radii',coherent(V,(1,4,3,3,3,3)))


def evidence_coherence():
    e=run_path(str(Path(__file__).with_name('verify-evidence-sweep.py')))
    TESTS,W,obs,model,evaluate=(e[k] for k in ('TESTS','W','obs','model','evaluate'))
    count=positive=0; gap=F(0); by_design={}; costs=e['COST']
    for n in range(len(TESTS)+1):
        for T in combinations(TESTS,n):
            radii=[]
            for y in {tuple(obs(w,j) for j in T) for w in W}:
                V=set(evaluate(model(T,y,1))[3]); r,s=coherent(V,(1,3,2))
                count+=1; positive+=s>r; gap=max(gap,s-r); radii.append((r,s))
            by_design[T]=(max(r for r,s in radii),max(s for r,s in radii))
    print('coherence cells',count,'strict radius penalty',positive,'max weighted gap',gap)
    print('design-level worst radius penalty',sum(s>r for r,s in by_design.values()),'of',len(by_design))
    for tol in (F(1,2),F(1,4),F(0)):
        best=[]
        for i in (0,1): best.append(min((sum(costs[TESTS.index(j)] for j in T),T) for T,v in by_design.items() if v[i]<=tol))
        print('scientific tolerance',tol,'independent vs coherent min cost',best)


if __name__=='__main__':
    relation_checks(); profile_checks(); evidence_coherence(); print('All interface-sweep assertions passed.')
