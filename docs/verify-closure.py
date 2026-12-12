"""Conservative set-valued compression for the sequential benchmark.
Run: python docs/verify-closure.py
"""
from pathlib import Path
from runpy import run_path
from functools import lru_cache
from fractions import Fraction as F

m=run_path(str(Path(__file__).with_name('verify-sequential.py')))
W,S,ROOT,COST,physical,branches,adequate,observe=(m[x] for x in
    ('W','S','ROOT','COST','physical','branches','adequate','observe'))


def close(V,mode):
    if mode=='exact': return V
    phys=set(physical(V))
    bs={W[i][2] for i in V} if mode=='rectangle' else {0,1}
    return tuple(i for i,(k,B,b) in enumerate(W) if (k,B) in phys and b in bs)


def solve(tol,mode):
    @lru_cache(None)
    def dp(V,R):
        if adequate(V,tol): return 0,'stop'
        options=[]
        for e in R:
            R1=tuple(x for x in R if x!=e)
            options.append((COST[e]+max(dp(close(V1,mode),R1)[0] for y,V1 in branches(V,e)),e))
        return min(options) if options else (float('inf'),'unresolved')
    val,first=dp(ROOT,S)
    if val==float('inf'): return val,first,()
    spent=[]
    for i in ROOT:
        exact=V=ROOT; R=S; total=0
        while True:
            assert i in exact and set(exact)<=set(V)
            _,e=dp(V,R)
            if e=='stop':
                assert adequate(V,tol) and adequate(exact,tol)
                spent.append(total); break
            assert e!='unresolved'
            y=observe(i,e); total+=COST[e]
            exact=dict(branches(exact,e))[y]
            V=close(dict(branches(V,e))[y],mode)
            R=tuple(x for x in R if x!=e)
    assert max(spent)<=val
    return val,first,tuple(sorted(set(spent)))


def main():
    # All 4095 nonempty subsets: extensive and idempotent, exact physical projection.
    for mask in range(1,1<<len(W)):
        V=tuple(i for i in ROOT if mask>>i&1)
        for mode in ('rectangle','forget'):
            Z=close(V,mode)
            assert set(V)<=set(Z) and close(Z,mode)==Z and physical(Z)==physical(V)
            # Test isotonicity on single-world additions, which generates inclusion.
            for i in ROOT:
                if i not in V: assert set(Z)<=set(close(tuple(sorted(V+(i,))),mode))
    for tol in [(0,0,0),(1,0,F(1,2)),(2,1,1),(F(1,2),0,0)]:
        rows=[solve(tol,mode) for mode in ('exact','rectangle','forget')]
        print('contract',tol,'exact, rectangle, forget:',rows)
        assert rows[0][0]<=rows[1][0]<=rows[2][0]
    assert solve((0,0,0),'exact')==(5,'K',(4,5))
    assert solve((0,0,0),'rectangle')==(5,'K',(5,))
    assert solve((0,0,0),'forget')[0]==float('inf')
    print('All conservative compression assertions passed.')


if __name__=='__main__': main()
