"""Adversarial regression for certificate witness and query domains.
Two minimal counterexamples were accepted by blob c78c64cb... before repair.
Run with assertions enabled. No empirical or security completeness claim.
"""
from copy import deepcopy
from itertools import product
from pathlib import Path
from runpy import run_path

def checks(verify,value):
    W=list(product((0,1),repeat=2))
    S=((),(0,1)); cost=(1,2,4); bs=(0,)
    def make(L,B,c,selected,actions,floors,conflicts):
        U=[w for w in W if sum(w)==c]
        def target(w,k,q): return L[0][w[0]][0] if k=='probe' else value(L,w,B+1,q)-value(L,w,B,q)
        def sufficient(V):
            for q,t in enumerate(floors):
                if not any(all(sum(L[i][x][0]*a[i] for i,x in enumerate(w))<=B and
                    value(L,w,B,q)-sum((L[i][x][1]-q*L[i][x][0])*a[i] for i,x in enumerate(w))<=t for w in V) for a in W):
                    return False
            return all((min(target(w,k,q) for w in V),max(target(w,k,q) for w in V))==
                       (min(target(w,k,q) for w in U),max(target(w,k,q) for w in U)) for k,q in (('probe',0),('gain',0),('gain',1)))
        targets=[]
        for k,q in (('probe',0),('gain',0),('gain',1)):
            lo=min(U,key=lambda w:target(w,k,q)); hi=max(U,key=lambda w:target(w,k,q))
            targets.append([k,q,[target(lo,k,q),target(hi,k,q)],[lo,hi]])
        for q,t in enumerate(floors):
            exact=min(max(value(L,w,B,q)-sum((L[i][x][1]-q*L[i][x][0])*a[i] for i,x in enumerate(w)) for w in U)
                      for a in W if all(sum(L[i][x][0]*a[i] for i,x in enumerate(w))<=B for w in U))
            assert t==exact
        assert sufficient(U)
        # The only design cheaper than cost one is the empty selection.
        assert sufficient(W)==(not selected)
        return dict(floors=floors,lower=[U if t else [] for t in floors],targets=targets,
                    counts=[[[j,sum(sum(w)==j for w in U)] for j in range(3)],[[list(w),int(w in U)] for w in W]],
                    selected=selected,actions=actions,conflicts=conflicts)
    def rejected(L,B,Y,z):
        try: verify(L,B,Y,bs,S,cost,z)
        except AssertionError: return
        raise AssertionError('invalid certificate accepted')
    L=(((1,4),(2,4)),)*2; B=2; Y=(((0,1),(1,1),0,0,0),)
    base=make(L,B,0,[0],[[1,1],[1,1]],[0,0],[['target',0,[[0,0],[1,1]],[0,1,2]]])
    assert verify(L,B,Y,bs,S,cost,base)==1
    z=deepcopy(base); z['floors']=[4,0]; z['lower'][0]=[[0,0],[-1,1]]
    rejected(L,B,Y,z)
    L=(((2,0),(1,2)),((2,5),(2,2))); B=3; Y=(((0,1),(1,1),0,1,0),)
    base=make(L,B,1,[],[[0,1],[0,1]],[2,1],[])
    assert verify(L,B,Y,bs,S,cost,base)==0
    z=deepcopy(base); z['selected']=[0]; z['conflicts']=[['decision',-1,W,[0,1,2]]]
    rejected(L,B,Y,z)
    for bad in ([0,1,0],[True,0],[-1,0],[0]):
        z=deepcopy(base); z['lower'][0]=[bad]; rejected(L,B,Y,z)
    z=deepcopy(base); z['actions'][0]=[0.,1.]; rejected(L,B,Y,z)
    print('Two false-acceptance regressions and five malformed-vector tests rejected; valid certificates accepted.')

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions must remain enabled (no -O).')
    m=run_path(str(Path(__file__).with_name('verify-measurement-certificates.py')))
    checks(m['verify_certificate'],m['value'])
