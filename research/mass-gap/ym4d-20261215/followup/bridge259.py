"""OB259 finite geometry and transfer controls, with no Monte Carlo."""
from fractions import Fraction as Q
from math import cos, sin, fsum
from itertools import product


def allocation():
    for k in range(2, 100):
        budgets = [Q(0)] * (k-1)
        for a in range(k):
            fwd = Q(k-1-a, k-1)
            back = Q(a, k-1)
            assert fwd + back == 1
            if a < k-1:
                budgets[a] += fwd
            if a:
                budgets[a-1] += back
        assert set(budgets) == {Q(k, k-1)}
        assert sum(budgets) > len(budgets)


def tree(s):
    reached = {(0, 0, 0)}
    for axis in range(3):
        for prefix in product(range(s), repeat=axis):
            base = prefix + (0,)*(3-axis)
            assert base in reached
            for j in range(1, s):
                vertex = prefix + (j,) + (0,)*(2-axis)
                assert vertex not in reached
                reached.add(vertex)
    assert len(reached) == s**3


def squared(x):
    return x.real**2 + x.imag**2


def cost(path):
    return fsum(squared(y-x) for x, y in zip(path, path[1:]))/2


def line(L):
    theta = 0.25
    ideal = [complex(cos(theta*i/L), sin(theta*i/L)) for i in range(L+1)]
    field = ideal.copy()
    for i in range(1, L):
        field[i] *= complex(cos(i), sin(i))
    diff = [a-b for a, b in zip(field, ideal)]
    excess = cost(field) - cost(ideal)
    correction = (1-cos(theta/L))*fsum(map(squared, diff))
    assert abs(excess-cost(diff)+correction) < 1e-10
    assert (1-theta**2)*cost(diff) < excess < cost(diff)


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def power(a, n):
    out = [[int(i == j) for j in range(len(a))] for i in range(len(a))]
    while n:
        if n % 2:
            out = mul(out, a)
        a = mul(a, a)
        n //= 2
    return out


def pin(m):
    # Rational surrogate epsilon=2^-m, a=m/(m+1). Edge still tends to one.
    e = Q(1, 2**m)
    a, b, p = Q(m, m+1), e**3, 3
    W = [[1,b,b,b], [b,a,b,e], [b,b,a,e], [b,e,e,8*e**2]]
    K = power(W, m)
    # N=10. Joint at levels 5 and 6.
    A = power(K, 5)
    Z = power(K, 11)[p][p]
    agree = sum(A[p][i]*K[i][i]*A[i][p] for i in [1, 2])/Z
    direct = 2*e**2 * a**(11*m-2) / Z
    assert direct <= agree < 1
    # Changing to ordinary zero pins loses the effect.
    ordinary = sum(A[0][i]*K[i][i]*A[i][0] for i in [1, 2])/power(K, 11)[0][0]
    assert ordinary < Q(1, 100)
    return agree


if __name__ == "__main__":
    allocation()
    for s in range(4, 15):
        tree(s)
        line(9*s)
    assert pin(8) < pin(12) < pin(16)
    assert pin(16) > Q(999, 1000)
    print("OB259 allocation, tree, line identity and pinned transfer controls passed")
