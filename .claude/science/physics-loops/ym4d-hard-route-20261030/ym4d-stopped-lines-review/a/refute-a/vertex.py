# brute-force test of the vertex tables: true norm of sum T*T = max_l m_out(l)/d_l  vs  price * multipliers
from itertools import product
from collections import Counter
def prod(labels):
    c=Counter({0:1})
    for n in labels:
        d=Counter()
        for k,m in c.items():
            for j in range(abs(k-n),k+n+1,2): d[j]+=m
        c=d
    return c
def true(inn,out):
    a=prod(inn); b=prod(out)
    best=0
    for l,m in a.items():
        if m and b.get(l,0): best=max(best,b[l]/(l+1))
    return best
MAX=7
worst1=0; worst2=0; bad=0; n=0
for deg in range(1,5):
    for i in range(0,deg+1):
        o=deg-i
        for lab in product(range(1,MAX+1),repeat=deg):
            inn,out=lab[:i],lab[i:]
            t=true(inn,out)
            n+=1
            # table 1 (even labels)
            if all(x%2==0 for x in lab):
                if deg==1: w=0
                elif (i,o)==(0,4):
                    w=3.0
                    for x in out: w*=((x+1)/3)**0.25
                elif (i,o) in((1,1),(1,2),(2,1),(3,1)): w=1/3
                else: w=1
                if t>w+1e-12: bad+=1; print("table1 fails",inn,out,t,w)
                if w>0: worst1=max(worst1,t/w)
            # table 2
            io=sum(x%2 for x in inn); ie=i-io; oo=sum(x%2 for x in out); oe=o-oo
            if deg==1 or (io+oo)%2: w=0
            elif i==0 and deg==4: w=2.0 if oo>0 else 3.0
            elif i==1 and deg==4: w=2/3 if (ie==1 and oo>0) else 1.0
            elif i==1: w=0.5 if io==1 else 1/3
            elif o==1: w=0.5 if oo==1 else 1/3
            else: w=1.0
            for x in out:
                w*= ((x+1)/2)**0.5 if x%2 else ((x+1)/3)**0.25
            if t>w+1e-12: bad+=1; print("table2 fails",inn,out,t,w)
            if w>0: worst2=max(worst2,t/w)
print("configurations",n,"violations",bad,"worst ratio",worst1,worst2)
# one-face bound sinh^2/cosh <= 17/4000+.95 t^2 on |t|<=.85
import math
m=min(17/4000+.95*t*t-math.sinh(t)**2/math.cosh(t) for t in [i*.85/20000 for i in range(20001)])
print("one-face bound min slack",m)
m=min(t*t*math.cosh(t)-math.sinh(t)**2 for t in [i/20000 for i in range(20001)]); print("t^2 cosh t - sinh^2 t min",m)
