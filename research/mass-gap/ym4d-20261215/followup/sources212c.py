"""Source transfer checks. No empirical or number-theoretic inference."""
from math import pi,sqrt,sinh,sin,exp,log1p
from itertools import product
from fractions import Fraction as F
assert sum(c*F(1,2*i+1) for i,c in enumerate((1,-3,3,-1)))==F(16,35)
for b,m,A,h in product((1,6,21,200),(4,20),(1.,4.),(.0001,.5,3.)):
    a=sinh(h/(2*m))**2
    mesh=m/(b+1)
    q=sum(max(0.,1-m*m*(a+sin(pi*k/(2*(b+1)))**2)/A)**3
          for k in range(1,(b+1)//2+1))*mesh
    x=32*sqrt(A)/(35*pi)*max(0.,1-m*m*a/A)**3.5
    assert q+1.e-10>=max(0.,x-mesh)
    if b==1 and m==20 and h<.01:
        assert q<x
# Single harmonic chain, continuum of temporal frequencies after the period limit.
for E in (.2,.5):
    gamma=4*sinh(E/2)**2
    H=[]
    for t in (200,400,800):
        n=4000
        p=sum(-log1p(-exp(-t*(gamma+4*sin(pi*(j+.5)/n)**2))) for j in range(n))/n
        H.append(sqrt(t)*exp(gamma*t)*p)
    assert min(H)>1/sqrt(1520*exp(1))
    assert abs(H[-1]-1/(2*sqrt(pi)))<.001
print("Clipped profile, missing first mesh and harmonic pressure consistent.")
