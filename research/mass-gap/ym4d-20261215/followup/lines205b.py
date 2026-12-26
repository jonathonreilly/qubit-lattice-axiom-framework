"""Finite checks for lines205b.md."""
from math import factorial, exp, cos, sin, pi, isclose
from fractions import Fraction as Q

def I(k,t):
    return sum((t/2)**(k+2*j)/(factorial(j)*factorial(k+j)) for j in range(65))

for t in (.5,2.,6.,12.):
    z=[I(k,t) for k in range(25)]
    assert all(z[k+1]*z[k-1]<z[k]**2 for k in range(1,24))
    for n in range(1,6):
        angles=[(i+.5)*pi/256 for i in range(256)]
        a=sum(exp(t*cos(x))*sin(x)*sin((n+1)*x) for x in angles)
        b=sum(exp(t*cos(x))*sin(x)**2 for x in angles)
        assert isclose(a/(b*(n+1)),z[n+1]/z[1],rel_tol=1e-6)
    B=100
    r=(z[2]/z[1])**B
    assert sum((n+1)**2*(z[n+1]/z[1])**B for n in range(1,24)) <= (1+r)/(1-r)**3-1+1e-12
for u in (Q(1,2),Q(1,10**12),1-Q(1,10**12)):
    d=Q(1,10)
    p,q=[u*(1+x)/(1+x*(2*u-1)) for x in (d,-d)]
    w=Q(2,5)
    m=w*p+(1-w)*q
    v=w*p*p+(1-w)*q*q-m*m
    assert v==w*(1-w)*(p-q)**2>0
    assert v<=4*d**2*min(u,1-u)**2/(1-d)**2
    assert v/(m*(1-m))<=16*d**2
print("Central scalars, product tail and rare-cell covariance passed.")
