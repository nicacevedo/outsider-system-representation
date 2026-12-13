"""Independent exhaustive audit of the actual profile-envelope functions.
Isolate the two functions by AST so this check needs no prior solver imports.
Test theorem domain, not empirical physical correctness. Standard library only.
"""
import ast
from itertools import product
from pathlib import Path
from random import Random
from subprocess import run
import sys


def load_envelopes():
    p=Path(__file__).with_name('verify-profile-envelopes.py')
    tree=ast.parse(p.read_text(encoding='utf-8'))
    tree.body=[x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name in ('update','envelopes')]
    ns={}; exec(compile(tree,str(p),'exec'),ns)
    return ns['envelopes']


def truth(L,P,B,q):
    n=len(L); vals=[]
    for w in product((0,1),repeat=n):
        if not all((tuple(w[i] for i in s) if s else sum(w)) in T for s,T in P): continue
        old=[]; new=[]
        for a in product((0,1),repeat=n):
            r=sum(L[i][x][0]*a[i] for i,x in enumerate(w))
            g=sum((L[i][x][1]-q*L[i][x][0])*a[i] for i,x in enumerate(w))
            if r<=B: old.append(g)
            if r<=B+1: new.append(g)
        vals.append(max(new)-max(old))
    return min(vals),max(vals)


def checks():
    if not __debug__: raise RuntimeError('Run with assertions enabled.')
    env=load_envelopes(); rng=Random(132026); checks=0
    for trial in range(256):
        n=1+trial%5; B=trial%(2*n+1)
        L=tuple(tuple((rng.randrange(1,5),rng.randrange(-12,20)) for _ in range(2)) for _ in range(n))
        w0=tuple(rng.randrange(2) for _ in range(n)); P=()
        if trial%2: P=(((),frozenset(c for c in range(n+1) if c==sum(w0) or rng.randrange(2))),)
        if n>=3 and trial%3:
            P+=(((0,n-1),frozenset(v for v in product((0,1),repeat=2) if v==(w0[0],w0[-1]) or rng.randrange(2))),)
        for q in (0,1):
            lo,hi=truth(L,P,B,q)
            for h in (1,2,3,7,32):
                l,u,_=env(L,P,B,q,h)
                assert l[0]<=lo<=l[1]<=u[0]<=hi<=u[1]
                assert l[1]-l[0]<=(min(n,B)+min(n,B+1))*(h-1)
                assert u[1]-u[0]<=(min(n,B)+min(n,B+1))*(h-1)
                if h==1: assert l==(lo,lo) and u==(hi,hi)
                checks+=1
    assert checks==2560
    print('Independent exhaustive valid-domain profile brackets:',checks)
    A=(((1,0),(1,1)),); Z=(((2,7),(1,4)),((1,1),(0,2)))
    # Previous implementation accepted both and excluded actual extrema.
    assert truth(A,(),0,0)==(0,1)
    assert truth(Z,(),0,0)==(0,4)
    cases=[(A,(),0,0,1.5),(Z,(),0,0,3),
           (A,(),-1,0,1),(A,(),0,0.5,1),(A,(),0,0,True),
           (A,(((),frozenset()),),0,0,1),
           (A,(((0,),frozenset()),),0,0,1),
           (A,(((1,),frozenset(((0,),))),),0,0,1),
           (A,(((0,),frozenset(((2,),))),),0,0,1)]
    for args in cases:
        try: env(*args)
        except ValueError: pass
        else: raise AssertionError('Invalid or inconsistent input accepted')
    print('Two false-bracket counterexamples and seven additional invalid/inconsistent inputs rejected')
    # Assertions disabled must not turn this certificate entry point into a pass.
    p=Path(__file__).resolve()
    r=run([sys.executable,'-O',str(p),'--optimized-check'],capture_output=True,text=True)
    assert r.returncode==0 and 'rejected' in r.stdout
    print('Optimized-Python envelope guard passed')


if __name__=='__main__':
    if '--optimized-check' in sys.argv:
        try: load_envelopes()((((1,0),(1,1)),),(),0,0,1)
        except RuntimeError: print('rejected')
        else: raise SystemExit(1)
    else: checks()
