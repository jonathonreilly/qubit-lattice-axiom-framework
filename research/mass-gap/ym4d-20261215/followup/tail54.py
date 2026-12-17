"""Exact controls for ET54. No Wilson simulation."""
from fractions import Fraction as Q
from itertools import product

def pair_prob(x, y, r):
    return (1 + x * y * r) / 2

def sign_test(r, R):
    endpoints = {}
    for xs in product((-1, 1), repeat=2*R+1):
        prob = Q(1,2)
        for a, b in zip(xs, xs[1:]):
            prob *= pair_prob(a,b,r)
        d = endpoints.setdefault((xs[0],xs[-1]), [Q(0), Q(0)])
        d[0] += prob
        d[1] += xs[R]*prob
    assert sum(d[0] for d in endpoints.values()) == 1
    norm2 = sum(a*a/p for p, a in endpoints.values())
    assert norm2 == 2*r**(2*R)/(1+r**(2*R))
    # A single arm gives only this much.
    assert norm2 > r**(2*R)
    # The joining conditional on the arms has the predicted correlation.
    assert norm2 < 1
    return norm2

for r in (Q(1,3), Q(9,10)):
    print("r", r, "two-arm squared predictions",
          *(sign_test(r,R) for R in (1,2,3,4)))
# A model of (2) with nontrivial common phases and independent local noise.
# Conditional on phase z, E[Xi] = z/3 on each of two independent lines.
def joined(shared_noise):
    return sum(Q(1,2)*pair_prob(z,x,Q(1,3))*pair_prob(z,y,Q(1,3))
               *x*(x if shared_noise else y)
               for z,x,y in product((-1,1),repeat=3))
assert joined(False) == Q(1,9)
assert joined(True) == 1
print("common phase",joined(False),"same interior",joined(True))
