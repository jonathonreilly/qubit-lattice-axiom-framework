"""IP292. Exact finite identities and failure probes, no Wilson sampling."""
from fractions import Fraction as Q
from itertools import product

# Reversible stationary sign with rare weight and fresh labels.
for p in [Q(1, 2), Q(1, 37), Q(1, 10**6)]:
    mass = (p,1-p)
    for rho in [Q(1, 3), Q(99, 100)]:
        def kernel(j,i,k):
            return 1+rho**j*(int(i==k)/mass[k]-1)

        B = 6
        z = 1+rho**B
        therm = [mass[i]*kernel(B,i,i)/z for i in range(2)]
        assert sum(therm)==1
        for i,k in product(range(2),repeat=2):
            outer = [kernel(B//2,i,x)*kernel(B//2,k,x)/kernel(B,x,x)
                     for x in range(2)]
            assert sum(a*b for a,b in zip(therm,outer))==kernel(B,i,k)/z
        if p == Q(1,10**6):
            assert therm[0]>100*p
            assert sum(a*b for a,b in zip(mass,outer))!=kernel(B,i,k)/z
        for q in [2,3,11]:
            # One repeated pin gives normalized rank one.
            assert 1+rho**(B*q)>1

# Distinct pins: exact eigenvalues and diagonal inflation.
for H in [16,64,256]:
    N,r,q = H**3,H//4,4
    b = Q(H-1,N-1)
    c = (1-b)/H
    assert 1+(N-1)*b==H
    assert 1+(N-1)*b**q< Q(10,9)
    assert 1+(r-1)*((1-c)/(1+(r-1)*c))**q>2
    assert Q(r*(r-1),2*N) < Q(1,H)

# Polynomial moments of the exact profile on the first interval.
for j in range(101):
    t=Q(j,100)
    phi=1-3*t/4+t*t/3-t**3/16
    assert phi>=1-t+t*t/2
    assert phi>=Q(25,48) and 0<=Q(3,4)-2*t/3+3*t*t/16<=3*phi/2
assert (Q(25,48))**2 < (Q(25,12)+Q(1,2))/8
# The uncharged profile x^q alone is an invalid lower for the filtered trace.
assert Q(25,48)<1
print("IP292 pin normalization, diagonal inflation and quartic checks passed")

# Check the two thresholds of (4) on a span tilted into a discarded level.
# At true short levels (1,x,y), column span = (e0,e1+t e2).
for B in (2,6,10):
    x0,y0 = Q(3,4),Q(1,8)
    x,y = x0**B,y0**B
    t = y/x
    # Largest squared sine of the angle on the first two levels.
    angle2 = t*t/(1+t*t)
    assert angle2*x*x <= y*y
    for b in (1,3,17):
        tilt = t*(y0/x0)**b
        assert tilt**2/(1+tilt**2) <= angle2*4*(y/x)**(2*b//B)
        ritz = (x0+y0*tilt**2)/(1+tilt**2)
        assert y0<ritz<x0
        assert x0-ritz <= tilt**2
        for k in (1,5,41):
            err = (x0**(2*k)-ritz**(2*k)/(1+tilt**2))/(1-x0**(2*k))
            assert 0<=err<=12*tilt**2/(1-x0)**2
print("IP292 independent-column filtering checks passed")
