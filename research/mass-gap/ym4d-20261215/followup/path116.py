"""WP116. Exact small-circle checks, no Wilson sampling. Run with Python 3."""
from fractions import Fraction as F
from itertools import product
from math import prod


def add(table, key, value):
    table[key] = table.get(key, F(0)) + value


def kernel(j, x, y):
    # R has eigenvalues 1, 1/2 and Perron direction (2,1).
    return F((2, 1)[x] * (2, 1)[y], 5) + F(
        (1, -2)[x] * (1, -2)[y], 5 * 2**j)


def check(T, d):
    M = T - d
    Z = F(1) + F(1, 2**T)
    eta = [kernel(T, x, x)/Z for x in range(2)]
    # Enumerate the uncut true circle. The comparison path has endpoint
    # weights sqrt(eta). Check its final factor by matching coefficients
    # for each fixed terminal state separately.
    pairs, triples, paths, tails = {}, {}, {}, {}
    for w in product(range(2), repeat=T):
        p = prod(kernel(1, w[i-1], w[i]) for i in range(T))/Z
        add(paths, w[:M+1], p)
        add(pairs, (w[0], w[1]), p)
        for i in range(1, M):
            add(triples, (T-i, w[i], w[i+1], w[0]), p)
    assert sum(paths.values()) == 1
    for w, p in paths.items():
        forward = prod(kernel(1, x, y) for x, y in zip(w, w[1:]))
        assert p == forward*kernel(d, w[-1], w[0])/Z
        for i in range(M+1):
            add(tails, (w[:i+1], w[-1]), forward)
    for (w, endpoint), mass in tails.items():
        prefix = prod(kernel(1, x, y) for x, y in zip(w, w[1:]))
        assert mass == prefix*kernel(M+1-len(w), w[-1], endpoint)
    for a in range(d+1, T-d+1):
        for x, y, z in product(range(2), repeat=3):
            p = triples[a, x, y, z]
            pxz = sum(triples[a, x, u, z] for u in range(2))
            pxy = pairs[x, y]
            assert p == triples[T-a+1, y, x, z]
            assert p/pxz == kernel(1, x, y)*kernel(a-1, y, z)/kernel(a, x, z)
            assert pxz/eta[x] == kernel(a, x, z)*kernel(T-a, x, z)/kernel(T, x, x)
            # In the two orders of conditional Hellinger integration, the
            # two nonnegative affinity summands have the same square.
            assert pxz**2*(p/pxz)*(pxy/eta[x]) == pxy**2*(p/pxy)*(pxz/eta[x])
    assert eta[0] != F(4, 5)   # The ordinary marginal is not stationary.


if __name__ == "__main__":
    for settings in [(8, 1), (8, 2), (12, 3)]:
        check(*settings)
    assert 2*F(4, 5)**3 > 1   # Strict half-circle margin.
    assert 16**2*2880 < 1000**2
    print("WP116 exact path, reversal, conditional affinity and margin checks pass")
