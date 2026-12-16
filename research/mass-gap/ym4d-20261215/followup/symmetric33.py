"""Finite algebra/control tests of SP33. No simulation of Wilson fields."""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, factorial, exp
import numpy as np


def paired():
    # Use a nonscalar Gram and compare symmetric compression with all bijections.
    rng = np.random.default_rng(933)
    n, h = 5, 3
    bases = list(combinations(range(n), h))
    u = np.zeros((n**h, len(bases)))
    for i, x in enumerate(bases):
        for p in permutations(x):
            u[np.ravel_multi_index(p, [n] * h), i] = factorial(h)**-0.5
    assert np.allclose(u.T @ u, np.eye(len(bases)))
    a = rng.normal(size=(n, n))
    a = np.eye(n) + a.T @ a / n
    b = np.linalg.cholesky(a)
    damp = b @ np.diag(np.exp(-np.arange(1, n + 1) / n)) @ b.T

    def compare(g):
        power = np.ones((1, 1))
        for _ in range(h):
            power = np.kron(power, g)
        true = u.T @ power @ u
        perm = np.zeros_like(true)
        wrong = np.zeros_like(true)
        for i, x in enumerate(bases):
            for j, y in enumerate(bases):
                terms = [np.prod([g[s, t] for s, t in zip(x, p)])
                         for p in permutations(y)]
                perm[i, j], wrong[i, j] = sum(terms), terms[0]
        assert np.allclose(true, perm)
        assert np.linalg.norm(true - wrong) > 1e-2
        assert not np.allclose(true, perm / factorial(h))
        return true
    g0, g1 = compare(a), compare(damp)
    assert np.linalg.eigvalsh(g0)[0] >= 1 - 1e-10
    assert np.linalg.eigvalsh(exp(-h / n) * g0 - g1)[0] >= -1e-10
    # A permutation of the second list must leave the answer unchanged.
    x = (0, 1, 2)
    y = (1, 2, 0)
    assert sum(all(s == t for s, t in zip(x, p)) for p in permutations(y)) == 1
    assert not all(s == t for s, t in zip(x, y))
    print("symmetric compression, tensor order and two normalization defects")


def contrasts():
    q, w = 12, 23
    signed = [Fraction((-1)**j * comb(q, j), 2**q) for j in range(q + 1)]
    assert sum(map(abs, signed)) == 1
    for k in range(q + 1):
        result = sum(c * j**k for j, c in enumerate(signed))
        assert (result == 0) == (k < q)
    d = 48
    # Alias on a torus. One coarse step kills it, one fine step does not.
    z = np.exp(2j * np.pi * (d // 2) / d)
    assert abs(((1-z)/2)**q) > .5 and abs(((1-z**d)/2)**q) < 1e-20
    v = np.polynomial.legendre.legvander(np.linspace(-1, 1, w), q - 1)
    basis = np.linalg.qr(v, mode="complete")[0][:, q:]
    p = basis @ basis.T
    assert np.linalg.matrix_rank(p) == w - q
    assert np.max(np.abs(v.T @ p)) < 1e-10
    assert np.linalg.norm(p, 1) <= w**.5
    assert np.linalg.norm(p @ np.ones(w)) < 1e-10
    print("12th difference, fine alias and polynomial complement")


def rows():
    for n, h, w, cap in [(131, 3, 1, 21), (877, 4, 5, 80), (128, 1, 3, 7)]:
        a = np.arange(n)
        x = a[:h] * (n // h)
        r = np.abs(a[:, None] - x)
        near = np.min(np.minimum(r, n-r), axis=1)
        direct = np.sum((1 + np.minimum(near, cap) / w)**-2)
        assert direct <= h * (1 + 2*w) + n * w*w / cap**2
    # Keeping a fixed cap as n grows cannot give a uniform row.
    def fixedcap(n):
        return sum((1 + min(j, n-j, 6))**-2 for j in range(n))
    assert fixedcap(10000) > 10 * fixedcap(100)
    print("capped cyclic rows and a fixed-cap failure")


def polynomial():
    # Evaluate the same positive filter on a binomial reference and by moments.
    # Reference is a product of h independent Laplace values in {1/2,3/4}.
    for h in (4, 8, 12):
        z = [Fraction(1, 2)**j * Fraction(3, 4)**(h-j) for j in range(h+1)]
        probs = [Fraction(comb(h,j), 2**h) for j in range(h+1)]
        # The threshold is arbitrary; test a nontrivial collection of binomial cells.
        outside = [j for j in range(h+1) if j <= h//4 or j >= 3*h//4]
        coeffs = [0] * (h+1)
        for j in outside:
            for k in range(h-j+1):
                coeffs[j+k] += comb(h,j) * (-1)**k * comb(h-j,k)
        assert sum(map(abs, coeffs)) <= 3**h
        direct = sum(p * sum(comb(h,j)*t**j*(1-t)**(h-j) for j in outside)
                     for p, t in zip(probs, z))
        moments = [((Fraction(1, 2)**j + Fraction(3, 4)**j)/2)**h
                   for j in range(h+1)]
        assert direct == sum(a*x for a,x in zip(coeffs, moments))
        assert 0 <= direct <= 1
    # Uniform gap for the two intervals in the Bernstein transfer.
    mu, delta = 1., .3
    for h, m in product(range(1, 60), range(1, 80)):
        if m >= h:
            k = (m//h)*h/m
            assert .5 <= k <= 1
            for sign in [-1, 1]:
                gap = abs(exp(-k*(mu+sign*delta))-exp(-k*(mu+sign*delta/2)))
                assert gap >= .25*delta*exp(-mu-delta)
        else:
            assert m//h == 0
    print("binomial filter in spectral and moment coordinates, rounding range")


def earlier_cut():
    # A kernel makes the endpoint genuinely different without the extra margin.
    x = np.array([1., .75, .3, 0.])
    q2b = np.array([0., 1., -1., 3.])
    for b in range(1, 6):
        qb = x**b * q2b
        q = x**b * qb
        for s in range(-2*b, 2*b+1):
            actual = qb @ (x**(s+2*b) * qb)
            moment = q[:3] @ (x[:3]**s * q[:3])
            assert abs(actual-moment) < 1e-12
            cut = s//2
            assert -4*b < cut < s+4*b
            assert s+2*b >= 0
        bad = qb.copy()
        bad[-1] = 1.
        assert np.allclose(x**b * bad, q)
        assert abs((bad @ bad) - (qb @ qb) - 1.) < 1e-12
    print("signed cut moments, active support and an endpoint kernel defect")


if __name__ == "__main__":
    paired()
    contrasts()
    rows()
    polynomial()
    earlier_cut()
