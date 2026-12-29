"""SG273. Signed independence polynomial and scale tests."""
from fractions import Fraction as F
from itertools import product
from math import prod


def ind(x):
    return sum(prod(t for t, b in zip(x, eps) if b)
               for eps in product((0,1), repeat=len(x))
               if not any(u*v for u, v in zip(eps, eps[1:])))


# Graph is a four-vertex line. One-sign conditional-copy correlations
# survive even after removing all adjacent contacts.
for x in product([F(-1,60), F(1,50), F(0)], repeat=4):
    z = ind(x)
    assert z > 0
    assert z == ind(x[:-1]) + x[-1]*ind(x[:-2])
    assert abs(z/ind(x[:-1])-1) <= 2*abs(x[-1])
    assert abs(z-1-sum(x)) <= 3*sum(t*t for t in x)
assert ind([F(-3,4)]*2) < 0  # small-activity condition needed
p = F(1,100)
assert (ind([p]*4)+ind([-p]*4))/2 == 1+3*p**2
assert ((1+p)**4+(1-p)**4)/2 > 1+3*p**2
# Reusing one residual in the conditional second moment restores a
# spurious linear term, even for a one-cell centered two-point law.
r = (-1,1)
assert sum(a*b for a,b in product(r, repeat=2)) == 0
assert sum(a*a for a in r) > 0
assert 3*F(3,5)-F(35,18) == -F(13,90)
assert 3*F(2,3)-F(35,18) > 0
print("SG273: 81 signed patterns, slack, shared-label and copy controls passed")
