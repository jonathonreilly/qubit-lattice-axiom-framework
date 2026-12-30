"""PD304 exact discrete controls for reflection, rarity and multiplicity.
No integration of a Wilson law or inference of a physical mass.
"""
from fractions import Fraction as Q
from itertools import product
from math import comb


def kernel(a, d):
    # Probability on integer displacements by the two geometric sums.
    return (1-a)/(1+a) * a**abs(d)


def reflection():
    a = Q(1, 2)
    c = kernel(a, 0)
    assert c * (1 + 2*a/(1-a)) == 1
    # Reflection about zero in the strict halves. The first identity
    # independently compares the reflected convolution to a Gram square.
    for u in product((-1, 0, 1), repeat=4):
        quadratic = sum(u[i]*u[j]*kernel(a, i+j+2)
                        for i, j in product(range(4), repeat=2))
        assert quadratic == c * sum(z*a**(i+1) for i, z in enumerate(u))**2
    # Normalized generating products at sites 1,2 with equal negative
    # parameters have determinant sign given by k2+k4-2*k3.
    # Perturb a nonnegative probability without preserving reflection.
    def perturbed(d):
        return kernel(a, d) + Q((abs(d) == 3) - 2*(d == 0), 48)
    assert perturbed(0) > 0
    assert sum(perturbed(i)-kernel(a, i) for i in range(-3, 4)) == 0
    assert kernel(a, 2)+kernel(a, 4)-2*kernel(a, 3) == Q(1, 48)
    assert perturbed(2)+perturbed(4)-2*perturbed(3) == -Q(1, 48)


def rare_pair():
    # Independent ordered Poisson pair categories meeting sites 0 or d.
    # Enumerate separate orientations, including pairs returning to one site.
    a = Q(1, 2)
    for d in (1, 2, 7):
        g, h = kernel(a, 0), kernel(a, d)
        for r in (2, 8, 128, 1024):
            intensity = Q(1, r*r)
            categories = [(2, 0, g), (0, 2, g)]
            for _ in range(2):
                categories.extend([(1, 1, h), (1, 0, 1-g-h), (0, 1, 1-g-h)])
            def cumulant(i, j):
                return sum(intensity*w*x**i*y**j/2 for x, y, w in categories)
            assert cumulant(1, 0) == cumulant(0, 1) == intensity
            assert cumulant(2, 0) == intensity*(1+g)
            assert cumulant(1, 1) == intensity*h
            assert cumulant(1, 1)/cumulant(2, 0) == h/(1+g) > 0
            # Union bound for any hit and exact mean of hitting pairs.
            assert r*cumulant(1, 0) == Q(1, r)
            assert r*sum(intensity*w/2 for x, y, w in categories if x) <= Q(1, r)
            # Enlarging singleton data removes the internal pairs.
            singleton = sum(intensity*w/2 for x, y, w in categories if x == 1)
            assert singleton == intensity*(1-g)
            rho = cumulant(1, 1)/singleton
            assert 0 < rho < 1 and rho**3 < rho


def edges():
    # At fixed lag the individual normalized singleton overlap vanishes
    # uniformly down the slow list, even though successive ratios tend to 1.
    for j in (1, 2, 12, 80):
        a = Q(j, j+1)
        value = lambda t: kernel(a, t)/(1+kernel(a, 0))
        assert value(3)/value(2) == a
        assert value(2) <= Q(1, 2*j)
    # One pair cannot touch all three boxes. A three-end process violates it.
    for x, y in product(range(3), repeat=2):
        assert len({x, y}) < 3
    assert len({0, 1, 2}) == 3



def visible_density():
    # On two one-point spaces the eigenvalues of the cross-block
    # operator are +/-rho. The norm product equals a geometric sum.
    for rho in (Q(0), Q(1, 3), Q(15, 16), Q(1)):
        partial = Q(0)
        for n in range(14):
            coefficient = sum(comb(2*k, k)*comb(2*(n-k), n-k)
                              for k in range(n+1))
            partial += Q(coefficient, 4**n)*rho**(2*n)
            if rho < 1:
                assert partial == (1-rho**(2*n+2))/(1-rho**2)
            else:
                assert partial == n+1  # no uniform sum at norm one
    # A two-point generating product with singleton intensities a,b
    # and shared-pair rate h. The normalization leaves one cross term.
    a, b, h = Q(1, 7), Q(1, 8), Q(1, 12)
    for u, v in product((Q(0), Q(-1, 3), Q(-2, 5)), repeat=2):
        raw = (a-h)*u + (b-h)*v + h*((1+u)*(1+v)-1)
        assert raw - a*u - b*v == h*u*v


if __name__ == '__main__':
    reflection()
    rare_pair()
    edges()
    visible_density()
    print('PD304 reflection, probability perturbation, rare pair, lag and visible density checks passed')
