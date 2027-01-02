import math,itertools
from collections import defaultdict
from functools import lru_cache
from itertools import product
q=3
def phi(x,n=0):return sum((x/2)**(2*i+n)/math.factorial(i)/math.factorial(i+n+1) for i in range(22))
def r(x,n):return phi(x,n)/phi(x)
w=[1]+[sum((j+1)*r(1.7,j)**2*((j+1)/(i+1))**.25 for j in range(i,15,2)) for i in [1,2]]
print(w)
edges=[(i,j) for i in range(9) for j in range(i+1,9) if i//3==j//3 or i%3==j%3]
@lru_cache(None)
def price(earlier,later):
    a=tuple(filter(None,earlier)); b=tuple(filter(None,later)); t=a+b
    if not t:return 1.
    if len(t)==1 or (sum(t)%2):return 0.
    d=len(t)
    if len(a)==0:return 1 if d<4 else min(t)+1
    if len(a)==1:return (1 if d<4 else min(t)+1)/(1+a[0])
    if len(b)==1:return 1/(1+b[0])
    return 1
def go(order,w,maxk,haar=False):
    states={():{(0,0,0):1.}}
    for p,v in enumerate(order):
        es=[e for e in edges if (e[0] in order[:p])!=(e[1] in order[:p])]
        en=[e for e in edges if (e[0] in order[:p+1])!=(e[1] in order[:p+1])]
        new=[e for e in en if v in e]
        older=[i for i,e in enumerate(es) if v in e]
        dp=defaultdict(lambda:defaultdict(float))
        for bits,xs in states.items():
            before=tuple(bits[i] for i in older)
            for lab in product(range(q),repeat=len(new)):
                p1=price(before,lab)
                if not p1:continue
                d=tuple(bits[es.index(e)] if e in es else lab[new.index(e)] for e in en)
                if haar:
                    p1=min(i for i in before+lab if i)+1 if len(list(filter(None,before+lab)))==4 else 1
                weight=p1*math.prod(w[t]/((1+t) if haar else 1) for t in lab)
                for (a,b,k),x in xs.items():
                    if k+sum(lab)>maxk:continue
                    dp[d][a+lab.count(1),b+lab.count(2),k+sum(lab)]+=x*weight
        states=dp
    return states[()]
for h in [False,True]:
    R=go(list(range(9)),w,36,h)
    for k in range(3,17):
        print(k,[(a,b,round(r,7)) for (a,b,c),r in R.items() if c==k and r>1e-9],round(sum(r for (a,b,c),r in R.items() if c>=k),9))
