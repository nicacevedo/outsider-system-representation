"""Audit structural complexity against variable ordering, not world count.
Same exact complementary-pair relation, same candidate and comparator problem.
Standard library. Peak entries are not a measured memory or lifecycle cost.
"""


def peak(n,q,layout):
    # Each pair contains one high-resource type. The all-operating candidate
    # is common feasible at B=3N/2 and optimal in every admissible world.
    B=3*n//2
    pairs=tuple((2*i,2*i+1) if layout=='adjacent' else (i,i+n//2) for i in range(n//2))
    partner={a:b for a,b in pairs}|{b:a for a,b in pairs}
    F=[tuple(j for j in range(i) if partner[j]>=i) for i in range(n+1)]
    D={((),0,0):0}; largest=1; width=0
    for i in range(n):
        N={}; width=max(width,0 if layout=='count' else len(F[i+1]))
        for (f,c,z),v in D.items():
            d=dict(zip(F[i],f)) if layout!='count' else {}
            for x in (0,1):
                if layout!='count' and partner[i]<i and d[partner[i]]==x: continue
                d[i]=x; c1=c+x if layout=='count' else 0
                if layout=='count' and (c1>n//2 or c1+n-i-1<n//2): continue
                f1=() if layout=='count' else tuple(d[j] for j in F[i+1]); r=1+x; g=4-q*r
                for b in (0,1):
                    if z+r*b>B: continue
                    k=f1,c1,z+r*b; y=v+g*(b-1)
                    if k not in N or y>N[k]: N[k]=y
        D=N; largest=max(largest,len(D))
    assert max(D.values())==0
    return width,largest


if __name__=='__main__':
    if not __debug__: raise RuntimeError('Run with assertions enabled.')
    for n in (4,8,12,16,20):
        a=tuple(peak(n,0,s) for s in ('adjacent','crossing','count'))
        assert a==tuple(peak(n,1,s) for s in ('adjacent','crossing','count'))
        assert a[0][0]==1 and a[1][0]==n//2 and a[2][0]==0
        assert a[0][1]==3*n-1 and a[1][1]>=2**(n//2)
        if n>=8: assert a[0][1]<a[2][1]<a[1][1]
        print('N',n,'width and peak entries: adjacent, crossing, count',a)
    print('Exact ordering audit passed.')
