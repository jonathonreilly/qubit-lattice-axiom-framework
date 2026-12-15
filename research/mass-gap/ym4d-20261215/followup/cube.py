"""Exact controls for the layer tests in cube.md. Python standard library only."""
from fractions import Fraction as F
from functools import lru_cache

GRID = 10**18
N = 128
BETA = 256
ONE = (F(1), F(1))


def lo(x):
    return F((x * GRID) // 1, GRID)


def hi(x):
    return -lo(-x)


def mul(x, y):
    return x[0] * y[0], x[1] * y[1]


def div(x, y):
    assert y[0] > 0
    return x[0] / y[1], x[1] / y[0]


def power(x, n):
    return x[0] ** n, x[1] ** n


@lru_cache(None)
def bessel(z):
    """Enclose u_k(z) = I_k(z)/I_1(z) for 1 <= k <= N."""
    lower, upper = F(0), F(1)  # R_1024
    ratios = {}
    for j in range(1023, 0, -1):
        c = F(2 * (j + 1), z)
        lower, upper = lo(1 / (c + upper)), hi(1 / (c + lower))
        if j < N:
            ratios[j] = lower, upper
    u = [None, ONE]
    for j in range(1, N):
        l, h = mul(u[-1], ratios[j])
        u.append((lo(l), hi(h)))
    return u


@lru_cache(None)
def block(z, k):
    return power(mul(bessel(z)[k], power(bessel(BETA)[k], 3)), 16)


@lru_cache(None)
def circle(a, b, na, nb):
    assert 0 < a <= BETA and 0 < b <= BETA and na + nb >= 2
    l, h = F(0), F(0)
    for k in range(1, N + 1):
        x, y = mul(power(block(a, k), na), power(block(b, k), nb))
        l += lo(x)
        h += hi(y)
    tail = 129 * bessel(BETA)[N][1] ** 32
    return l, h + hi(tail)


def ratio(a, b, alternate):
    def z(i, j):
        return circle(a, b, i, j)
    if alternate:
        return div(mul(z(1, 1), z(3, 3)), power(z(2, 2), 2))
    return div(mul(z(1, 1), z(2, 2)), mul(z(2, 1), z(1, 2)))


def corner_test(a, A, b, B, alternate, low, high):
    def r(x, y):
        return ratio(x, y, alternate)
    l, h = div(mul(r(a, b), r(A, B)), mul(r(a, B), r(A, b)))
    assert F(low, 1000) < l <= h < F(high, 1000)
    print("alternating" if alternate else "P5 R", (a, A, b, B),
          "cross ratio times 1000 strictly between", low, "and", high)


def kernel_test():
    """The longer arc uses matrix composition. Squared affinity avoids radicals."""
    k = ((3, 1), (1, 2))
    idx = range(2)
    pairs = [(i, j) for i in idx for j in idx]

    def inner(a, b):
        return sum(a[i][j] * b[i][j] for i, j in pairs)

    k2 = [[sum(k[i][t] * k[t][j] for t in idx) for j in idx] for i in idx]
    z2, z3, z4 = inner(k, k), inner(k, k2), inner(k2, k2)
    assert (z2, z3, z4) == (15, 50, 175)
    swap = sum(k[i][j] * k[s][t] * k[i][t] * k[s][j]
               for i, j in pairs for s, t in pairs)
    assert F(swap, z2 ** 2) == F(7, 9)
    wrong = [[x ** 2 for x in row] for row in k]
    actual = F(z3 ** 2, z2 * z4)
    assert actual == F(20, 21) != F(inner(k, wrong) ** 2, z2 * inner(wrong, wrong))
    print("Kernel identities pass. Entrywise-square control fails as intended.")


def label_test():
    """A nontrivial partition capturing two slow modes exactly, with D > 0."""
    # K is [[3,1],[1,2]] tensor the two-by-two matrix of ones.
    idx = range(4)
    k = [[((3, 1), (1, 2))[i // 2][j // 2] for j in idx] for i in idx]
    k2 = [[sum(k[i][l] * k[l][j] for l in idx) for j in idx] for i in idx]
    z2 = sum(k2[i][i] for i in idx)
    z3 = sum(k[i][j] * k2[j][i] for i in idx for j in idx)
    z4 = sum(k2[i][j] ** 2 for i in idx for j in idx)

    def loss(labels):
        answer = F(1)
        for block in labels:
            z2a = sum(k2[i][i] for i in block)
            z4aa = sum(k2[i][j] ** 2 for i in block for j in block)
            answer -= F(z4aa, z2 * z2a)
        return answer

    assert z3 ** 2 < z2 * z4
    assert loss([[0, 1], [2, 3]]) == 0
    assert loss([[0, 2], [1, 3]]) == loss([idx]) == F(2, 9)
    print("Relevant label gives zero loss. Irrelevant label retains 2/9.")


if __name__ == "__main__":
    kernel_test()
    label_test()
    corner_test(8, 32, 128, 256, False, 997, 998)
    corner_test(128, 256, 128, 256, False, 1001, 1002)
    corner_test(8, 32, 128, 256, True, 1003, 1005)
    corner_test(128, 256, 128, 256, True, 999, 1000)
