"""Finite checks for CR267. Exact identities and countercontrols, no Wilson data."""
from fractions import Fraction as F
from itertools import product
from math import cos, pi, sin


def score(x, a):
    return x**3 / (a*a + x*x)


def regression():
    # Exact symmetric two-state process, independent of the prediction (8).
    # One-step regression is (1-2p), measured by enumerating transition weights.
    for p in (F(1, 6), F(1, 10), F(1, 1000)):
        for a in (F(1, 3), F(2), F(5)):
            for lag in (2, 3, 5):
                cross = jump = norm = 0
                for path in product((-1, 1), repeat=lag+1):
                    w = F(1, 2)
                    for x, y in zip(path, path[1:]):
                        w *= p if x != y else 1-p
                    norm += w
                    dx = path[1]-path[0]
                    cross += w*score(dx, a)*path[-1]
                    jump += w*score(dx, a)*dx
                assert norm == 1
                assert 2*cross == jump*(1-2*p)**(lag-1)
                assert cross != jump*(1-2*p)**(lag-1)
                assert 2*cross != jump*(1-2*p)**lag
                # p serves as the shrinking time increment. Quadratic
                # regression alone misses the surviving jumps.
                assert jump/p == 2*score(2, a) > 0


def slice_scaling():
    # Integrate off-diagonal values on two small rational cubatures.
    # Drop 1/pi^2 in both kernels. No evaluation on the slice diagonal.
    for n in (2, 3):
        grid = list(product(range(n), repeat=3))
        values = []
        for r in (F(1), F(1, 2), F(1, 4)):
            cell = (r/n)**3
            poisson = variance = 0
            for p, q in product(grid, repeat=2):
                d = sum(((x-y)*r/n + (2*r if i == 0 else 0))**2
                        for i, (x, y) in enumerate(zip(p, q)))
                poisson += cell*cell*r/(r*r+d)**2
                if p != q:
                    e = sum(((x-y)*r/n)**2 for x, y in zip(p, q))
                    variance += cell*cell/(4*e)
            values.append((poisson, variance))
        for (p, v), (s, w) in zip(values, values[1:]):
            assert p == 8*s > 0 and v == 16*w > 0
            assert p != 32*s and v != 8*w


def causal():
    # Fixed spatial Fourier mode. The causal Green difference vanishes
    # before the cut. The inverse with the reversed sign fails this.
    for u in (F(1, 3), F(1, 2), F(3, 4)):
        for s, t in ((0, 1), (2, 5), (3, 8)):
            for r in range(-4, s+1):
                assert u**abs(r-t) == u**(abs(r-s)+t-s)
                assert u**abs(r-t) != u**(abs(r-s)+s-t)
    # Scaled four-dimensional lattice Fourier kernel at a nonzero momentum.
    q = [1.25, -0.75, 2., 0.25]
    for mass in (0, 1):
        def value(side):
            return 1 / (side*side*(mass*mass+sum(
                4*sin(x/(2*side))**2 for x in q)))
        reference = 0 if mass else 1/sum(x*x for x in q)
        errors = [abs(value(s)-reference) for s in (16, 64, 256)]
        assert errors[2] < errors[1]/10 < errors[0]/100
        assert abs(value(256)-reference) < 2e-5
        if mass:
            assert abs(value(256)-1/sum(x*x for x in q)) > .1


def escaping():
    for n in (2, 5, 13):
        law = [(2**j, F(1, n*4**j)) for j in range(1, n+1)]
        assert sum(m*x*x for x, m in law) == 1
        assert sum(m for _, m in law) < F(1, 3*n)
        weak = max(x*x*sum(m for y, m in law if y >= x)
                   for x, _ in law)
        assert weak <= F(4, 3*n)
        # A single escaping scale violates (11).
        assert (2**n)**2 * F(1, 4**n) == 1
    for x in (pi/11, 1., 2., pi):
        one, two = 1-cos(x), 1-cos(2*x)
        assert abs((4*one-two)-2*one*one) < 1e-13
        assert abs((2*one-two)-2*one*one) > .01


if __name__ == "__main__":
    regression()
    slice_scaling()
    causal()
    escaping()
    print("CR267 finite regression, dyadic scaling, causal, dispersion and tail checks passed")
