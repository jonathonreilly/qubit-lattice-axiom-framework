"""Exact certificate for AT309. Run python3 turn309.py."""
from fractions import Fraction as F
from math import isqrt

def upperroot(q):
    d = 10**9
    return F(1 + isqrt(q.numerator*d*d//q.denominator), d)

def lowerroot(q):
    return -F(1, 10**9) + upperroot(q)

def old_hi(t):
    return 3 + upperroot(20 + 16*t)/2 - lowerroot(26 + 10*t)

# On each interval use the exact maximizing point of the old
# function and bound the nonnegative subtraction downwards.
def certificate(den, target):
    for i in range(-1000, 1000):
        l, r = F(i, 1000), F(i+1, 1000)
        z = max(l, min(r, -F(7, 20)))
        q2 = (1 - max(l*l, r*r))/(26 + 10*r)
        assert old_hi(z) - q2/den < target

certificate(12, F(15072, 100000))
certificate(F(26, 3), F(14948, 100000))
certificate(7, F(14841, 100000))
# The sharper single-private-end bound handles dimers if every link has
# a private end. With 20 private ends the affine envelope suffices.
target = 3*100000*F(314159, 100000)**2/11
assert 9*(15072+14841+2) > target
assert 8*15072 + 10*14841 + 18 < target
assert 18*(14948+1) < target
assert 2*14948 < 15072+14841
t = -F(7, 20)
q2 = (1-t*t)/(26+10*t)
old_lo = old_hi(t) - F(2, 10**9)
# Dropping both end rotations in this estimate fails for 18,
# and the all-three-link price alone does not prove 19.
assert 18*11*(old_lo-q2/12) > 3*F(22, 7)**2
assert 19*11*(old_lo-q2/7) > 3*F(22, 7)**2
a, b = F(1, 7), F(1, 14)
assert a+2*b-((a+2*b)**2+5*a*a+20*b*b)/2 == F(1, 7)
# Multiplying two conditional rejections is a different experiment
# from copying the same rejection or redrawing the history.
p, h = F(1, 100), F(1, 2)
assert (p*h)**2 < p*h**2 < p*h
print("AT309 simultaneous price, 18 vs 19, missing rotations and replication passed")
