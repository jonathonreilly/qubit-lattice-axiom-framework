"""Exact finite diagnostics for MC97c. Run with Python 3."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product


def multiply(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(row, col))
                       for col in zip(*b)) for row in a)


def power(a, k):
    out = ((1, 0), (0, 1))
    for _ in range(k):
        out = multiply(out, a)
    return out


def trace(a):
    return a[0][0] + a[1][1]


def alternating():
    # T = diag(1,1/16), p = 8. Four positive powers of each pad exponent
    # are integral for even n. The right pad first produces K* K.
    k = ((1, 0), (2, 1))
    kt = tuple(zip(*k))
    p, n, w = 8, 30, 3
    d = Q(n, p) - w
    assert (4*d).denominator == 1
    pad = ((1, 0), (0, Q(1, 2)**int(4*d)))
    rest = power(pad, p)
    pair = multiply(kt, k)
    lhs = trace(power(multiply(pad, multiply(pair, pad)), p//2))
    rhs = trace(multiply(power(pair, p//2), rest))
    wrong = trace(multiply(power(multiply(k, kt), p//2), rest))
    assert wrong < lhs <= rhs
    print("right-pad alternating estimate and reversed-word control", wrong, lhs, rhs)


def cells():
    seen = bad = 0
    for r, w in product((1, 2, 4, 8), (3, 4, 7)):
        p = 4*r
        for extra in (0, 2, p-2):
            n = p*(193*w+1)+extra
            b = n//p
            pad = Q(n, p)-w
            grid = [j*16*w for j in range(-(b//(64*w)), b//(64*w)+1)]
            assert 4*b*r <= n
            cost = 0
            for x, y in product(grid, repeat=2):
                d = abs(x-y)
                if d:
                    assert 3*Q(d, 4)-w > 0
                    bad += int(3*Q(d, 4)-w-2*pad < 0)
                    assert w+Q(d, 8) <= Q(d, 4)
                    cost += Q(8*w, d)**2
                else:
                    cost += 1
                # Minimum gap even allowing both parity roundings and full disks.
                assert 4*b-2*(max(abs(x), abs(y))+Q(b, 8)+1)-w-2*pad > 0
                seen += 1
            assert cost <= 2*len(grid)  # sum 1/j^2 <= 2 by integral comparison
    assert bad > 0
    print("grid pairs, gaps lost putting both pads inside", seen, bad)


def column():
    # Nonnegative Cauchy covariance on two rows, with distinct axial sites.
    points = [(j, t) for j in range(6) for t in (-1, 1)]
    def cov(i, j):
        x, y = points[i]
        u, v = points[j]
        return Q(1, 1+(x-u)**2+(y-v)**2)

    @lru_cache(None)
    def wick(ids):
        if not ids:
            return 1
        return sum(cov(ids[0], ids[k])*wick(ids[1:k]+ids[k+1:])
                   for k in range(1, len(ids)))

    ids = tuple(range(len(points)))
    row = max(sum(cov(i,j) for j in ids if i != j) for i in ids)
    assert 0 < wick(ids) <= row**(len(ids)//2)
    # Deleting all off-axis pairings drops strict positive terms.
    assert wick(ids) > cov(0,1)**(len(ids)//2)
    print("Wick sum and row bound", wick(ids), row**(len(ids)//2))


def order():
    def rate(k, j):
        return Q(1,j) if j <= k else Q(j)
    for k in range(7):
        # Compare decay exponents only. Smaller exponent means larger eigenvalue.
        assert all(rate(k+1, j)/2**(k+1) <= rate(k,j)/2**k for j in range(1,10))
    assert rate(4,4)/16 < rate(3,4)/8
    print("first four excited rates in limit", [str(rate(4,j)) for j in range(1,5)])


if __name__ == "__main__":
    alternating()
    cells()
    column()
    order()
