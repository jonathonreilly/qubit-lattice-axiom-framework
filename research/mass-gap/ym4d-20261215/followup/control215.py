"""Exact tests of the Gaussian pairing bounds. No lattice estimates."""
from fractions import Fraction as F
from itertools import product
from math import prod
from functools import cache

# Two independent local Gaussian common modes plus a shared one and
# independent site noise. The within-block lower discards the shared mode.
def covariance(i,j):
    return F(i == j) + F(i//4 == j//4, 4) + F(1,16)

@cache
def wick(slots):
    if not slots:
        return F(1)
    return sum(covariance(slots[0],slots[j])*wick(slots[1:j]+slots[j+1:])
               for j in range(1,len(slots)))

sites = tuple(range(8))
pair = wick(sites)
off = max(sum(covariance(i,j) for j in sites if j != i) for i in sites)
assert 3**2*F(1,4)**4 < pair < off**4
# A single block of four sites has three matchings, not a single one.
assert wick(tuple(range(4))) == 3*covariance(0,1)**2
# The row bound for six slots needs the diagonal term.
assert wick((0,)*6) <= (6*covariance(0,0))**3
assert wick((0,)*6) > 0

# The sine sign average selects odd degrees at every vertex.
edges = [(i,j) for i in range(4) for j in range(i)]
for mask in product((0,1),repeat=len(edges)):
    selected = [e for e,include in zip(edges,mask) if include]
    coeff = sum(prod(s)*prod(s[i]*s[j] for i,j in selected)
                for s in product((-1,1),repeat=4))
    assert bool(coeff) == all(sum(i in e for e in selected)%2 for i in range(4))
    if coeff:
        assert len(selected) >= 2
print("Gaussian pairing and sine sign controls", pair)

# Normal finite differences of the time Green coefficient compared to
# on-shell tangential substitution, with an actual contact as a control.
r = F(1,2)
S = r+1/r-2
tangent = F(1,8)
def green(t):
    return r**abs(t)/(1/r-r)
def derivative(g,t):
    return (g(t+2)-4*g(t+1)+(6+tangent)*g(t)-4*g(t-1)+g(t-2))
def kernel(t):
    return derivative(lambda u: derivative(green,u),t)
def multiplier(t):
    return (S*S+tangent)**2 * green(t)
for t in (-12,-5,5,9):
    assert kernel(t) == multiplier(t)
assert kernel(3) != multiplier(3)
print("two derivative insertions and a contact",kernel(5),kernel(3)-multiplier(3))
