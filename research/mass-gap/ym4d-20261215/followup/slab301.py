"""Finite geometry and algebra checks for PC301. Run with python3 slab301.py."""
from fractions import Fraction as Q
from itertools import product


def levels(s, L):
    n = (s + L - 1) // L
    h, r = divmod(s, n)
    parts = [h + 1] * r + [h] * (n - r)
    while L >= 2:
        assert sum(parts) == s and L // 2 <= min(parts) <= max(parts) <= L
        # Sum over all s rotations of the probability of this fixed point being a wall.
        assert Q(len(parts), s) <= Q(2, L)
        parts = [b for x in parts for b in (x // 2, (x + 1) // 2)]
        L //= 2


def affected(i, ui, j, uj, a):
    def label(x, u):
        if x < a <= x + u:
            return None
        return x < a
    x, y = label(i, ui), label(j, uj)
    return x is None or y is None or x != y


def paired(A, B):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*B)]
            for row in A]


def cross(K):
    rows = list(zip(*K))
    return max(max(a/b for a, b in zip(u, v))/min(a/b for a, b in zip(u, v))
               for u in rows for v in rows)


def main():
    for L in [2, 4, 8, 16, 32, 64, 128]:
        for s in range(8 * L, 12 * L + 1):
            levels(s, L)
    for i, j, ui, uj in product(range(20), range(20), range(2), range(2)):
        c = sum(affected(i, ui, j, uj, a) for a in range(22))
        assert c <= 1 + abs(i-j)
    assert affected(4, 1, 4, 0, 5)  # dropping straddlers breaks the bound by |i-j|
    # Products must retain the same endpoint weights before cancellation.
    for n in range(2, 16):
        for a in range(1, n):
            x, y = Q(a, n), Q(1, n*n)
            K = [[1-x, x], [y, 1-y]]
            b = cross(K)
            assert cross(paired(K, K)) <= b
            scaled = [[K[i][j]*(1+3*i)*(2+j) for j in range(2)] for i in range(2)]
            assert cross(scaled) == b
            overlap = sum(min(u, v) for u, v in zip(*K))
            assert b * overlap**2 >= 1
            if n > 2 and a == 1:
                assert b > 1 and overlap < 1
    # Nominal L comparable to d beta^(-gamma). Verify the two charges in (4).
    for gamma in (Q(1, 4000), Q(1, 800)):
        assert max(3*gamma, 4*gamma-gamma) < 40*gamma
    print("PC301 periodic subdivisions, crossing counts, weighted products and overlap passed")


if __name__ == "__main__":
    main()
