"""Recompute the q=41, d=8 rows of the note's screen table from Tables.lean counts (own code)."""
from fractions import Fraction as Q
import math
import lean_data as L
c0,c1,c2,c3 = L.counts
O = [0]+[4*a[0]+2*b[0] for a,b in zip(c0,c1)]
Z0 = [0]+[4*a[0]+2*b[0] for a,b in zip(c2,c3)]
PK = [0]+[4*a[1]+2*b[1] for a,b in zip(c2,c3)]
def Dr(V,r): return 6*5**r+16*sum((r-i)*5**(r-i-1)*V[i] for i in range(2,r))
rho, kappa = Q(154,225), Q(7153,2250)
for r in (8,9,10,11):
    best=None
    for j in range(1974,1991):
        x=Q(j,10000); w=25*x*x; T=(1+w+w*w)/(1-(1-3*(1-rho)/625)*w**3)
        u=2*(sum(O[i]*x**(2*i) for i in range(2,12))+Dr(O,12)*x**24*T)-48*x**6
        z=2*(sum(Z0[i]*x**(2*i) for i in range(2,r))+Dr(Z0,r)*x**(2*r)*T)
        h=4*(x**4+sum(PK[i]*x**(2*i) for i in range(4,r))+Dr(Z0,r)*x**(2*r)*T)
        if 2*u>=1: continue
        p=z+u*h/(1-2*u); c=Q(1+math.floor((p+x**14)*10**7),10**7); y=kappa*c
        m=x*(1-y+y*y/2-y**3/6)-Q(38,195)
        if best is None or m>best[0]: best=(m,x,c)
    print(r, math.floor(best[0]*10**9), best[1], best[2])
