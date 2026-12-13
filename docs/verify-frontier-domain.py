"""Adversarial domain and independent brute-force tests for the frontier oracle."""
from itertools import product
from pathlib import Path
from random import Random
from runpy import run_path
from subprocess import run
import sys

m=run_path(str(Path(__file__).with_name('verify-factored-refinement.py')))
scan=m['scan']


def main():
    L=(((1,3),(2,4)),)
    bad=[
        (L,(((1,),frozenset()),),1,None,0,'count',()),
        (L,(),1,None,0,'count',((1,0),)),
        (L,(),1,None,0,'regrett',()),
        (L,(),1,None,0,'count',((0,0),(0,1))),
        (L,(((0,0),frozenset(((0,0),))),),1,None,0,'count',()),
        (L,(((0,),frozenset(((2,),))),),1,None,0,'count',()),
        (L,(((),frozenset((2,))),),1,None,0,'count',()),
        (L,(),1,(2,),0,'resource',()),
        (L,(),1,(),0,'regret',()),
        (L,(),1.5,None,0,'count',()),
        ((((0,3),(2,4)),),(),1,None,0,'count',()),
    ]
    for args in bad:
        try: scan(*args)
        except ValueError: pass
        else: raise AssertionError(('invalid input accepted',args))
    assert scan(L,iter((((0,),frozenset(((0,),))),)),1)==1
    assert scan(L,(((0,),frozenset()),),1)==0
    assert scan(L,(((0,),frozenset()),),1,(0,),0,'resource') is None
    probe="from runpy import run_path; scan=run_path("+repr(str(Path(__file__).with_name('verify-factored-refinement.py')))+")['scan']; scan((((1,3),(2,4)),),(),1)"
    disabled=run([sys.executable,'-O','-c',probe],capture_output=True,text=True)
    assert disabled.returncode!=0 and 'Separation verification requires enabled assertions' in disabled.stderr
    rng=Random(12132026); comparisons=0
    for case in range(256):
        n=1+case%5; B=rng.randrange(9)
        L=tuple(tuple((rng.randint(1,4),rng.randint(-5,12)) for _ in range(2)) for _ in range(n))
        A=tuple(product((0,1),repeat=n)); a=rng.choice(A); P=[]
        for j in range(rng.randrange(5)):
            S=tuple(sorted(rng.sample(range(n),rng.randint(1,n))))
            T=frozenset(x for x in product((0,1),repeat=len(S)) if rng.randrange(3))
            P.append((S,T))
        if case%3==0: P.append(((),frozenset(c for c in range(n+1) if rng.randrange(2))))
        pin=tuple((i,rng.randrange(2)) for i in range(n) if rng.randrange(5)==0)
        W=tuple(w for w in A if all(w[i]==x for i,x in pin) and all((tuple(w[i] for i in s) if s else sum(w)) in T for s,T in P))
        assert scan(L,P,B,pin=pin)==len(W); comparisons+=1
        for q in (0,1):
            if not W:
                for kind in ('resource','regret','probe-min','probe-max','gain-min','gain-max'):
                    assert scan(L,P,B,a,q,kind,pin) is None; comparisons+=1
                continue
            def use(w,b): return sum(L[i][x][0]*b[i] for i,x in enumerate(w))
            def reward(w,b): return sum((L[i][x][1]-q*L[i][x][0])*b[i] for i,x in enumerate(w))
            def value(w,cap): return max(reward(w,b) for b in A if use(w,b)<=cap)
            gain={w:value(w,B+1)-value(w,B) for w in W}
            regret={w:value(w,B)-reward(w,a) for w in W}
            probe={w:L[0][w[0]][0] for w in W}
            for kind,target,sign in [('resource',{w:use(w,a) for w in W},1),('regret',regret,1),('probe-min',probe,-1),('probe-max',probe,1),('gain-min',gain,-1),('gain-max',gain,1)]:
                v,w,b,peak=scan(L,P,B,a,q,kind,pin)
                assert w in W and v==sign*target[w]==max(sign*z for z in target.values())
                if kind=='regret': assert use(w,b)<=B and v==reward(w,b)-reward(w,a)
                comparisons+=1
    print('256 independent finite cases;',comparisons,'count/separation comparisons;',len(bad),'invalid inputs rejected; iterator and empty-relation checks passed.')

if __name__=='__main__': main()
