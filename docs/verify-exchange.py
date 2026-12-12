"""Witness exchange for a small continuous two-mechanism minimax problem.
Run alongside verify-joint.py; all certificates use rational arithmetic.
The sampled witnesses are lower bounds, never global upper certificates.
"""
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path
from itertools import product

helpers=run_path(str(Path(__file__).with_name('verify-joint.py')))
dot, vertices, box_rows, safe_max=(helpers[k] for k in ('dot','vertices','box_rows','safe_max'))
L,U=F(1,8),F(3,8)
p=F(1,5)
# k0 has high first-device effectiveness, k1 high second-device effectiveness.
# Both worlds retain u=1+z and exactly the same physical constraint.
reward=((3-4*p,3-5*p,1-p),(1-2*p,5-7*p,1-p))


def oracle(k,z):
    A,b=box_rows([(0,1)]*2)
    A+=[(1,1+z)]; b+=[1+z]
    r1,r20,r21=reward[k]; g=(r1,r20+r21*z)
    return g,max(dot(g,a) for a in vertices(A,b,2))


def separation(a,n):
    # Upper bound on max regret for all k,z. LP relaxes z*b2.
    ub=None
    for k,j in product(range(2),range(n)):
        l=L+(U-L)*F(j,n); h=L+(U-L)*F(j+1,n)
        r1,r20,r21=reward[k]
        A=[(-1,0,1,1,1),(0,0,0,l,-1),(0,1,0,h,-1),
           (0,0,0,-h,1),(0,-1,0,-l,1),(1,-1,0,0,0),(-1,1,0,0,0)]
        b=[0,0,h,0,-l,1,-1]
        c=(0,-r21*a[1],r1,r20,r21)
        val=safe_max(c,A,b,[(1+L,1+U),(l,h),(0,1),(0,1),(0,U)])-r1*a[0]-r20*a[1]
        ub=val if ub is None else max(ub,val)
    return ub


def master(witnesses):
    # Minimize t over the exact common feasible set, with witnessed regret rows.
    # 0<=t<=16 is valid: all rewards nonnegative, sum of max coefficients <16.
    A,b=box_rows([(0,1),(0,1),(0,16)])
    A+=[(1,1+L,0)]; b+=[1+L]
    for g,v in witnesses:
        A+=[(-g[0],-g[1],-1)]; b+=[-v]
    t,a=min((F(x[2]),(F(x[0]),F(x[1]))) for x in vertices(A,b,3))
    assert all(dot(row,(*a,t))<=rhs for row,rhs in zip(A,b))
    return t,a


def main():
    n=16
    samples=[(k,z,*oracle(k,z)) for k,z in product(range(2),[L+(U-L)*F(j,2*n) for j in range(2*n+1)])]
    witnesses=[]; best=None; lower=F(0)
    for iteration in range(1,9):
        lower,a=master(witnesses)
        upper=separation(a,n)
        assert lower<=upper
        if best is None or upper<best[0]: best=(upper,a)
        score,k,z,g,v=max((v-dot(g,a),k,z,g,v) for k,z,g,v in samples)
        assert score<=upper and lower<=best[0]
        print(f'iteration {iteration}, rows={len(witnesses)}, a={a}, LB={float(lower):.9f}, best UB={float(best[0]):.9f}, witness={float(score):.9f}')
        if best[0]-lower<=F(1,1000): break
        if score<=lower: raise RuntimeError('Unresolved: refine separation or witness search')
        witnesses.append((g,v))
    assert best[0]-lower<=F(1,1000)
    assert best[1]!=(F(1),F(1,9)) and best[1]!=(0,1)
    print('Verified final gap:',best[0]-lower,'; bracket:',lower,best[0],'; action:',best[1])
    # Different mechanism-informed common actions are optimal: no simultaneous
    # worldwise common reward maximizer exists, unlike the earlier example.
    g0,_=oracle(0,U); g1,_=oracle(1,U)
    assert g0[0]*(1+L)>g0[1] and g1[0]*(1+L)<g1[1]
    print('All witness-exchange assertions passed.')


if __name__=='__main__':
    main()
