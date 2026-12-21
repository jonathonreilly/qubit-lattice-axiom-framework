"""GW122. Rational checks of attenuation and clipping, plus a direct control."""
from fractions import Fraction as Q
from math import sin, pi
def U(t,x):
    a,b=Q(0),Q(1)
    for _ in range(t):
        a,b=b,2*x*b-a
    return a
for t in (1,2,3,4,7,11,19,31,60):
    assert U(t,1)==t
    for j in range(100):
        x=Q(j,100)
        assert abs(U(t,x))<=t
        assert (1-x*x)*U(t,x)**2<=1
# A positive unaccelerated power cannot replace the polynomial at this price.
assert (1-Q(99,100)**2)*Q(99,100)**198 > Q(1,100**2)
# A second clip at M instead of M^2 can lose a constant against the
# first bounded output even when the unclipped input has second norm one.
for M in (2,8,128,1024):
    p=Q(1,4*M*M)
    assert p*(2*M)**2==1 and p*M*(2*M-M)==Q(1,4)
    assert p*M*max(0,2*M-M*M)==0
# Cube Fourier amplitude at p=(1/L,...,1/L), squared for the l2 unit vector.
for L in (8,16,32,128):
    w=(sin(.5)/sin(.5/L))**8/L**4
    assert .6*L**4<w<=L**4
print("GW122 polynomial, unaccelerated control, two clipping scales and cube pass")
