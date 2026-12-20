"""Exact small-law tests for RH108. No simulation of four-dimensional Yang--Mills."""
from fractions import Fraction as F
from itertools import product

def mean(p, f):
    return sum(x*y for x, y in zip(p, f))

def variance(p, f):
    m = mean(p, f)
    return sum(x*(y-m)**2 for x, y in zip(p, f))

def normalize(p):
    return tuple(F(x, sum(p)) for x in p)

# The selected cap is the first two points. The neighbors can be strongly
# informative about whether it is visited.
def compare(laws, weights, f):
    mu = tuple(mean(weights, col) for col in zip(*laws))
    mass = sum(mu[:2])
    restricted = normalize(mu[:2])
    costs = [variance(p, f) for p in laws]
    ratio = min(min(a/b for a, b in zip(normalize(p[:2]), restricted))
                for p in laws)
    core = mass*variance(restricted, f)
    assert mean(weights, costs) >= ratio*core
    if mass >= F(1, 2):
        tail = sum(p*x*x for p, x in zip(mu[2:], f[2:]))
        assert variance(mu, f) <= core + 2*tail + 4*(1-mass)*mean(mu,[x*x for x in f])
    return variance(mu, f), core, mean(weights, costs)

laws = tuple(map(normalize, [(8, 3, 1), (1, 4, 15), (70, 80, 1)]))
weights = normalize((3, 2, 5))
for f in product((-1000, -1, 0, 1, 1000), repeat=3):
    compare(laws, weights, f)
full, core, inner = compare(laws, weights, (1, 1, 0))
assert full > core == 0 and inner < full
print("cap indicator: full, in-cap, conditioned", full, core, inner)
# In a balanced pair of sharply separated conditionals the Z-centered
# variance is arbitrarily small while the S-centered variance stays one.
for m in (10, 10**6):
    p = normalize((1, m))
    assert variance(p, (-1,1)) == F(4*m,(1+m)**2)
    print("mixing opposite pins", m, "within", variance(p,(-1,1)), "total", 1)
# 1/32 per doubling from scale 2^k to 2^(6k) absorbs the crude volume.
for k in range(1, 20):
    assert F(1,32)**(5*k)*2**(24*k) == F(1,2**k)
print("thin taper residual at R=2^(6k): 2^(-k)")
