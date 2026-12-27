#!/usr/bin/env python3
"""AH216 finite controls. Only Python's standard library is required."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import exp, hypot, isclose, log, pi, prod, sin, sinh, cos, sqrt


def close(x, y, tol=5e-11):
    assert isclose(x, y, rel_tol=tol, abs_tol=tol), (x, y)


def affinity_norm(matrix):
    # Positive Gram matrix, certified by its min and max component ratios
    # in exact arithmetic. Here the square roots are floating diagnostics.
    roots = [[sqrt(x) for x in row] for row in matrix]
    gram = [[sum(x*y for x, y in zip(a, b)) for b in roots] for a in roots]
    if len(gram) == 2:
        # A rare slow sign can make power iteration arbitrarily slow.
        a, b = gram[0]
        c = gram[1][1]
        return sqrt((a+c+hypot(a-c, 2*b))/2)
    u = [1.] * len(gram)
    for _ in range(5000):
        v = [sum(x*y for x, y in zip(row, u)) for row in gram]
        ratios = [x/y for x, y in zip(v, u)]
        if max(ratios) - min(ratios) < 1e-12:
            return sqrt(max(ratios))
        u = [x/max(v) for x in v]
    raise ArithmeticError("power iteration")


def check_windows():
    # Enumerate all length-eight circles, including the missing bridges.
    words = list(product(range(2), repeat=3))
    for p, r in [(Q(1, 7), Q(3, 5)), (Q(2, 5), Q(1, 10)), (Q(1, 2), Q(4, 5))]:
        mu = [1-p, p]

        def step(x, y, n=1):
            return mu[y] + r**n * (int(x == y) - mu[y])

        heat = 1 + r**8
        pair = [[Q(0) for _ in words] for _ in words]
        for z in product(range(2), repeat=8):
            mass = prod(step(z[i-1], z[i]) for i in range(8)) / heat
            pair[words.index(z[:3])][words.index(z[4:7])] += mass
        assert sum(map(sum, pair)) == 1
        rows = [[Q(0), Q(0)], [Q(0), Q(0)]]
        stat = [mu[x]*step(x, y)*step(y, z) for x, y, z in words]
        overlap = 0.0
        for i, (x, y, z) in enumerate(words):
            for j, (u, v, w) in enumerate(words):
                factored = stat[i]*stat[j]*step(z, u, 2)*step(w, x, 2)
                assert pair[i][j]*heat*mu[u]*mu[x] == factored
                rows[y][v] += pair[i][j]
                overlap += sqrt(pair[i][j]*stat[i]*stat[j])
        close(affinity_norm(rows), 1/sqrt(heat))
        norm = affinity_norm(pair)
        assert 1/((1+r**4)*sqrt(heat)) <= overlap + 1e-12
        assert overlap <= norm + 1e-11 and norm <= 1/sqrt(heat) + 1e-11

        # Change both outer pins with a completely unobserved center.
        odds = [step(x, u, 2)*step(y, v, 2)/(step(x, v, 2)*step(y, u, 2))
                for x, y, u, v in product(range(2), repeat=4)]
        for x, y, u, v, z in product(range(2), repeat=5):
            old = step(x, z, 2)*step(z, y, 2)/step(x, y, 4)
            new = step(u, z, 2)*step(z, v, 2)/step(u, v, 4)
            assert old <= max(odds)**2 * new


def check_rank():
    # A genuinely signed rank-two approximation, with rows given in a
    # two-vector basis. Verify domination on every entry by rational arithmetic.
    coeffs = [(4, 0), (0, 3), (1, 1), (-1, 6), (1, -1)]
    make = lambda a, b: (a, b, a+b, 2*a+b)
    raw = [make(*c) for c in coeffs]
    scale = sum(sum(v for v in row if v > 0) for row in raw)
    target = [[Q(max(x, 0), scale) for x in row] for row in raw]
    mass = [sum(map(abs, row)) for row in raw]
    basis = [(Q(x, m), Q(y, m)) for (x, y), m in zip(coeffs, mass)]
    i, j = max(combinations(range(len(raw)), 2),
               key=lambda ij: abs(basis[ij[0]][0]*basis[ij[1]][1]
                                  - basis[ij[0]][1]*basis[ij[1]][0]))
    for h, row in enumerate(raw):
        for k, value in enumerate(row):
            assert abs(value) <= mass[h]*(Q(abs(raw[i][k]), mass[i])
                                           + Q(abs(raw[j][k]), mass[j]))
    error = Q(sum(mass), scale) - 1
    assert 0 < error < 1
    assert 1 - error <= sqrt(2*(1+error))*affinity_norm(target)


def add(*vs):
    return tuple(map(sum, zip(*vs)))


def mul(s, v):
    return tuple(s*x for x in v)


def sub(x, y):
    return add(x, mul(-1, y))


def square(v):
    return sum(x*x for x in v)


def quat(q, r):
    a, b, c, d = q
    e, f, g, h = r
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def star(q):
    return (q[0],) + mul(-1, q[1:])


def sphere(x, t=1.):
    n = sqrt(square(x))
    return (cos(t*n),) + mul(sin(t*n)/n if n else t, x)


def check_patch():
    # Noncommuting transports. Form the exact chords independently of
    # the mean/residual expression and take the weak-noise limit.
    x = [(1, 2, 0), (0, -1, 1), (1, 1, -1), (-2, 0, 0)]
    y = [(-1, 2, 0), (0, 2, 1), (-2, 0, -1), (1, 1, -1)]
    u = [(0, 0, 0), (1, 2, 1), (2, -1, 1), (0, 1, -2)]
    g = sphere((0.5, -0.3, 1.))
    rotate = lambda v: quat(quat(g, (0.,) + v), star(g))[1:]
    mx, my = mul(.25, add(*x)), mul(.25, add(*y))
    first = 4*square(sub(mx, rotate(my)))
    for i in range(4):
        diff = sub(sub(x[i], mx), rotate(sub(y[i], my)))
        first += square(sub(diff, sub(u[i], u[(i+1) % 4])))
    for t in [1e-2, 1e-3, 1e-4, 1e-5]:
        a = [quat(sphere(v, t), g) for v in u]
        chord = sum(square(sub(quat(sphere(x[i], t), a[(i+1) % 4]),
                               quat(a[i], sphere(y[i], t)))) for i in range(4))
        assert abs(chord/t**2 - first) < 300*t
    # At two different positive radii the stripped kernel has nonzero minor.
    factor = lambda z: sinh(4*z)/(4*z)
    assert factor(.25)*factor(1.) > factor(.5)**2


def check_controls():
    for L in (16, 64, 256, 1024):
        B = 2*int(log(L, 2))
        # Hidden state. The exact normalized thermal pair has two levels
        # even when the second stationary mass is tiny.
        for E in (1., 1/L**2):
            for p in (0.5, L**-12):
                mu = [1-p, p]
                r = exp(-B*E/2)
                heat = 1 + r*r
                amplitude = [[r*int(i == j) + (1-r)*sqrt(mu[i]*mu[j])
                              for j in range(2)] for i in range(2)]
                joint = [[x*x/heat for x in row] for row in amplitude]
                close(sum(map(sum, joint)), 1)
                close(affinity_norm(joint), 1/sqrt(heat))
                if E == 1.:
                    assert heat-1 <= 1/L
                else:
                    assert heat > 1.9
        # A cube of nonzero massless Fourier modes. No zero oscillator.
        M = int(L/(12*B))
        if M:
            assert 2*pi*sqrt(3)*M*B/L < 1
            count = (2*M+1)**3-1
            assert -count*log(1-exp(-1)) > count/3


if __name__ == "__main__":
    check_windows()
    check_rank()
    check_patch()
    check_controls()
    print("AH216 finite controls passed (windows, signed rank, patch, spectra)")
