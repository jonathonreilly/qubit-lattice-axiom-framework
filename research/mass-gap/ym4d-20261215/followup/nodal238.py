"""NT238 finite checks. Python 3, rational except for rate controls."""
from fractions import Fraction as F
from itertools import product, combinations
from math import exp, sinh


def incidence():
    side = 4
    row = list(product(range(side), repeat=3))

    def shift(x, j):
        return tuple((v + (i == j)) % side for i, v in enumerate(x))

    links = list(product(row, range(3)))
    counts = {link: {} for link in links}
    for x in row:
        for i, j in combinations(range(3), 2):
            face = [(x, i), (x, j), (shift(x, i), j), (shift(x, j), i)]
            for e, f in product(face, repeat=2):
                if e != f:
                    counts[e][f] = counts[e].get(f, 0) + 1
    c = F(3, 96-6)
    for e, adj in counts.items():
        assert all(counts[f][e] == v for f, v in adj.items())
        assert c*sum(adj.values()) == F(2, 5)
    assert c / (1 - 12*c) == F(1, 18)


def sphere():
    # The quaternion Haar scalar's 2j-th moment is Catalan(j)/4^j.
    # Z(t) = sum (t^2/4)^j/(j!(j+1)!). Bound Z from above
    # and Z' from below to check the claimed chord constant.
    too_small = False
    for t in (2, 10, 30, 90, 300):
        term, z, dz = F(1), F(1), F(0)
        for j in range(1, 2*t + 20):
            term *= F(t*t, 4*j*(j+1))
            z += term
            dz += term*F(2*j, t)
        # Subsequent ratios for Z and for Z' are below 1/8.
        assert F(t*t, 4*j*(j+2)) < F(1, 8)
        assert 2*t*(1-dz/(z+term/7)) <= 3
        too_small |= 2*t*(1-(dz + term*F(2*j, 7*t))/z) > F(29, 10)
    assert too_small


def posterior():
    # Two-state conditional resampling analogue.
    for m in (2, 11, 10000):
        targets = (-1, 1)
        r = F(m-1, m+1)
        p = lambda x, z: (1+r*x*z)/2
        obs = lambda x, y: F(6+x*y*5, 12)
        total = risk = mean = F(0)
        for a, x, b, y in product(targets, repeat=4):
            mass = p(a, x)*p(x, b)*obs(x, y)/2
            total += mass
            weights = {z: p(a, z)*p(z, b)*obs(z, y) for z in targets}
            norm = sum(weights.values())
            for z in targets:
                risk += mass*weights[z]/norm*(x-z)**2
                mean += mass*weights[z]/norm*z
        assert total == 1 and mean == 0
        assert 0 < risk <= 2*(1-r*r)
        # Survival of the center conditional on two positive ends.
        surv = p(1, 1)**2/(p(1, 1)**2+p(1, -1)**2)
        assert surv >= p(1, 1)**2
        assert (1-r)**2 < 1-r*r


def controls():
    for m in (32, 1024, 32768):
        for L in (1, m):
            w = 1/(m*L)
            r = exp(-w)
            b = 48+r*r/9
            weighted = 2*sinh(w)/(1+2*b)**1.5
            assert 0.001 < L*m*weighted < 0.003
            assert weighted <= 8*(1-r*r)
        assert 0.13 < ((m-1)/(m+1))**m < 0.14
        assert m*F(1, m**42) < F(1, m)


if __name__ == "__main__":
    incidence()
    sphere()
    posterior()
    controls()
    print("Incidences, Haar moments, conditional sampling and rate controls passed.")
