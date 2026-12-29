"""Exact finite controls of OC268. No Wilson simulation."""
from fractions import Fraction as F
from itertools import product

import sympy as s


def relative_kernel():
    # Squared-angle version of SD244 (2). A pole can make S decrease.
    for z in [F(0), F(1, 3), F(2, 3), F(99, 100)]:
        for constant in (0, 1):
            t = [F(1, 2**i) for i in range(16, -1, -1)]
            a = [constant + (1-z)*(4-x)/((1+z)*((1-z)**2+z*x))
                 for x in t]
            weighted = [x*u/(4-x) for u, x in zip(a, t)]
            assert all(x < y for x, y in zip(weighted, weighted[1:]))
            assert all(x > y for x, y in zip(a, a[1:]))
            for x, u in zip(t, a):
                assert x*u <= F(4, 3)*t[-1]*a[-1]


def midpoint():
    z = F(3, 5) + s.I*F(4, 5)
    e = (1, 1, 1, z)

    def average(pair):
        return s.prod((1+e[i])/s.Integer(2) for i in range(4)
                      if i not in pair)

    w12, w13 = 1, -1
    scalar = s.simplify(w12/average((1, 2)) + w13/average((1, 3)))
    assert w12+w13 == 0
    assert scalar != 0
    assert s.simplify(scalar*(1+z)-(1-z)) == 0


def exponents():
    r = F(7, 800)
    b = F(9, 800)
    assert min(2*(b-r), b, F(1, 20)-4*b) == F(1, 200)
    assert 2*r-F(1, 80) == F(1, 200)
    # The missing first-order factor would lose the small-frequency gain.
    assert -F(1, 80) < 0
    d = F(1, 200)
    gamma = F(3, 1400)
    assert 2*gamma/3 == (d-gamma)/2  # strict interior needed
    for factor in (F(1, 10), F(1, 2), F(99, 100)):
        g = gamma*factor
        b0 = (2*g/3+(d-g)/2)/2
        a0 = g/3 + (b0-2*g/3)/2
        small = F(1, 100000)
        assert max(g-(3-small)*a0, (g+(1+small)*a0)/2-b0,
                   g-(1-small)*a0-b0, b0+(g-d)/2,
                   2*b0+g-F(1, 10)) < 0
    for i in range(2, 50):
        eta = F(1, i)
        theta = eta/(1+eta)
        clip = 1/(2+4*theta)
        assert 0 < theta*clip == F(1, 4)-clip/2


def mixture():
    # A mixture of persistent two-state chains at two distinct energies.
    probs = [F(1, 5), F(4, 5)]
    means = [-4, 1]
    scales = [3, 2]
    rates = [F(1, 2), F(1, 4)]
    assert sum(p*m for p, m in zip(probs, means)) == 0
    atom = sum(p*m*m for p, m in zip(probs, means))
    assert atom > 0
    for h in range(8):
        direct = sum(
            p*(m+a*i)*(m+a*j)*(1+i*j*z**h)/4
            for p, m, a, z in zip(probs, means, scales, rates)
            for i, j in product((-1, 1), repeat=2))
        moving = sum(p*a*a*z**h for p, a, z in zip(probs, scales, rates))
        assert direct == atom+moving and direct != moving
    # A rare invariant label can have tiny unconditional distance to a
    # constant measurement but preserve its entire standardized variance.
    p = F(1, 10**6)
    assert p < F(1, 100)
    assert 1-p > F(99, 100)
    assert (p*(1-p)**2+(1-p)*p**2)/(p*(1-p)) == 1


if __name__ == "__main__":
    relative_kernel()
    midpoint()
    exponents()
    mixture()
    print("OC268 finite controls passed")

# The bins may shrink with the total of the row.
for x in [F(0),F(1),F(10**7),F(-10**26)]:
    width = F(1,100)/(1+abs(x))
    assert (x*width)**2 <= F(1,10000)
for p in [F(1,1000),F(1,100),F(2,5)]:
    assert (1-p)**2*p <= 2*(2*p*(1-p))
