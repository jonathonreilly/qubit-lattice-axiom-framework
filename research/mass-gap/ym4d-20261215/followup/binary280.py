"""Small exact pair laws for BC280. Standard library only."""
from fractions import Fraction as F
from itertools import product


def cuts(w, J, cap=8):
    n = len(w)
    assert all(sum(row) == w[i] for i, row in enumerate(J))
    assert all(J[i][j] == J[j][i] > 0 for i in range(n) for j in range(n))
    c = single = F(1)
    for mask in product(range(3), repeat=n):
        a = [i for i in range(n) if mask[i] == 2]
        z = [i for i in range(n) if mask[i] == 0]
        p = sum(w[i] for i in a)
        q = 1 - sum(w[i] for i in z)
        if not 0 < p <= q <= F(1, 2) or (cap and q > cap * p):
            continue
        crossing = sum(J[i][j] for i in a for j in z)
        ratio = crossing / (p * (1 - q))
        c = min(c, ratio)
        if p == q:
            single = min(single, ratio)
    return c, single


def rank_one(w, h, t):
    assert sum(w) == 1 and sum(x * a for x, a in zip(w, h)) == 0
    J = [[x * y * (1 + t * a * b) for y, b in zip(w, h)] for x, a in zip(w, h)]
    return J, t * sum(x * a * a for x, a in zip(w, h))


def test():
    for p in [F(1, 2), F(1, 10**20)]:
        for r in [F(1, 5), 1 - F(1, 10**12)]:
            w = [p, 1 - p]
            J = [[w[i] * (r * (i == j) + (1 - r) * w[j]) for j in range(2)] for i in range(2)]
            assert cuts(w, J) == (1 - r, 1 - r)

    # One event, two independent stationary signs. Compute the return
    # directly from transition probabilities and check the spectral mixture.
    r, s = F(1, 3), F(2, 3)
    previous = F()
    for lag in [1, 2, 4, 8, 16, 32]:
        def both(k):
            cond = (1+r**k)*(1+s**k)/4
            return (cond - F(1, 4))/F(3, 4)
        u = both(lag)
        ratio = both(lag+1)/u
        assert 3*u == r**lag+s**lag+(r*s)**lag
        assert previous < ratio < s and ratio**lag >= u
        previous = ratio
    assert s - previous < F(1, 10**8)

    for n in [4, 6, 8]:
        w = [F(1, n)] * n
        J = [[F() for _ in w] for _ in w]
        for i in range(n - 1):
            J[i][i+1] = J[i+1][i] = F(1, 4*n)
        for i in range(n):
            J[i][i] = w[i] - sum(J[i])
        r = F(1, n*n)
        J = [[(1-r)*v + r/(n*n) for v in row] for row in J]
        c, s = cuts(w, J)
        assert c == r and s == r + (1-r)/n

    L = 128
    p = F(1, L**4)
    b = (1 - p*(1 + L**2))/(L + 1)
    w = [p, b, 1-p-b]
    J, a = rank_one(w, [L, 1, -F(1, L)], 1 - F(1, L))
    c, _ = cuts(w, J)
    bad, _ = cuts(w, J, cap=None)
    assert 1 - c <= 4*a < F(1, 20)
    assert 1 - bad > 4*a

    for n in [2, 4, 6, 8]:
        p = [F(1, 4**i) for i in range(1, n+1)]
        w = [1-sum(p)] + p
        h = [-(1 - F(1, 2**n))/w[0]] + [2**i for i in range(1, n+1)]
        t = F(1, 4 * 2**n)
        J, a = rank_one(w, h, t)
        c, s = cuts(w, J)
        assert n*t <= a <= (n+2)*t
        assert 1-s <= 8*t and 1-c <= 4*(1-s)
        assert c <= 16*(1-a)
        # A lower bound on log(1/(1-c)) from whole dyadic intervals.
        d, x, lo = 1-c, 1-c, F()
        assert d > 0
        while 2*x <= 1:
            x *= 2
            lo += F(1, 2)
        assert d*(1+lo) >= a
    print('Exact crossings verified. Removing the relative mass constraint fails.')


if __name__ == '__main__':
    test()
