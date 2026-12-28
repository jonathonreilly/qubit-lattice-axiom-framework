"""PC244 finite diagnostics, Python 3. No inference from floating point."""
from math import tanh, atanh, exp, cosh, isclose

for m,g in [(6,1.),(50,.5),(50,1/50)]:
    beta=atanh(exp(-g/m))
    r=tanh(beta)
    n=20000
    num=sum(1/cosh(beta*(-1+(2*i+1)/n))**2 for i in range(n))/n
    opposite=(1-r*r)/2
    Y=2*beta*num/(1-r*r)
    assert isclose(opposite*Y,r,rel_tol=1e-8)
    U=opposite*Y**2
    assert isclose(U,2/(exp(2*g/m)-1),rel_tol=1e-8)
    assert abs(opposite*2*beta*num-r)>.01  # lost pin normalizer
    print(m,g,round(U/m,6))
# A three-state reversible pair law. Subtract the full conditional variance.
from fractions import Fraction as F
P=[[F(6,10),F(3,10),F(1,10)],
   [F(3,10),F(5,10),F(2,10)],
   [F(1,10),F(2,10),F(7,10)]]
states=range(3)
b=[F(2),F(1),F(-1)]
mean=lambda x:sum(P[x][y]*y for y in states)
raw=proj=loss=F(0)
for l in states:
    for r in states:
        p=[P[x][l]*P[x][r]/3 for x in states]
        d=[(l-r)*b[x] for x in states]
        Y=sum(a*c for a,c in zip(p,d))/sum(p)
        raw+=sum(a*c*c for a,c in zip(p,d))
        proj+=sum(p)*Y*Y
        loss+=sum(a*(c-Y)**2 for a,c in zip(p,d))
fisher=sum(b[x]**2*P[x][y]*(y-mean(x))**2/3
           for x in states for y in states)
assert raw==proj+loss==2*fisher and 0<proj<raw
# Independent middle draws measure proj; a repeated draw measures raw.
print("raw, projected and removed",raw,proj,loss)
