"""Joint evidence, exact behavioral rank and rational LP bounds.
Run: python docs/verify-joint.py (SciPy and SymPy required).
All mathematical input coefficients are rational; HiGHS only proposes dual multipliers.
"""
from fractions import Fraction as F
from itertools import combinations, product
from scipy.optimize import linprog
from sympy import Matrix, Rational


def dot(a,b):
    return sum((x*y for x,y in zip(a,b)),F(0))


def safe_max(c,A,b,box):
    """Upper bound for max c*x, A*x<=b, x in finite box, exact arithmetic."""
    r=linprog([-float(x) for x in c],A_ub=[[float(x) for x in row] for row in A],
              b_ub=[float(x) for x in b],bounds=[tuple(map(float,z)) for z in box],method='highs')
    if not r.success:
        raise RuntimeError('No numerical dual proposal: '+r.message)
    lam=[max(F(0),F(float(-x)).limit_denominator(10**9)) for x in r.ineqlin.marginals]
    residual=[c[j]-sum((l*row[j] for l,row in zip(lam,A)),F(0)) for j in range(len(c))]
    upper=dot(lam,b)+sum((max(t*lo,t*hi) for t,(lo,hi) in zip(residual,box)),F(0))
    return upper


def vertices(A,b,n):
    """Exact enumeration for bounded rational polyhedra, including lower dimension."""
    out=set()
    for ix in combinations(range(len(A)),n):
        M=Matrix([A[i] for i in ix])
        if M.rank()!=n: continue
        x=tuple(M.inv()*Matrix([b[i] for i in ix]))
        if all(dot(row,x)<=rhs for row,rhs in zip(A,b)): out.add(x)
    return sorted(out)


def box_rows(box):
    n=len(box); A=[]; b=[]
    for j,(lo,hi) in enumerate(box):
        for sign,rhs in [(1,hi),(-1,-lo)]:
            A.append(tuple(sign if i==j else 0 for i in range(n))); b.append(rhs)
    return A,b


def active_gradients(A,h,B,prior):
    """All full-dimensional active affine support gradients; tiny exact reference.
    A fixed normals; RHS h+B theta; prior is a full-dimensional box.
    Assumes all primal feasible sets are nonempty and bounded.
    """
    n=len(A[0]); p=len(B[0]); P,q=box_rows(prior); grads=set()
    for direction in A:
        forms=set()
        for k in range(1,n+1):
            for ix in combinations(range(len(A)),k):
                M=Matrix([A[i] for i in ix]).T
                if M.rank()!=k: continue
                try: lam=M.gauss_jordan_solve(Matrix(direction))[0]
                except ValueError: continue
                if any(x<0 for x in lam): continue
                forms.add((dot(lam,[h[i] for i in ix]),tuple(dot(lam,[B[i][j] for i in ix]) for j in range(p))))
        if not forms: raise ValueError('No dual vertices for support direction')
        for a,g in forms:
            C=P+[tuple(x-y for x,y in zip(g,gg)) for aa,gg in forms if (aa,gg)!=(a,g)]
            d=q+[aa-a for aa,gg in forms if (aa,gg)!=(a,g)]
            v=vertices(C,d,p)
            if v and Matrix([tuple(x-y for x,y in zip(z,v[0])) for z in v]).rank()==p:
                grads.add(g)
    return sorted(grads)


def evidence():
    # theta=(u,z,v,bias), u+bias=5/4 and z+bias=1/4.
    P,q=box_rows([(F(1),F(3,2)),(F(0),F(1,2)),(F(7,4),F(2)),(-F(1,8),F(1,8))])
    for row,val in [((1,0,0,1),F(5,4)),((0,1,0,1),F(1,4))]:
        P += [row,tuple(-x for x in row)]; q += [val,-val]
    V=vertices(P,q,4)
    assert len(V)==4 and all(x[0]-x[1]==1 for x in V)
    assert min(x[1] for x in V)==F(1,8) and max(x[1] for x in V)==F(3,8)
    # Reference instrument bounds the same shared bias by 1/32.
    C=P+[(0,0,0,1),(0,0,0,-1)]; d=q+[F(1,32)]*2
    W=vertices(C,d,4)
    assert min(x[1] for x in W)==F(7,32) and max(x[1] for x in W)==F(9,32)
    # With y_z=1/4 but y_u=7/4, u-z=3/2 is impossible: u<=3/2,
    # z>=1/8 follows from y_z and bias bound. Exact vertex enumeration.
    bad=list(q); bad[-4: -2]=[F(7,4),-F(7,4)]
    assert not vertices(P,bad,4)
    print('Evidence: shared bias identifies u-z=1; z radii 1/8 and 1/32; inconsistent pair rejected.')


def behavior():
    # theta=(u,z,v), 0<=a1,a2<=1, total<=u and total<=v.
    prior=[(F(1),F(3,2)),(F(0),F(1,2)),(F(7,4),F(2))]
    A=[(-1,0),(0,-1),(1,0),(0,1),(1,1),(1,1)]
    h=[0,0,1,1,0,0]; B=[(0,0,0)]*4+[(1,0,0),(0,0,1)]
    G=active_gradients(A,h,B,prior)
    assert Matrix(G).rank()==1 and all(g[1:]==(0,0) for g in G)
    H=active_gradients(A[:4]+[A[-1]],h[:4]+[0],B[:4]+[B[-1]],prior)
    assert Matrix(G+H).rank()==2
    # Competing upper limits on [1,2]^2 switch in the interior.
    S=active_gradients([(-1,),(1,),(1,)], [0,0,0],[(0,0),(1,0),(0,1)],[(1,2),(1,2)])
    assert Matrix(S).rank()==2
    assert Matrix(G+[(0,1,0)]).rank()==2
    assert Matrix(G+H+[(0,1,0)]).rank()==3
    print('Behavior: baseline feasible rank 1; with removal intervention rank 2; switching rank 2; with outcomes ranks 2 and 3.')


def cert(p,lo,hi,correlated,n):
    # u in [1+lo,1+hi], z in [lo,hi], shared relation u=1+z if correlated.
    # K=[0,1]^2; a1+(1+z)a2<=u; objective slope (-r1,-r20-r21*z).
    r1=3-4*p; r20=3-5*p; r21=1-p
    a=(F(1),lo/(1+(lo if correlated else hi)))
    # This action maximizes reward for every world on the common feasible set.
    assert r1>0 and r20+r21*lo>=0 and r1*(1+(lo if correlated else hi))>=r20+r21*hi
    assert a[0]+(1+(lo if correlated else hi))*a[1]<=1+lo
    # Lower bound: each feasible comparator is a witness; the candidate also
    # maximizes the corresponding reward over the common feasible action set.
    witness=[]
    for z in (lo,hi):
        for u in ([1+z] if correlated else [1+lo,1+hi]):
            b=(F(1),(u-1)/(1+z))
            assert 0<=b[1]<=1 and b[0]+(1+z)*b[1]<=u
            witness.append((r20+r21*z)*(b[1]-a[1]))
    lower=max(witness)
    upper=None
    for j in range(n):
        l=lo+(hi-lo)*F(j,n); h=lo+(hi-lo)*F(j+1,n)
        # x=(u,z,b1,b2,t=z*b2); exact original linear terms retained.
        A=[(-1,0,1,1,1),(0,0,0,l,-1),(0,1,0,h,-1),
           (0,0,0,-h,1),(0,-1,0,-l,1)]
        b=[0,0,h,0,-l]
        if correlated: A += [(1,-1,0,0,0),(-1,1,0,0,0)]; b += [1,-1]
        c=(0,-r21*a[1],r1,r20,r21)
        bound=safe_max(c,A,b,[(1+lo,1+hi),(l,h),(0,1),(0,1),(0,hi)])-r1*a[0]-r20*a[1]
        upper=bound if upper is None else max(upper,bound)
    assert lower<=upper
    return a,lower,upper


def decisions():
    for name,lo,hi,corr in [('joint',F(1,8),F(3,8),True),('box',F(1,8),F(3,8),False),('calibrated',F(7,32),F(9,32),True)]:
        for p in (F(1,5),F(2,5),F(3,5)):
            a,lower,upper=cert(p,lo,hi,corr,16)
            assert upper-lower < F(1,50)
            print(f'{name:10s} p={p} action={a} regret=[{float(lower):.9f},{float(upper):.9f}] gap={float(upper-lower):.3g}')
    # A box-safe action evaluated on the actual joint set (not box regret).
    # Since a1=1, oracle a2=z/(1+z) under the joint class; largest regret at hi.
    p=F(1,5); lo,hi=F(1,8),F(3,8); r20=3-5*p; r21=1-p
    extra=(r20+r21*hi)*(lo/(1+lo)-lo/(1+hi))
    assert extra==F(23,495)
    print('Rectangularization excess on joint family at p=1/5:',extra)


def capacity_gains(p,lo,hi):
    # Baseline total<=u=1+z; intervention removes u, leaving total<=v.
    # Both local bounds are 1. Both rewards are positive on this posterior.
    r1,r20,r21=3-4*p,3-5*p,1-p
    cuts=sorted({lo,hi} | {z for z in [(r1-r20)/r21] if lo<z<hi})
    vals=[]
    for v in (F(7,4),F(2)):
        for l,h in zip(cuts,cuts[1:]):
            candidates=[l,h]
            if r20+r21*(l+h)/2 < r1:
                stationary=(v-1-r20/r21)/2
                if l<=stationary<=h: candidates.append(stationary)
            vals += [(v-1-z)*min(r1,r20+r21*z) for z in candidates]
    return min(vals),max(vals)


def responses():
    for p in (F(1,5),F(2,5),F(3,5)):
        lo,hi=capacity_gains(p,F(1,8),F(3,8))
        l2,h2=capacity_gains(p,F(7,32),F(9,32))
        assert lo<=l2<=h2<=hi
        print(f'Capacity removal p={p}: joint=[{lo},{hi}], calibrated=[{l2},{h2}]')


if __name__=='__main__':
    evidence(); behavior(); decisions(); responses()
    print('All joint-evidence/behavior/certificate checks passed.')
