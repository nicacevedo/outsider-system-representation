"""Compare exact witness separation with a full-scenario SciPy/HiGHS MILP.
Solver output is a proposal; exact feasibility and regret are checked separately.
Synthetic workloads, median wall times are descriptive, not general speed claims.
"""
from pathlib import Path
from runpy import run_path
from functools import lru_cache
from statistics import median
from time import perf_counter
import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint

m=run_path(str(Path(__file__).with_name('verify-sweep.py')))
worlds,generated,structured,exchange,separate=(m[k] for k in ('worlds','generated','structured','exchange','separate'))


def scenario_milp(E,B):
    W=worlds(E); n=len(E[0][0])
    @lru_cache(None)
    def oracle(w):
        v=np.zeros((B[0]+1,B[1]+1),dtype=np.int64)
        for t,r,h,g in w:
            nxt=v.copy()
            for a in (1,2):
                x,y=r*a,h*a
                if x<=B[0] and y<=B[1]:
                    np.maximum(nxt[x:,y:],v[:B[0]+1-x,:B[1]+1-y]+a*g,out=nxt[x:,y:])
            v=nxt
        return int(v[-1,-1])
    R=np.array([[s[1] for s in w] for w in W],dtype=np.int64)
    H=np.array([[s[2] for s in w] for w in W],dtype=np.int64)
    G=np.array([[s[3] for s in w] for w in W],dtype=np.int64)
    V=np.array([oracle(tuple(sorted(w))) for w in W],dtype=np.int64)
    # Deduplicate all identical scenario constraints, including their RHS.
    z=np.zeros(len(W),dtype=np.int64)
    rows=np.concatenate((np.column_stack((R,z,np.full(len(W),B[0]))),
                         np.column_stack((H,z,np.full(len(W),B[1]))),
                         np.column_stack((-G,-np.ones(len(W),dtype=np.int64),-V))))
    rows=np.unique(rows,axis=0)
    r=milp(np.array([0.]*n+[1.]),integrality=np.ones(n+1),
           bounds=Bounds(np.zeros(n+1),np.array([2.]*n+[np.inf])),
           constraints=LinearConstraint(rows[:,:-1],-np.inf,rows[:,-1]),
           options={'mip_rel_gap':0.,'time_limit':30.})
    if r.x is None: raise RuntimeError(r.message)
    a=tuple(int(round(x)) for x in r.x[:n]); t=int(round(r.x[-1]))
    assert all(0<=x<=2 for x in a)
    assert all(separate(E,B,a,j)[0]<=B[j] for j in range(2))
    actual=separate(E,B,a,2)[0]
    assert actual<=t
    return actual,a,int(r.status),float(r.mip_gap),int(r.mip_node_count),len(W),len(rows),oracle.cache_info().currsize


def checks():
    for seed in range(12):
        n=3+seed%4
        for noise in (0,1,n):
            E,B=generated(1000+seed,n,noise); v,a,log=exchange(E,B); r=scenario_milp(E,B)
            assert r[0]==v and r[2]==0
    print('36 heterogeneous full-scenario MILP cross-checks passed')
    for n in (4,6,8,10,12,14):
        E,B=structured(n); tx=[]; tm=[]
        for _ in range(3):
            t=perf_counter(); v,a,log=exchange(E,B); tx.append(perf_counter()-t)
            t=perf_counter(); r=scenario_milp(E,B); tm.append(perf_counter()-t)
            assert r[0]==v and r[2]==0
        print('size',n,'worlds/rows/oracle profiles',r[5:],'opt',v,'exchange trials',log[0],
              'master nodes',log[2],'MILP nodes',r[4],'median seconds exchange/MILP',median(tx),median(tm),
              'ratio',median(tm)/median(tx))
    print('All MILP-sweep assertions passed.')


if __name__=='__main__': checks()
