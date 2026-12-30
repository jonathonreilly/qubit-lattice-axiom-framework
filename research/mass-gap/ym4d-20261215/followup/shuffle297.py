"""PS297. Small exact controls. No four-dimensional integration."""
from fractions import Fraction as F
from itertools import product, permutations
from math import comb
for k in range(10):
    for p in (F(1,29),F(2,5),F(1)):
        a=sum(comb(k,t)*p**t*(1-p)**(k-t)/(1+t) for t in range(k+1))
        assert a==(1-(1-p)**(k+1))/((k+1)*p)
        assert a>=1/(1+k*p)
        if k and p<1:
            assert a>1/(1+k*p)
for u in (F(0),F(1,2),F(999,1000)):
    records={}
    for a,b,c,d in product((-1,1),repeat=4):
        w=(1+u*a*c)*(1+u*b*d)/16
        z=records.setdefault((a,b,c+d),[0,0])
        z[0]+=w
        z[1]+=w*c
    loss=1-sum(v*v/w for w,v in records.values())
    assert loss==(1-u*u)/(2*(1+u*u))
for r in range(2,7):
    ps=list(permutations(range(r)))
    for i in range(r):
        assert sum(all(a==j for j,a in enumerate(p) if i!=j) for p in ps)==1
# In a rectangle every column must have a mixed face when the final bit flips.
for w,m in ((2,2),(3,2),(1,4)):
    for bits in product(range(2),repeat=w*(m-1)+(w+1)*m):
        h=(0,)*w+bits[:w*(m-1)]+(1,)*w
        v=bits[w*(m-1):]
        bad={(t,i) for t in range(m) for i in range(w)
             if len({h[t*w+i],h[(t+1)*w+i],v[t*(w+1)+i],v[t*(w+1)+i+1]})>1}
        seen={a for a in bad if a[1]==0}
        for _ in range(len(bad)):
            seen.update({(t,i) for t,i in bad if any(abs(t-s)<=1 and abs(i-j)<=1
                                                      for s,j in seen)})
        assert any(i==w-1 for t,i in seen)
print("PS297 binomial, fair-sign, elimination and rectangle checks passed")
