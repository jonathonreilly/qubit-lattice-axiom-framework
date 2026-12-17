"""Conditional supply and spectral controls for DG45."""
from fractions import Fraction as F
from itertools import product, permutations
from math import comb, prod


def weak(d, k):
    if k == 1:
        yield (d,)
        return
    for q in range(d+1):
        for tail in weak(d-q, k-1):
            yield (q,) + tail


def test():
    k, d, c = 3, (5, 7), (1, 2)
    rows = [tuple(min(x//c[0], y//c[1]) for x, y in zip(*pair))
            for pair in product(*(weak(v, k) for v in d))]
    def tail(h):
        return prod(F(comb(i-j*h+k-1, k-1), comb(i+k-1, k-1))
                    if i >= j*h else 0 for i, j in zip(d, c))
    for hs in product(range(5), repeat=k):
        observed = F(sum(all(v >= h for v, h in zip(row, hs))
                         for row in rows), len(rows))
        assert observed == tail(sum(hs)) <= prod(tail(h) for h in hs)
    z = F(2, 3)
    single = sum(z**(1+row[0]) for row in rows)/len(rows)
    pair = sum(z**(2+row[0]+row[1]) for row in rows)/len(rows)
    assert pair < single**2
    print("fixed-total slots", len(rows), "distinct covariance", pair-single**2)
    for D in range(1, 21):
        mu = F(1, 1) / ((1+F(1, D))**2-1)
        assert mu == F(D*D, 1+2*D) < F(D, 2)
        assert z**(1+D) < z/(1+D*(1-z))
        for r in (F(1), F(1, 4), F(999, 1000)):
            q = r/(1+mu*(1-r))
            assert r/(1+mu) <= q <= r
            assert 0 <= 1-q <= (1+mu)*(1-r)
    for p in permutations(range(k)):
        assert tuple(1 for _ in p) == (1,)*k
        assert [int(j == p[i]) for i in range(k) for j in range(k)].count(1) == k
        assert [sum(int(j == p[i]) for j in range(k)) for i in range(k)] == [1]*k
    assert [sum(int(i == 0 == j) for j in range(k)) for i in range(k)] != [1]*k
    # Every linear combination has equal row sums. A matrix unit does not.
    assert len({sum(int(i == 0 == j) for j in range(k)) for i in range(k)}) == 2
    print("budget, common reuse, product, resolvent and span controls OK")


if __name__ == "__main__":
    test()
