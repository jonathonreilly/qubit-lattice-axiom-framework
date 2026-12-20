"""Exact half-circle likelihood controls for CR115. Run with Python 3."""
from fractions import Fraction as F
from itertools import product


def power(matrix, k):
    n = len(matrix)
    result = [[F(i == j) for j in range(n)] for i in range(n)]
    for _ in range(k):
        result = [[sum(a*b for a, b in zip(row, col)) for col in zip(*matrix)]
                  for row in result]
    return result


def check():
    # Lazy walk on a three-point path. Self-adjoint in pi, with spectrum in [0,1].
    pi = [F(1, 4), F(1, 2), F(1, 4)]
    r = [[F(1, 2), F(1, 2), F(0)],
         [F(1, 4), F(1, 2), F(1, 4)],
         [F(0), F(1, 2), F(1, 2)]]
    indices = range(3)
    assert all(pi[i]*r[i][j] == pi[j]*r[j][i] for i, j in product(indices, repeat=2))
    for T in (4, 6, 10):
        top = power(r, T)
        Z = sum(top[i][i] for i in indices)
        for a in range(1, T//2 + 1):
            left, right = power(r, a), power(r, T-a)
            P = {(i, j): pi[i]*left[i][j] for i, j in product(indices, repeat=2)}
            Q = {(i, j): left[i][j]*right[j][i]/Z for i, j in P}
            assert sum(P.values()) == sum(Q.values()) == 1
            for i in indices:
                m = sum(P[i, j]**2/Q[i, j] for j in indices if P[i, j])
                assert m <= pi[i]*Z
                if 2*a == T:
                    assert m == pi[i]*Z
            if 2*a < T:
                assert sum(P[x]**2/Q[x] for x in P if P[x]) < Z
            if 2*a == T:
                assert sum(P[x]**2/Q[x] for x in P) == Z > 1
                # The density cannot be replaced by 1, even with unchanged transfer.
                assert any(P[x] > Q[x] for x in P)
    print("CR115: exact reverse moment, strict earlier bound and normalization control pass")


if __name__ == "__main__":
    check()
