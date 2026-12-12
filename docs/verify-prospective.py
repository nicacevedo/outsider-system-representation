"""Exact prospective sensor-selection reference (Python standard library).
Run: python docs/verify-prospective.py. No floating-point certification.
"""
from fractions import Fraction as F
from itertools import combinations, product

BETA, ETA = F(1,4), F(1,16)
WEIGHTS = (F(0), F(1,4), F(1,2))
SENSORS = ('capacity','reference','orientation')
COST = dict(zip(SENSORS,(2,1,2)))


def eval_form(f,y):
    return f[0]+f[1]*y[0]+f[2]*y[1]


def capacity_interval(T,y):
    if 'capacity' not in T:
        return F(1),F(2)
    m=y[0]
    blo,bhi=-BETA,BETA
    if 'reference' in T:
        r=y[1]
        blo,bhi=max(blo,r-ETA),min(bhi,r+ETA)
    if blo>bhi:
        return None
    L,U=max(F(1),m-bhi),min(F(2),m-blo)
    return (L,U) if L<=U else None


def observation_vertices(T):
    """Vertices of a refinement of the exact realizable observation domain.
    Extra arrangement vertices are harmless; every returned point is realizable.
    Orientation is handled separately (same capacity domain in both branches).
    """
    if 'capacity' not in T:
        # No capacity observation: interval is constant for all outcomes.
        return [(F(0),)]
    if 'reference' not in T:
        return [(x,) for x in (1-BETA,1+BETA,2-BETA,2+BETA)]
    low=[(1,0,0),(-BETA,1,0),(-ETA,1,-1)]
    high=[(2,0,0),(BETA,1,0),(ETA,1,-1)]
    lines=[(a-b,c-d,e-f) for (a,c,e),(b,d,f) in combinations(low+high,2)]
    lines += [(-(1-BETA),1,0),(-(2+BETA),1,0),
              (BETA+ETA,0,1),(-(BETA+ETA),0,1)]
    out=set()
    for (a,b,c),(d,e,f) in combinations(lines,2):
        det=b*f-c*e
        if not det: continue
        y=(F(c*d-a*f,det),F(a*e-b*d,det))
        if 1-BETA<=y[0]<=2+BETA and abs(y[1])<=BETA+ETA and capacity_interval(T,y):
            out.add(y)
    assert out
    return sorted(out)


def reward(k,p):
    h,l=3-4*p,1-2*p
    return (h,l) if k==0 else (l,h)


def dot(g,a):
    return sum(x*y for x,y in zip(g,a))


def oracle(k,p,B):
    g=reward(k,p)
    a=(F(1),B-1) if k==0 else (B-1,F(1))
    return dot(g,a)


def policy(T,y,p,k=None):
    L,U=capacity_interval(T,y)
    if 'orientation' in T:
        assert k in (0,1)
        return (F(1),L-1) if k==0 else (L-1,F(1))
    return (L/2,L/2)


def loss(T,y,p):
    L,U=capacity_interval(T,y)
    h,l=reward(0,p)
    known='orientation' in T
    # All coefficients nonnegative. Endpoint U supplies the oracle witness.
    regrets=[]
    for k in (0,1):
        a=policy(T,y,p,k if known else None)
        assert all(0<=x<=1 for x in a) and sum(a)<=L
        regrets.append(oracle(k,p,U)-dot(reward(k,p),a))
    r=max(regrets)
    target=l*(U-L)/2
    formula=l*(U-L)+(0 if known else (h-l)*(1-L/2))
    assert r==formula
    return r,F(0 if known else 1),target


def assess(T):
    V=observation_vertices(T)
    vals=[loss(T,y,p) for y,p in product(V,WEIGHTS)]
    return tuple(max(row[j] for row in vals) for j in range(3)),len(V)


def main():
    expected={(): (2,1,F(1,2)), ('capacity',):(F(3,2),1,F(1,4)),
              ('reference',):(2,1,F(1,2)), ('orientation',):(1,0,F(1,2)),
              ('capacity','reference'):(F(9,8),1,F(1,16)),
              ('capacity','orientation'):(F(1,2),0,F(1,4)),
              ('reference','orientation'):(1,0,F(1,2)),
              SENSORS:(F(1,8),0,F(1,16))}
    designs=[]
    for n in range(4):
        for T in combinations(SENSORS,n):
            result,count=assess(T)
            assert result==expected[T],(T,result,expected[T])
            cost=sum(COST[t] for t in T)
            designs.append((cost,T,result))
            print(T or ('none',),'cost',cost,'vertices',count,'loss',result)
    # A true interior observation, not a vertex of the whole observation interval.
    T=('capacity',)
    assert max(loss(T,(y,),F(0))[0] for y in (F(3,4),F(9,4)))==1
    assert loss(T,(F(5,4),),F(0))[0]==F(3,2)
    assert capacity_interval(('capacity','reference'),(F(17,16),F(0)))==(1,F(9,8))
    assert capacity_interval(('capacity','reference'),(F(3,4),F(-5,16)))==(1,1)
    assert capacity_interval(('capacity','reference'),(F(9,4),F(-5,16))) is None
    # Check a small independent rational grid: diagnostics, NOT the certificate.
    T=('capacity','reference')
    for m,r in product((F(i,32) for i in range(24,73)),(F(j,32) for j in range(-10,11))):
        if capacity_interval(T,(m,r)):
            assert all(x<=z for x,z in zip(loss(T,(m,r),F(0)),expected[T]))
    contracts=[('decision only',(1,1,F(1,2)),2,('orientation',)),
               ('decision + gain',(F(9,8),1,F(1,16)),3,('capacity','reference')),
               ('moderate joint',(F(1,2),0,F(1,4)),4,('capacity','orientation')),
               ('tight joint',(F(1,8),0,F(1,16)),5,SENSORS)]
    for name,tol,cost,T in contracts:
        got=min((c,s) for c,s,v in designs if all(x<=y for x,y in zip(v,tol)))
        assert got==(cost,T),(name,got)
        print(name,got)
    # Equal current summaries need not support future evidence updates.
    T=('capacity','reference')
    y0=(F(3,2),F(0)); y1=(F(49,32),F(1,32))
    assert capacity_interval(T,y0)==capacity_interval(T,y1)==(F(23,16),F(25,16))
    # A later exact bias observation b=0 is compatible with both histories,
    # but identifies different B=m. Keeping only (L,U) cannot update correctly.
    assert all(abs(y[1])<=ETA for y in (y0,y1)) and y0[0]!=y1[0]
    print('Equal current intervals, different B after exact bias=0:',y0[0],y1[0])
    print('All prospective design assertions passed.')


if __name__=='__main__':
    main()
