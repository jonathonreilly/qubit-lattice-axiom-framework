"""PM129. Rational controls on stationary finite laws, no Wilson samples."""
from fractions import Fraction as F
from itertools import product


def kernel(mu, r):
    return [[r * (i == j) + (1-r) * w for j, w in enumerate(mu)]
            for i in range(len(mu))]


def apply(k, h):
    return [sum(a*b for a, b in zip(row, h)) for row in k]


def dot(mu, g, h):
    return sum(w*x*y for w, x, y in zip(mu, g, h))


def variance_test():
    mu = [F(1, 6), F(1, 3), F(1, 2)]
    k = kernel(mu, F(3, 5))
    q = [F(0), F(2, 7), F(6, 7)]
    h = [max(x-F(1, 6), 0) for x in q]
    h2 = dot(mu, h, h)
    r1, r2 = [dot(mu, h, v)/h2 for v in (apply(k, h), apply(k, apply(k, h)))]
    v = w = 0
    for i, j in product(range(3), repeat=2):
        v += mu[i]*k[i][j]*(h[j]-apply(k, h)[i])**2
        typical = [mu[i]*k[i][a]*k[a][j] for a in range(3)]
        center = sum(t*x for t, x in zip(typical, h))/sum(typical)
        w += sum(t*(x-center)**2 for t, x in zip(typical, h))
    assert 0 < w < v == h2*(1-r2)
    assert v != h2*(1-r1)  # Wrong use of one-step correlation.
    levels = sorted(set([0]+q))
    left = right = total = 0
    for lo, hi in zip(levels, levels[1:]):
        f = [int(x > lo) for x in q]
        mass = dot(mu, f, f)
        step = hi**2-lo**2
        total += step*mass
        left += step*(mass-dot(mu, f, apply(k, f)))
    for i, j in product(range(3), repeat=2):
        right += mu[i]*k[i][j]*abs(q[i]**2-q[j]**2)/2
    assert total == dot(mu, q, q)
    assert left == right and right**2 <= total**2-dot(mu, q, apply(k, q))**2


def powers_and_hidden():
    for m in (4, 8, 16, 32):
        p, x, y = F(1, m**2), 1-F(1, m), 1-F(1, m**2)
        mu = [1-p, p]
        d = [0, 1]
        q = apply(kernel(mu, x**m), d)
        h = [max(0, z-F(1, 8)) for z in q]
        assert h[0] == 0 < h[1]
        n2 = dot(mu, h, h)
        for power in (1, 2):
            r = dot(mu, h, apply(kernel(mu, x**power), h))/n2
            assert 1-r == (1-p)*(1-x**power)
            for k in (1, 3):
                rhs = dot(mu, q, apply(kernel(mu, x**(power*m*k)), q))
                assert n2*r**(k*m) <= rhs
        hidden = kernel(mu, y**m)
        observed = kernel(mu, x**m)
        s = list(product(range(2), repeat=2))
        prod = [mu[i]*mu[j] for i, j in s]
        joint = [[observed[i][a]*hidden[j][b] for a, b in s] for i, j in s]
        only = [i for i, j in s]
        union = [max(i, j) for i, j in s]
        def persistence(f):
            return dot(prod, f, apply(joint, f))/dot(prod, f, f)
        assert persistence(union) > persistence(only)
        assert dot(prod, union, only) == p
        if m >= 8:
            assert persistence(union) > F(3, 5) and persistence(only) < F(2, 5)
            assert q[0] < F(1, 8)  # Hidden-only configurations fail the test.


def auxiliary_and_bessel():
    for m in (4, 8, 32):
        p = F(1, m**2)
        error = p/m**2
        weights = [[w*(error if i != j else 1-error) for j in range(2)]
                   for i, w in enumerate((1-p, p))]
        # E Var(original | copy), upper bounding the price with more pins.
        cost = sum(weights[0][j]*weights[1][j]/(weights[0][j]+weights[1][j])
                   for j in range(2))
        assert 0 < m*cost/p < F(1, m)
    # Two Haar S^3 links. Integrate the coordinate polynomial exactly
    # on +/- coordinate axes, matching all first and second moments.
    coords = [(s if d == 0 else 0) for d in range(4) for s in (-1, 1)]
    pair = list(product(coords, repeat=2))
    law = [F(1, len(pair))]*len(pair)
    h = [x+2*y+x*y for x, y in pair]
    proj = 4*sum(dot(law, h, [xy[j] for xy in pair])**2 for j in range(2))
    assert proj == F(5, 4) and dot(law, h, h)-proj == F(1, 16)
    assert 2*proj > dot(law, h, h)
    # Opposite direction fails for a sum of singly conditioned variances.
    assert 2*F(1, 16) > dot(law, [x*y for x, y in pair], [x*y for x, y in pair])


def colors():
    # Enumerate faces on a 4^4 torus, with axis 0 the time direction.
    for y in product(range(4), repeat=4):
        for i, j in product(range(4), repeat=2):
            if i >= j:
                continue
            colors_seen = set()
            for d, shift in ((i, None), (i, j), (j, None), (j, i)):
                x = [(v+(shift == a)) % 4 for a, v in enumerate(y)]
                if d != 0 and x[0] == 0:
                    color = (d, (sum(x[1:])-x[d]) % 2)
                    assert color not in colors_seen
                    colors_seen.add(color)


if __name__ == "__main__":
    variance_test()
    powers_and_hidden()
    colors()
    auxiliary_and_bessel()
    print("PM129 variance, coarea, powers, hidden contamination, six colors, noisy copy, Haar projection OK")
