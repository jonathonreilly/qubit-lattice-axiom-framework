"""Exact local algebra checks for PC272. No asymptotic or Monte Carlo estimate."""

from fractions import Fraction as F
from itertools import product
from math import factorial


def scalar_moment(order):
    # Chi-square four, from the product of four one-dimensional Gaussian MGFs.
    return 2**order * factorial(order + 1)


def expectation(*polys):
    return sum(
        scalar_moment(sum(powers)) * multiply(poly[k] for poly, k in zip(polys, powers))
        for powers in product(*(range(len(poly)) for poly in polys))
    )


def multiply(terms):
    result = 1
    for value in terms:
        result *= value
    return result


def radial():
    # Independent spherical expansion using E cos^2=1/4, E cos^4=1/8.
    f = (-F(1, 2), F(1, 4) / factorial(2))
    g = (F(1, 8), -f[1] / 2, F(1, 8) / factorial(4))
    assert expectation(f) == expectation(g) == expectation(f, g) == 0
    assert expectation(f, f) == F(1, 8)
    assert expectation(f, f, f) == F(1, 16) != expectation(f, f)
    assert expectation(f, (g[0], 0, g[2])) != 0
    # Marginal independence can hide a nontrivial common-posterior charge.
    odds = (F(3, 2), F(1, 2))
    assert sum(odds) / 2 == 1 < sum(v * v for v in odds) / 2


def entry(p, a, b):
    # Symmetric stochastic two-state matrix with ratio p.
    return (1 + (1 if a == b else -1) * p) / 2


def crossing():
    m, d, root = 8, 4, F(3, 5)
    r = root**2
    bits = (0, 1)
    joint = dict.fromkeys(product(bits, repeat=3), F(0))
    for path in product(bits, repeat=m):
        value = multiply(entry(r, x, path[(j + 1) % m])
                         for j, x in enumerate(path) if j != d)
        for w in bits:
            joint[path[0], path[1], w] += (
                value * entry(root, path[d], w) * entry(root, path[d + 1], w)
            )
    normalizer = sum(joint.values())
    assert normalizer == 1 + r**m
    chi = 0
    for a, b, w in joint:
        observed = joint[a, b, w]
        full = entry(r, a, b) * entry(r**(m-1), a, b)
        assert sum(joint[a, b, v] for v in bits) == full
        assert full != entry(r, a, b) * entry(r**(m-2), a, b)
        assert observed == (entry(r, a, b) * entry(root * r**(d-1), a, w)
                            * entry(root * r**(d-1), b, w))
        q = entry(r**d, w, w) / (1 + r**d)
        chi += observed**2 / (normalizer * full * q)
    assert 1 < chi <= (1 + r**d) * (1 + r**(d-1)) / normalizer


def residual():
    # Antipodal unit quaternions with exp(-2b)=1/16, lowering b to b/4.
    # Check both quadratic-form eigenvalues, and the missing Fourier payment.
    for sign in (-1, 1):
        before, after = 1 + F(sign, 16), 1 + F(sign, 2)
        assert before >= F(1, 4)**2 * after
        if sign > 0:
            assert before < after
    # At zero display, zero residual coupling makes the two signs independent.
    assert sum((x - y)**2 for x, y in product((-1, 1), repeat=2)) / F(4) == 2
    assert 2 * 50 == 100 < 128 and F(50**2, 4) > 6
    # Pointwise and quadratic-form orders go in different directions.
    assert F(1, 16) == F(1, 8) * F(1, 2)
    for path in product((-1, 1), repeat=5):
        squared_cost = sum((a-b)**2 for a, b in zip(path, path[1:]))
        assert 4 * squared_cost >= (path[0] - path[-1])**2


def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def real_product(links):
    result = (1, 0, 0, 0)
    for link in links:
        result = mul(result, link)
    return result[0]


def sectors():
    # Oriented links around a commutator, with sin(theta)=3/5.
    oriented = [(0, 1, 0, 0), (F(4, 5), 0, F(3, 5), 0),
                (0, -1, 0, 0), (F(4, 5), 0, -F(3, 5), 0)]
    target = real_product(oriented)
    assert 1 - target == 2 * F(3, 5)**2

    def noisy(signs):
        return real_product([(link[0] + F(sign, 3), *link[1:])
                             for link, sign in zip(oriented, signs)])

    assert sum(noisy(s) for s in product((-1, 1), repeat=4)) / 16 == target
    assert (noisy([1]*4) + noisy([-1]*4)) / 2 != target

    m, eta = 8, F(1, 256)
    raw = sum(eta**sum(x != path[j-1] for j, x in enumerate(path))
              for path in product((0, 1), repeat=m))
    assert raw == (1 + eta)**m + (1 - eta)**m
    normalized = raw / (1 + eta)**m
    assert normalized == 1 + ((1 - eta) / (1 + eta))**m
    assert normalized < 2 < raw


if __name__ == "__main__":
    radial()
    crossing()
    residual()
    sectors()
    print("PC272 exact crossing, radial, residual, commutator and ring controls passed")
