"""Exact finite comparisons for TS48. Python standard library."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial


def two_state(p, r, s):
    # Given W, draw the two endpoints independently. An erasure W
    # has probability 1-r. Otherwise W discloses one Bernoulli label.
    pi = (1-p, p)
    mu = (pi, (F(1), F(0)), (F(0), F(1)))
    mass = (1-r, r*pi[0], r*pi[1])
    states = range(2)
    f = lambda x, y: 1+r**s*(F(x == y)/pi[y]-1)
    heat = 1+r**(2*s+1)
    row_sq, pair, affinity, max_ratio = F(), F(), F(), F()
    for w, y in product(range(3), states):
        g = sum(mu[w][x]*f(x, y) for x in states)
        base = pi[y]*mass[w]
        row_sq += base*g**2
        for x, u in product(states, repeat=2):
            tilted = base*mu[w][x]*mu[w][u]*f(x, y)*f(u, y)
            pair += tilted
            # Jensen applied to one endpoint under the actual tilt.
            affinity += tilted*f(x, y)/g
            max_ratio = max(max_ratio, f(x, y))
    assert pair == row_sq == heat
    assert affinity == 1+r**(2*s)
    # Reusing the same endpoint at W yields mass H_(2s), not H_(2s+1).
    assert affinity-pair == r**(2*s)*(1-r) > 0
    visible = 4*p*(1-p)*r**(2*s+1)
    print("binary", p, "heat", heat, "reuse excess", affinity-pair,
          "max row", max_ratio, "bounded return", visible)


def gaussian(r, s):
    # Two routes to exp(2 B_beta). Precision update vs. subtracting
    # the Y-information in the common Gaussian reading from I(V;Y).
    a = r**(2*s)
    z = r*a
    base = (1+a)*(1+z)/((1-a)*(1-z))
    residual = 1+2*a*(1-r)/((1-a)*(1+z))
    assert base/residual == ((1+z)/(1-z))**2
    assert residual <= ((1-z)/(1-a))**4
    assert base/residual >= 1/(1-z)**2
    print("normal", r, "exp(2B0)", base, "exp(2Bend)", residual)


for p in (F(1, 2), F(1, 2**30)):
    two_state(p, F(15, 16), 2)
for r in (F(1, 2), F(255, 256)):
    gaussian(r, 2)
# A tiny spectral overlap can be hidden by an arbitrarily long fast transient.
a, slow, fast = F(1, 2**20), F(4095, 4096), F(1, 2)
norm2 = lambda t: a*a*slow**(2*t)+(1-a*a)*fast**(2*t)
assert norm2(1)/norm2(0) < F(251, 1000)
assert norm2(41)/norm2(40) > F(999, 1000)
print("tiny overlap: first return <251/1000, after 40 >999/1000")

# A one-coordinate section of the signed numerator in (3). Binomial
# finite differences kill degrees below n in the first argument.
n, eps = 8, F(1, 2**50)
nodes = [F(j, n) for j in range(n+1)]
base = [F(comb(n, j), 2**n) for j in range(n+1)]
alt = [p*(1+eps*(-1)**j) for j, p in enumerate(base)]
assert sum(alt) == sum(base) == 1
for k in range(n):
    g = sum(alt[i]*base[j]*(x-y)*(x+y)**k
            for i, x in enumerate(nodes) for j, y in enumerate(nodes))
    expected = eps*(-1)**n*factorial(n)/(2*n)**n if k == n-1 else 0
    assert g == expected
print("first nonzero signed derivative: order", k, "value", g)
