"""Cross-check the analytical benchmark; requires numpy and scipy.
Finite grid checks are diagnostics, not continuous-domain certificates.
Run: python docs/verify-constructive.py
"""
from itertools import combinations
from math import isclose
import numpy as np
from scipy.optimize import linprog

def regret_floor(lo, hi, p, b=1.0):
    A = max(0.0, p-(1-p)*lo)
    B = max(0.0, (1-p)*hi-p)
    return (b*B/(A+B), b*A*B/(A+B)) if A+B else (0.0, 0.0)

def cell_lp(lo, hi, p_lo, p_hi, b=1.0):
    rows, rhs = [], []
    for theta in (lo, hi):
        for p in (p_lo, p_hi):
            d = p-(1-p)*theta
            rows.append([d, -1.0])
            rhs.append(b*min(0.0,d))
    result = linprog([0,1], A_ub=rows, b_ub=rhs,
                     bounds=[(0,b),(0,None)], method="highs")
    assert result.success, result.message
    return result.x

def check_scalar():
    for lo,hi in [(-.2,.8),(.5,.7),(-.2,0),(.1,.3)]:
        for p in np.linspace(0,1,21):
            a,r = regret_floor(lo,hi,p)
            a_lp,r_lp = cell_lp(lo,hi,p,p)
            assert isclose(r,r_lp,abs_tol=1e-8)
            A=max(0,p-(1-p)*lo)
            B=max(0,(1-p)*hi-p)
            assert isclose(max(A*a,B*(1-a)),r,abs_tol=1e-8)
    assert np.allclose(regret_floor(-.2,.8,.25),[7/15,14/75])
    assert np.allclose(cell_lp(-.2,.8,.2,.4),[11/24,143/600])
    assert np.allclose(regret_floor(.5,.7,.25),[1,0])
    print("Scalar formula and cell LP checks passed.")

def prospective_grid(e):
    p=np.linspace(.2,.4,101)
    if e==0:
        return max(regret_floor(-.2,.8,float(x))[1] for x in p)
    y=np.linspace(1-.8*e-.1,1+.2*e+.1,2001)
    lo=np.maximum(-.2,(1-y-.1)/e)
    hi=np.minimum(.8,(1-y+.1)/e)
    valid=lo<=hi+1e-12
    A=np.maximum(0,p[None,:]-(1-p[None,:])*lo[valid,None])
    B=np.maximum(0,(1-p[None,:])*hi[valid,None]-p[None,:])
    r=np.divide(A*B,A+B,out=np.zeros_like(A),where=A+B>0)
    return float(np.max(r))

def check_experiments():
    for e,expected in [(0,.198),(.5,.08),(.75,.04/.75),(.8,.05),(1,.04)]:
        result=prospective_grid(e)
        assert abs(result-expected)<1e-5,(e,result,expected)
        print(f"test intensity={e:g}, grid worst regret={result:.8f}")
    assert isclose(min(.5,.1/.8),.125)
    assert isclose(min(.5,.1/1),.1)

def check_conflicts():
    C=[set("ab"),set("bc"),set("ac")]
    H=[]
    for n in range(1,4):
        for h in combinations(range(3),n):
            if not set.intersection(*(C[s] for s in h)):
                if not any(set(h0)<=set(h) for h0 in H):
                    H.append(h)
    assert H==[(0,1,2)]
    experiments=[(1,(0,0,1)),(2,(0,1,0)),(4,(0,1,2))]
    designs=[]
    for n in range(4):
        for E in combinations(range(3),n):
            cost=sum(experiments[e][0] for e in E)
            cells={}
            for s in range(3):
                key=tuple(experiments[e][1][s] for e in E)
                cells.setdefault(key,[]).append(s)
            good=all(set.intersection(*(C[s] for s in cell)) for cell in cells.values())
            covers=all(any(len({experiments[e][1][s] for s in h})>1 for e in E) for h in H)
            assert good==covers
            full=all(len(cell)==1 for cell in cells.values())
            designs.append((cost,good,full))
    assert min(c for c,g,f in designs if g)==1
    assert min(c for c,g,f in designs if f)==3
    print("Conflict cover, decision cost 1, full-identification cost 3: passed.")

if __name__=="__main__":
    check_scalar()
    check_experiments()
    check_conflicts()
