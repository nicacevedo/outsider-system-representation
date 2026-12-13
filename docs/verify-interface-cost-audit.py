"""Compare exact pair factors with the count-only sufficient outer class.
Independent scalar regret DP for the symmetric scaling family.
Counts are peak retained DP entries, not total memory or lifecycle cost.
"""
def peak_states(n,q,mode):
    B=3*n//2
    D={(0,0,0):0}; peak=1
    for i in range(n):
        N={}
        for (c,f,z),v in D.items():
            for x in (0,1):
                if mode=='pairs' and i%2 and f+x!=1: continue
                c1=c+x if mode=='count' else 0
                if mode=='count' and (c1>n//2 or c1+n-i-1<n//2): continue
                f1=x if mode=='pairs' and i%2==0 else 0
                r=1+x; g=4-q*r
                for b in (0,1):
                    if z+r*b>B: continue
                    k=(c1,f1,z+r*b); val=v+g*(b-1)
                    if k not in N or val>N[k]: N[k]=val
        D=N; peak=max(peak,len(D))
    assert max(v for (c,f,z),v in D.items() if mode=='pairs' or c==n//2)==0
    return peak

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions must remain enabled (no -O).')
    for n,p,c in ((8,23,34),(16,47,116),(32,95,424)):
        for q in (0,1):
            a,b=peak_states(n,q,'pairs'),peak_states(n,q,'count')
            assert (a,b)==(p,c)
            print(n,q,'exact pair states',a,'count-only states',b)
    print('All interface-cost counterexample checks passed.')
