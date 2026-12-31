"""PH316 finite geometry, one-link quadrature and joint influence controls."""
from cmath import exp as cexp
from itertools import combinations, product
from math import cos, exp, pi, sin, sqrt


def geometry(s, b):
    """Exact enumeration for the two identifications of the seam."""
    space = range(s)
    sites = list(product(range(2), space, space, space, range(b)))

    def step(p, d, switched):
        v = list(p)
        v[d] = (v[d]+1) % (s if d < 4 else b)
        if d == 4 and v[d] == 0 and switched:
            v[0] ^= 1
        return tuple(v)

    def face(p, i, j, switched):
        return [(p, i), (step(p, i, switched), j),
                (step(p, j, switched), i), (p, j)]

    def color(pattern):
        return {(v, 1) for v in sites if tuple(t % 2 for t in v[2:]) == pattern}

    first, second = color((0, 0, 0)), color((1, 1, 1))
    wrong = color((0, 0, 1))
    assert len(first) == len(second) == len(sites)//8
    valid, invalid = first | second, first | wrong
    for switched in (False, True):
        collisions = 0
        for v in sites:
            for i, j in combinations(range(1, 5), 2):
                edges = set(face(v, i, j, switched))
                assert len(edges) == 4
                assert len(edges & valid) <= 1
                collisions += len(edges & invalid) > 1
        assert collisions > 0
    v = (0, 0, 0, 0, b-1)
    test = face(v, 2, 4, False)
    assert not set(test) & (first | second)
    upper = step(v, 4, False)
    assert sum(upper in (u, step(u, d, True)) for u, d in test) == 1
    assert sum(upper in (u, step(u, d, False)) for u, d in test) == 2


def link(x, a, y, n):
    # Haar angle quadrature conditional on staple length a.
    den = h2 = 0.
    num = 0j
    for k in range(1, n):
        t = pi*k/n
        h = x*a*(1-cos(t))
        weight = sin(t)**2 * exp(-h)
        num += weight * cexp(-1j*y*h/x)
        den += weight
        h2 += weight*h*h
    return abs(num)/den, h2/den


def local_checks():
    for x, a in product((16, 64, 256), (0., 0.002, 0.5, 3., 6.)):
        y = 1.5
        d, h2 = link(x, a, y, 2048)
        assert abs(d-link(x, a, y, 1024)[0]) < 1.e-12
        assert 1 >= d-1.e-13 and d+1.e-13 >= 1.-y*y*h2/(2*x*x)
        if a >= 3.:
            assert 1. < x*x*(1.-d) < 2.
        if a == 0.:
            assert abs(d-1.) < 1.e-13


def influence():
    # Two-point I and B phases with an independent binary seam label.
    # Summing I is exact. B leaves a further factor cos(t) in the mean.
    # Reversing the seam probabilities realizes equality in (2) for (4).
    t = 0.8
    d = cos(t)
    for epsilon in (0., 0.01, 0.125, 0.5):
        values = []
        for sign, j in product((-1, 1), range(2)):
            w = sum(cexp(1j*t*(k+sign)) for k in (-1, 1))/4
            values.append((w*(1-epsilon, epsilon)[j], w*(epsilon, 1-epsilon)[j]))
        a, c = (sum(z) for z in zip(*values))
        assert abs(a-d*d) < 1.e-14 and abs(c-d*d) < 1.e-14
        assert abs(sum(abs(u) for u, _ in values)-d) < 1.e-14
        xi = [v/c-u/a for u, v in values]
        assert abs(sum(xi)) < 1.e-14
        optimum = sum(abs(w) for w in xi)**2
        assert abs(optimum-4*(1-2*epsilon)**2/d**2) < 1.e-13
        if epsilon == 0.5:
            assert optimum == 0.  # Proportional densities kill the influence.
        # Enumerate the nonlinear ratio at the oracle law (uniform here).
        # Near-singularity is needed. At epsilon=1/2 failure disappears.
        for k in (1, 2, 4, 8):
            assert k <= (2/d)**2
            failures = 0
            for picks in product(range(4), repeat=k):
                den = sum(values[i][0] for i in picks)
                num = sum(values[i][1] for i in picks)
                failures += den == 0 or abs(num*a/(den*c)-1) >= 1/32
            if epsilon <= 0.125:
                assert failures*96 >= 4**k
            else:
                assert failures == 0
        for alpha, gamma in [(1., -1.), (1j, 1.), (3., -5.+0.1j)]:
            lhs = sum(abs(alpha*u+gamma*v) for u, v in values)
            assert lhs + 1.e-13 >= (1-2*epsilon)*d*(abs(alpha)+abs(gamma))


def tiny_mode():
    # Explicit power P + lambda^b (1-P), including a rare stationary label.
    for m in (16, 256, 4096):
        b = 4*m
        for w in (0.5, 1.e-60):
            for rate in (1./m, 1./m**2):
                q = exp(-rate*b)
                a, c = w+q*(1-w), (1-w)+q*w
                h = sqrt(w*(1-w))*(1-q)
                p = (a*a+c*c+2*h*h)/(a+c)**2
                assert abs(p-(1+q*q)/(1+q)**2) < 1.e-13
                assert (p >= 0.79) == (rate == 1./m)


if __name__ == '__main__':
    geometry(6, 4)
    geometry(8, 6)
    local_checks()
    influence()
    tiny_mode()
    print('PH316 finite checks passed')
