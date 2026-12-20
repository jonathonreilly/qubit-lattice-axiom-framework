"""PA120 and DC120. Finite controls only. Python 3, standard library."""
from fractions import Fraction as F
from math import exp, sinh, pi

# Most adverse allowed diagonal curvatures at the weak center.
assert -F(1, 32)+F(2, 6)-6*F(1, 36) == F(13, 96)
assert -F(1, 32)-6*F(1, 36) < 0  # losing the mixed term
# Fixed-order exponents in the net and the nested cutoffs.
assert -6 - 2*6 + 2 - 6 + 6 == -16
assert 16 - 18 <= -1
# DC120 uses a positive exponent to sum the dyadic bound.
assert sum(F(1, 2)**i for i in range(48)) < 2 < sum(1 for _ in range(48))

def dot(x, y):
    return sum(a*b for a, b in zip(x, y))

def perp_loss(x, v):
    return dot(x, v)**2/dot(v, v)

def diff(x, y):
    return tuple(a-b for a, b in zip(x, y))

def norm2(x):
    return dot(x, x)

def proj(x, v):
    return diff(x, tuple(a*dot(x, v)/dot(v, v) for a in v))

for z in range(2, 15):
    starts = [(F(1), F(z)), (F(z), F(-1)), (F(2), F(-3))]
    normals = [(F(z), F(1)), (F(z), F(-1)), (F(3), F(2))]
    for u in starts:
        for k in [1, 2, 7]:
            v = u
            for w in normals*k:
                v = proj(v, w)
            a = k*sum(perp_loss(u, w) for w in normals)
            d = norm2(u)-norm2(v)
            assert (norm2(diff(u, v))+d)**2 <= 4*a*d
            assert norm2(diff(u, v)) <= a and d <= 4*a
            if k == 1:
                assert sum(perp_loss(v, w) for w in normals) <= 2**2*d

# Noncommuting positive 2 by 2 forms. Directly test the resolvent order.
def pos(a):
    return a[0] >= 0 and a[2] >= 0 and a[0]*a[2] >= a[1]**2

def scale(t, a):
    return tuple(t*x for x in a)

def rat(n, a):
    x, y, z = scale(n, a)
    d = (1+x)*(1+z)-y*y
    return (1-(1+z)/d, y/d, 1-(1+x)/d)

R = (F(1, 4), F(0), F(1, 2))
Q = (F(1, 3), F(1, 10), F(2, 5))
assert (R[0]-R[2])*Q[1] != 0 and not pos(diff(R, Q))
for n in [1, 2, 7, 49, 10000]:
    assert pos(diff(rat(n, Q), scale(F(1, 2), rat(n, R))))
    assert pos(diff(scale(2, rat(n, R)), rat(n, Q)))
    for j in range(11):
        x = F(j, 10)
        r = n*x/(1+n*x)
        assert r <= 1-(1-x)**n <= 2*r

def heat(m, h):
    return 1-exp(-4*m*m*sinh(h/(2*m))**2)

assert heat(1024, 1) > 0.63
assert heat(1024, 2*pi/1024) < 0.00004
print("PA120: mixed Hessian, nested loss, ordered projections, resolvents and heat controls passed")
