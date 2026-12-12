"""Exact finite task-directed predicate selection; NumPy reference.
Outer predicates are valid on the maintained class, not learned truth.
"""
from itertools import product, combinations
from pathlib import Path
from runpy import run_path
from collections import Counter
import numpy as np

m=run_path(str(Path(__file__).with_name('verify-sweep.py')))
worlds,generated,structured=(m[k] for k in ('worlds','generated','structured'))


def bits(mask):
    while mask:
        bit=mask & -mask
        yield bit.bit_length()-1
        mask-=bit


def pack(flags):
    return sum(1<<i for i,x in enumerate(flags) if x)


class Problem:
    def __init__(self,E,B):
        self.n=n=len(E[0][0]); self.B=B
        true=set(worlds(E)); factors=tuple(tuple(sorted({w[i] for w in true})) for i in range(n))
        self.W=W=tuple(product(*factors)); self.full=(1<<len(W))-1
        self.true=pack(w in true for w in W)
        # Projection predicates are inferred from the explicit maintained relation.
        # The mode predicate instead uses the supplied regime library, not hidden truth.
        self.names=[]; self.cost=[]; self.reject=[]
        def add(name,c,feature):
            support={feature(w) for w in true}
            reject=pack(feature(w) not in support for w in W)
            self.names.append(name); self.cost.append(c); self.reject.append(reject)
            assert not reject & self.true
        add('type-count',1,lambda w:sum(s[0] for s in w))
        add('resource1-total',1,lambda w:sum(s[1] for s in w))
        add('resource2-total',1,lambda w:sum(s[2] for s in w))
        add('reward-total',1,lambda w:sum(s[3] for s in w))
        for i,j in combinations(range(n),2):
            add(f'pair-{i}-{j}',2,lambda w,i=i,j=j:(w[i],w[j]))
        add('shared-mode',3,lambda w:any(all(s in T for s,T in zip(w,S)) for S,L,U in E))
        # The exact relation is an expensive fallback; it establishes menu completeness.
        add('full-relation',2*n+4,lambda w:w)
        self.excluded=[pack(bool(r & (1<<i)) for r in self.reject) for i in range(len(W))]
        self.menu=tuple(sorted(range(1<<len(self.names)),key=lambda h:(sum(self.cost[j] for j in bits(h)),h)))
        self.A=A=np.array(tuple(product(range(3),repeat=n)),dtype=np.int64)
        R=np.array([[s[1:3] for s in w] for w in W],dtype=np.int64)
        G=np.array([[s[3] for s in w] for w in W],dtype=np.int64)
        use=np.einsum('wnr,an->war',R,A); self.safe=(use<=B).all(axis=2)
        self.reg=[]; gains=[]
        for g in (G,G-R[:,:,0]):
            f=g@A.T; v=np.where(self.safe,f,-10**9).max(axis=1)
            self.reg.append(v[:,None]-f)
            for j in range(2):
                bp=tuple(b+(i==j) for i,b in enumerate(B)); safe=(use<=bp).all(axis=2)
                gains.append(np.where(safe,f,-10**9).max(axis=1)-v)
        self.targets=np.column_stack((R[:,0,0],G[:,0],*gains))
        self.floor=tuple(int(reg[list(bits(self.true))].max(axis=0)[self.safe[list(bits(self.true))].all(axis=0)].min()) for reg in self.reg)
        self.width=tuple(map(int,np.ptp(self.targets[list(bits(self.true))],axis=0)))

    def outer(self,h):
        V=self.full
        for j in bits(h): V &= ~self.reject[j]
        assert V & self.true==self.true
        return V

    def price(self,h): return sum(self.cost[j] for j in bits(h))

    def witness(self,V,tol,width,exact=False):
        # Exact relation constraint has singleton witnesses.
        if exact:
            bad=V & ~self.true
            return [next(bits(bad))] if bad else None
        ids=list(bits(V))
        for q,t in enumerate(tol):
            good=self.safe & (self.reg[q]<=t)
            if good[ids].all(axis=0).any(): continue
            # Deletion-minimal infeasible world set, using exact action bitsets.
            masks={i:pack(good[i]) for i in ids}; all_actions=(1<<len(self.A))-1
            W=[]; common=all_actions
            for i in ids:
                x=common & masks[i]
                if x!=common: W.append(i); common=x
                if not common: break
            assert not common
            def intersect(ws):
                a=all_actions
                for j in ws: a &= masks[j]
                return a
            for i in W[:]:
                X=[j for j in W if j!=i]
                if not intersect(X): W=X
            assert not intersect(W) and all(intersect([j for j in W if j!=i]) for i in W)
            return W
        for j,t in enumerate(width):
            if t is None: continue
            lo=min(ids,key=lambda i:self.targets[i,j]); hi=max(ids,key=lambda i:self.targets[i,j])
            if self.targets[hi,j]-self.targets[lo,j]>t: return [lo,hi]
        return None

    def solve(self,tol,width,exact=False):
        cuts=[]; sizes=[]; calls=0
        while True:
            h=next((h for h in self.menu if all(h & cut for cut in cuts)),None)
            if h is None: return None,calls,sizes
            calls+=1; W=self.witness(self.outer(h),tol,width,exact)
            if W is None: return h,calls,sizes
            cut=0
            for i in W: cut |= self.excluded[i]
            assert not h & cut
            if not cut: return None,calls,sizes
            assert cut not in cuts
            cuts.append(cut); sizes.append(len(W))

    def adequate_direct(self,V,tol,width,exact=False):
        # Independent evaluator: no witness extraction or hitting-set logic.
        if exact: return V==self.true
        ids=list(bits(V)); safe=self.safe[ids].all(axis=0)
        for q,t in enumerate(tol):
            if not np.any(safe & (self.reg[q][ids].max(axis=0)<=t)): return False
        return all(t is None or int(w)<=t for w,t in zip(np.ptp(self.targets[ids],axis=0),width))

    def exhaustive(self,tol,width,exact=False):
        for i,h in enumerate(self.menu,1):
            if self.adequate_direct(self.outer(h),tol,width,exact): return h,i
        return None,len(self.menu)

    def greedy(self,tol,width,exact=False):
        h=(1<<len(self.names))-1
        for j in sorted(range(len(self.names)),key=lambda j:(-self.cost[j],j)):
            z=h & ~(1<<j)
            if self.witness(self.outer(z),tol,width,exact) is None: h=z
        return h


def run():
    rows=[]; patterns=Counter(); max_witness=0; total_witness=0
    cases=[(f'random-{i}-{d}',*generated(2000+i,3+i%2,d)) for i in range(12) for d in (0,1,3+i%2)]
    cases += [('structured',*structured(4))]
    S=tuple(((0,1,1,4),(1,2,1,4)) for i in range(4))
    cases += [('aggregate-critical',((S,1,1),),(5,4))]
    for name,E,B in cases:
        P=Problem(E,B); results=[]
        for contract in ('decision','joint','exact'):
            width=P.width if contract=='joint' else (None,)*6
            exact=contract=='exact'; h,c,sizes=P.solve(P.floor,width,exact)
            ref,k=P.exhaustive(P.floor,width,exact)
            assert h==ref and h is not None
            assert P.adequate_direct(P.outer(h),P.floor,width,exact)
            g=P.greedy(P.floor,width,exact)
            assert P.price(g)>=P.price(h)
            max_witness=max([max_witness]+sizes); total_witness+=sum(sizes)
            retained=P.outer(h).bit_count(); original=P.true.bit_count()
            rows.append((name,contract,P.price(h),P.price(g),c,k,retained,original))
            results.append(P.price(h)); patterns[contract,tuple(P.names[j] for j in bits(h))]+=1
            if name in ('structured','aggregate-critical'):
                print(name,contract,'cost',P.price(h),'predicates',[P.names[j] for j in bits(h)],'worlds',retained,original,'checks',c,k)
        assert results[0]<=results[1]<=results[2]
        # Information floor violation: no valid predicate selection can achieve it.
        if P.floor[0]>0: assert P.solve((P.floor[0]-1,P.floor[1]),(None,)*6)[0] is None
    for contract in ('decision','joint','exact'):
        rr=[r for r in rows if r[1]==contract]
        print(contract,'cases',len(rr),'cost sum',sum(r[2] for r in rr),'greedy sum',sum(r[3] for r in rr),'greedy worse',sum(r[3]>r[2] for r in rr),'checks witness/exhaustive',sum(r[4] for r in rr),sum(r[5] for r in rr),'strict outer',sum(r[6]>r[7] for r in rr))
        print('patterns',contract,sorted((str(k[1]),v) for k,v in patterns.items() if k[0]==contract))
    paired={name:{r[1]:r[2] for r in rows if r[0]==name} for name,E,B in cases}
    print('joint > decision',sum(v['joint']>v['decision'] for v in paired.values()),'exact > joint',sum(v['exact']>v['joint'] for v in paired.values()),'max witness',max_witness,'total witness entries',total_witness)
    # Coherence relative to each changing set is not downward closed.
    radius=lambda V:min(max(abs(x-y) for y in V) for x in V)
    assert radius((-1,0,1))==1 and radius((-1,1))==2
    print('All task-refinement assertions passed.')

if __name__=='__main__': run()
