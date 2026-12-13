from itertools import product, combinations
from fractions import Fraction as F
from functools import lru_cache
N=4; B=(6,7); TESTS=('C','R','K','L0','L1','L2','L3'); COST=(2,1,2,1,1,1,1)
A=list(product(range(3),repeat=N)); X=list(product(range(2),product(range(2),repeat=N)))
S={ (k,t): tuple((1+(i>=2 if k==0 else i<2)+t[i],2 if (i<2)==(k==0) else 1,(8 if (i<2)==(k==0) else 4)+3*t[i]) for i in range(N)) for k,t in X}
# Explicit raw mechanics, independent of prior factor compiler.
V={}; G={}; safe={}; reg={}; targets={}
for w,L in S.items():
    use=[tuple(sum(a[i]*L[i][j] for i in range(N)) for j in (0,1)) for a in A]
    rewards=[sum(a[i]*L[i][2] for i in range(N)) for a in A]
    good=[r[0]<=B[0] and r[1]<=B[1] for r in use]; safe[w]=good
    v=max(g for g,s in zip(rewards,good) if s); reg[w]=[v-g for g in rewards]
    gain=max(g for g,r in zip(rewards,use) if r[0]<=B[0]+1 and r[1]<=B[1])-v
    targets[w]=(L[0][0],L[0][2],gain)
@lru_cache(None)
def evaluate(U):
    val,i=min((max(reg[w][i] for w in U),i) for i in range(len(A)) if all(safe[w][i] for w in U))
    T=set(targets[w] for w in U); ranges=tuple((min(z),max(z)) for z in zip(*T)); mid=tuple(F(l+h,2) for l,h in ranges); widths=tuple(F(h-l,2) for l,h in ranges)
    d=(1,3,2); r=max(x/y for x,y in zip(widths,d)); s=min(max(F(max(x-l,h-x),y) for x,(l,h),y in zip(v,ranges,d)) for v in T)
    return (val,*widths),mid not in T,s-r,r,s,A[i],ranges

def obs(w,b,e):
    k,t=w
    return sum(t)+b if e=='C' else b if e=='R' else k if e=='K' else t[int(e[-1])]+k
W=list(product(X,(-1,0,1))); rows=[]; cells=absent=penalty=designpen=0; gap=F(0)
for n in range(8):
 for T in combinations(TESTS,n):
    C={}
    for w,b in W:C.setdefault(tuple(obs(w,b,e) for e in T),set()).add(w)
    vals=[evaluate(tuple(sorted(U))) for U in C.values()]
    cells+=len(vals); absent+=sum(v[1] for v in vals); penalty+=sum(v[2]>0 for v in vals); gap=max(gap,max(v[2] for v in vals)); designpen+=max(v[4] for v in vals)>max(v[3] for v in vals)
    rows.append((sum(COST[TESTS.index(e)] for e in T),T,tuple(max(v[0][j] for v in vals) for j in range(4))))
print('sensor cells',cells,'midpoint absent',absent,'coherence penalty',penalty,'design penalty',designpen,'max gap',gap,'physical posterior cache',evaluate.cache_info())
for T in ((),('C',),('R',),('K',),('C','R'),('C','K'),('C','R','K'),('L0','L1','L2','L3'),TESTS):print(T,next(v for c,t,v in rows if t==T))
for tol in ((30,1,4,4),(15,0,4,3),(10,0,0,2),(0,0,0,0)):print('contract',tol,min((c,t,v) for c,t,v in rows if all(x<=y for x,y in zip(v,tol))))
assert (cells,absent,penalty,designpen,gap)==(4786,1900,1900,113,F(7,6))
assert len(rows)==128 and evaluate.cache_info().currsize==504
assert [min(c for c,t,v in rows if all(x<=y for x,y in zip(v,tol))) for tol in ((30,1,4,4),(15,0,4,3),(10,0,0,2),(0,0,0,0))]==[0,3,3,6]
for T in (('C',),('C','K'),('C','R','K')):
 for bound in (0,1,2):
    issue=excluded=unsafe=invalid=0
    for w,b in product(X,range(-2,3)):
        y=tuple(obs(w,b,e) for e in T)
        U=tuple(sorted({v for v,bb in product(X,range(-bound,bound+1)) if tuple(obs(v,bb,e) for e in T)==y}))
        if not U:continue
        issue+=1; excluded+=w not in U
        v,_,_,_,_,a,ranges=evaluate(U); i=A.index(a); bad=not safe[w][i]; unsafe+=bad
        invalid+=bad or reg[w][i]>v[0] or any(not l<=z<=h for z,(l,h) in zip(targets[w],ranges))
    print('stress',T,bound,issue,excluded,unsafe,invalid)
    expected={('C',):[(136,104,22,59),(156,60,7,24),(160,0,0,0)],('C','K'):[(136,104,10,53),(156,60,2,21),(160,0,0,0)],('C','R','K'):[(32,0,0,0),(96,0,0,0),(160,0,0,0)]}
    assert (issue,excluded,unsafe,invalid)==expected[T][bound]
print('Independent exhaustive sensor/coherence/stress audit passed.')
