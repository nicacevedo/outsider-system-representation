"""Independent benchmark replication and new certificate checks (numpy/scipy).
Run: python docs/verify-audit.py. Floating LP checks are not formal certificates.
"""
from fractions import Fraction as F
from itertools import product, combinations
from math import sqrt
import sys
import numpy as np
import scipy
from scipy.optimize import linprog


def scalar():
    def floor(lo, hi, p):
        a, b = max(0, p-(1-p)*lo), max(0, (1-p)*hi-p)
        return (b/(a+b), a*b/(a+b)) if a+b else (0, 0)
    for lo, hi in [(-.2,.8),(.5,.7),(-.2,0),(.1,.3)]:
        for p in np.linspace(0,1,21):
            d = np.array([p-(1-p)*lo,p-(1-p)*hi])
            r = linprog([0,1], A_ub=np.c_[d,[-1,-1]], b_ub=np.minimum(0,d),
                        bounds=[(0,1),(0,None)], method='highs')
            assert r.success and abs(r.fun-floor(lo,hi,p)[1]) < 1e-8
    assert np.allclose(floor(-.2,.8,.25), [7/15,14/75])
    d = np.array([p-(1-p)*t for p,t in product([.2,.4],[-.2,.8])])
    r = linprog([0,1], A_ub=np.c_[d,-np.ones(4)], b_ub=np.minimum(0,d),
                bounds=[(0,1),(0,None)], method='highs')
    assert r.success and np.allclose(r.x,[11/24,143/600])
    for e, target in [(0,.198),(.5,.08),(.75,.04/.75),(.8,.05),(1,.04)]:
        p = np.linspace(.2,.4,101)[None,:]
        if e:
            y = np.linspace(1-.8*e-.1,1+.2*e+.1,2001)
            lo,hi = np.maximum(-.2,(1-y-.1)/e),np.minimum(.8,(1-y+.1)/e)
            ok = lo <= hi+1e-12
            lo,hi = lo[ok,None],hi[ok,None]
        else:
            lo,hi = -.2,.8
        a,b = np.maximum(0,p-(1-p)*lo),np.maximum(0,(1-p)*hi-p)
        v = np.divide(a*b,a+b,out=np.zeros_like(a),where=a+b>0)
        assert abs(v.max()-target)<1e-5
    print('Scalar: 84 LP comparisons, cell LP, five experiment grids passed.')


def conflicts():
    # Exhaust all 7^3 nonempty acceptable subsets of three answers and
    # all 2^3 binary observation patterns for each of two tests.
    subsets = [frozenset(i for i in range(3) if mask>>i&1) for mask in range(1,8)]
    patterns = list(product(range(2),repeat=3))
    hs = [h for n in (1,2,3) for h in combinations(range(3),n)]
    count = 0
    for C in product(subsets,repeat=3):
        bad = [h for h in hs if not frozenset.intersection(*(C[s] for s in h))]
        for obs in product(patterns,repeat=2):
            cells = {}
            for s in range(3): cells.setdefault(tuple(o[s] for o in obs),[]).append(s)
            good = all(frozenset.intersection(*(C[s] for s in cell)) for cell in cells.values())
            covered = all(any(len({o[s] for s in h})>1 for o in obs) for h in bad)
            assert good == covered
            count += 1
    print('Finite conflict-cover equivalence:',count,'instances passed.')


def coupled():
    S=list(product(range(2),(4,6)))
    P=[F(i,5) for i in range(1,5)]
    Q=list(product(P,range(2)))
    A=list(product(range(5),repeat=2))
    def feasible(a,s,q): return sum(a)<=s[1]+q[1]
    def cost(a,s,q):
        p,_=q; g=((3,1),(1,3),(2,2))[s[0]]
        return p*(a[0]+2*a[1])+(1-p)*(24-g[0]*a[0]-g[1]*a[1])
    def allowed(a,m): return m==0 or (m==1 and a[0]==a[1]) or (m==2 and a[1]==0)
    def values(U,m=0):
        return {(s,q):min(cost(a,s,q) for a in A if feasible(a,s,q) and allowed(a,m))
                for s,q in product(U,Q)}
    V=values(S)
    def solve(U,q,m=0,v=V):
        return min((max(cost(a,s,q)-v[s,q] for s in U),a) for a in A
                   if allowed(a,m) and all(feasible(a,s,q) for s in U))
    def parts(U,T):
        # index 2 is the redundant aggregate observation
        key=lambda s:tuple(s[i] if i<2 else 4 for i in T)
        return list({key(s):[t for t in U if key(t)==key(s)] for s in U}.values())
    def evaluate(T,m):
        U=parts(S,T)
        r=max(solve(u,q,m)[0] for u,q in product(U,Q))
        phys=max(F(max(s[0] for s in u)-min(s[0] for s in u))*2 for u in U)
        gain=lambda s,p:V[s,(p,0)]-V[s,(p,1)]
        econ=max((max(gain(s,p) for s in u)-min(gain(s,p) for s in u))/2 for u,p in product(U,P))
        return r,phys,econ
    expected=[(F(22,5),F(24,5),F(37,5)),(F(18,5),F(4),F(37,5)),
              (F(6,5),F(24,5),F(37,5)),(F(0),F(4),F(37,5))]
    for T,truth in zip([(),(1,),(0,),(0,1)],expected):
        assert tuple(evaluate(T,m)[0] for m in range(3))==truth
        assert evaluate(T,0)[1:]==((0,0) if 0 in T else (2,F(1,10)))
    designs=[]
    for n in range(4):
        for T in combinations(range(3),n):
            for m in range(3):
                e=evaluate(T,m)
                if 2 in T: assert e==evaluate(tuple(i for i in T if i!=2),m)
                designs.append((sum((2,1,1)[i] for i in T)+(2 if m==0 else 1),T,m,e))
    for tol,wanted in [((F(41,10),2,F(1,10)),2),((F(3,2),0,0),4),((0,0,0),5)]:
        assert min(d[0] for d in designs if all(x<=y for x,y in zip(d[3],tol)))==wanted
    for gamma,wanted in [(0,2),(1,3),(2,3)]:
        assert min(d[0]+(gamma if d[2] else 0) for d in designs
                   if all(x<=y for x,y in zip(d[3],(F(41,10),2,F(1,10)))))==wanted
    for m in (1,2):
        W=values(S,m)
        assert all(W[s,(p,0)]==W[s,(p,1)] for s,p in product(S,P))
        assert max(V[s,(p,0)]-V[s,(p,1)] for s,p in product(S,P))==F(3,5)
    def staged(E,L):
        return max(min(max(min(max(cost((a,b),s,q)-V[s,q] for s in C)
                               for b in range(5) if all(feasible((a,b),s,q) for s in C))
                           for C in parts(U,L)) for a in range(5)) for U,q in product(parts(S,E),Q))
    for E,L,v in [((),(),F(22,5)),((),(1,),F(18,5)),((),(0,),F(22,5)),
                  ((),(0,1),F(18,5)),((0,),(1,),F(6,5)),((1,),(0,),F(18,5)),((0,1),(),0)]:
        assert staged(E,L)==v
    U=list(product(range(3),range(3,8))); W=values(U)
    assert sum(not feasible(solve(S,q)[1],s,q) for s,q in product(U,Q))==12
    assert max(solve(U,q,v=W)[0] for q in Q)==F(33,5)
    assert all(feasible(solve(U,q,v=W)[1],s,q) for s,q in product(U,Q))
    for n,v in zip((1,2,4,8,16,32),(F(1,2),F(1,3),F(3,10),F(5,18),F(9,34),F(17,66))):
        assert max((1-F(j,n))*F(j+1,n)/(1+F(1,n)) for j in range(n))==v
    print('Coupled: 24 designs, 7 timing schedules, 120 stress pairs, native signals and six exact bounds passed.')


def matrix_uncertainty():
    # (1+theta)b<=1, 0<=theta,b<=1, action a=1/2, objective -theta*b.
    # Maximize z-theta/2, z=theta*b. Four McCormick inequalities per box.
    truth=(3-2*sqrt(2))/2
    previous=float('inf')
    for n in (1,2,4,8,16,32):
        upper=-float('inf')
        for j in range(n):
            l,u=j/n,(j+1)/n
            r=linprog([.5,0,-1], A_ub=[[0,l,-1],[1,u,-1],[0,-u,1],[-1,-l,1],[0,1,1]],
                      b_ub=[0,u,0,-l,1],bounds=[(l,u),(0,1),(0,1)],method='highs')
            assert r.success
            upper=max(upper,-r.fun)
        delta=1/(4*n)
        bound=delta+delta/(1+delta)
        assert truth-1e-9<=upper<=truth+bound+1e-9
        assert upper<=previous+1e-9
        previous=upper
        print(f'Uncertain matrix n={n:2d}: upper={upper:.9f}, true={truth:.9f}, bound gap={bound:.9f}')


if __name__=='__main__':
    print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__)
    scalar(); conflicts(); coupled(); matrix_uncertainty()
    print('All independent audit assertions passed.')
