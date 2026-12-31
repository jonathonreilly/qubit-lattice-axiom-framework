"""Exact finite checks for VA316. No Wilson upper bound or asymptotic replay."""
from fractions import Fraction as Q
from itertools import product


def roots():
    # h = H*pi. Entries give Im(V*zeta)/pi, Re(V*zeta)/h and multiplicity.
    H = 64
    indices = range(-3 * H, 3 * H + 1)
    single = [(Q(2 * k + 1, 2), 0, 1) for k in indices]  # M=cosh
    double = [(2 * k + 1, 0, 2) for k in indices]  # M=(1+cosh)/2
    shifted = [(2 * k + 1, x, 1) for k in indices for x in (-3, 3)]
    # Last law has disagreement probability 1/(1+cosh(3h)).
    def count(rows):
        return sum(m for y, x, m in rows if H**2 < y*y + (H*x)**2 < (2*H)**2)

    assert count(single) == count(double) == 2 * H
    assert count(shifted) == 0
    assert count([(y, x, 1) for y, x, _ in double]) != 2 * H
    # Reference integral multiplied by pi, integrating u^3(1-u)^3 twice.
    exact = 2 * sum(Q(c, 4 + i) for i, c in enumerate([1, -3, 3, -1]))
    assert exact == Q(1, 70)
    for rows in (single, double):
        weighted = Q(0)
        for y, _, k in rows:
            u = abs(Q(y) / H) - 1
            if 0 < u < 1:
                weighted += k * (u * (1 - u))**3 / H
        assert abs(weighted - exact) < Q(1, 10**6)
    print("annulus multiplicity, smooth weight and displaced roots passed")


def cayley():
    for j, k in product(range(1, 17), range(-16, 17)):
        x, y = Q(j, 4), Q(k, 4)
        d2 = (1 + x)**2 + y*y
        w2 = ((1 - x)**2 + y*y) / d2
        assert 0 <= w2 < 1 and 1 - w2 == 4*x/d2
        if x*x + y*y <= 16:
            assert (1 - w2)/2 >= 2*x/25
    print("Cayley weight and first moment factors passed")


def overlap():
    def moments(p, f):
        m = sum(x*y for x, y in zip(p, f))
        return m, sum(x*(y-m)**2 for x, y in zip(p, f))

    rows = [(Q(i, 6), Q(j, 6), Q(6-i-j, 6))
            for i in range(7) for j in range(7-i)]
    prior = Q(1, 10**8)
    fails_without_overlap = False
    for p, q in product(rows, repeat=2):
        common = sum(min(x, y) for x, y in zip(p, q))
        mask = [((x-y)/(x+y) if x+y else Q(0)) for x, y in zip(p, q)]
        tri = sum((x-y)*z for x, y, z in zip(p, q, mask))
        mean, var = moments([(x+y)/2 for x, y in zip(p, q)], mask)
        assert mean == 0 and 2*var == tri
        assert moments(p, mask)[0] - moments(q, mask)[0] == tri
        for f in ((0, 1, 17), (10**7, 1, -1)):
            u, a = moments(p, f)
            v, b = moments(q, f)
            assert common*(u-v)**2 <= 2*(a+b)
            between = prior*(1-prior)*(u-v)**2
            within = prior*a + (1-prior)*b
            assert common*between <= 2*within
            if between > 2*within and 0 < common < 1:
                fails_without_overlap = True
    assert fails_without_overlap
    print("pair overlap, triangular discrimination, rare prior and missing-overlap control passed")


def bridge():
    for p, rho in product((Q(1, 2), Q(1, 97)), (Q(1, 4), Q(999, 1000))):
        pi = (1-p, p)
        def step(x, y):
            return rho*(x == y) + (1-rho)*pi[y]

        def ratio(x, y, n):
            return 1 + rho**n * ((x == y)/pi[y] - 1)

        for a, b in product(range(2), repeat=2):
            paths = {}
            for path in product(range(2), repeat=7):
                weight = Q(1)
                for x, y in zip((a,) + path, path + (b,)):
                    weight *= step(x, y)
                inner = path[1:6]
                paths[inner] = paths.get(inner, 0) + weight
            den = sum(paths.values())
            assert den == pi[b] * ratio(a, b, 8)
            for inside, weight in paths.items():
                stationary = pi[inside[0]]
                for x, y in zip(inside, inside[1:]):
                    stationary *= step(x, y)
                assert weight / den / stationary == (
                    ratio(a, inside[0], 2)*ratio(inside[-1], b, 2)/ratio(a, b, 8))
    # A fixed short comparison barely sees this bit. A normalized late wait does.
    fast, slow, e2 = Q(1, 2), Q(9999, 10000), Q(1, 10**24)
    def signal(n):
        return (1-e2)*fast**n + e2*slow**n

    assert signal(1) < Q(51, 100)
    assert signal(201)/signal(200) > Q(999, 1000)
    print("reset bridge, hidden sign and late-wait controls passed")


if __name__ == "__main__":
    roots()
    cayley()
    overlap()
    bridge()
