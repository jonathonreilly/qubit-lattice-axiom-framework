"""Finite rational checks for LT52. No sampling or numerical Wilson input."""
from fractions import Fraction as F
from itertools import product
from math import comb

p = (F(1, 2), F(1, 3), F(1, 6))
I = range(3)
A = (0, 1)
z = F(3, 4)
X = [[z * (i == j) + (1 - z) * p[j] for j in I] for i in I]
C = [[X[i][j] * (i in A and j in A) for j in I] for i in I]


def power(K, n):
    U = [[F(i == j) for j in I] for i in I]
    for _ in range(n):
        U = [[sum(U[i][k] * K[k][j] for k in I) for j in I] for i in I]
    return U


def trace(K):
    return sum(K[i][i] for i in I)


q = 4
T, R = power(X, q), power(C, q)
cycles = F(0)
for i, j, k, l in product(A, repeat=4):
    cycles += X[i][j] * X[j][k] * X[k][l] * X[l][i]
assert trace(R) == cycles == z**q + (z + (1 - z) * sum(p[i] for i in A))**q
assert trace(R) < sum(T[i][i] for i in A) < trace(T)
assert all(R[i][j] <= T[i][j] for i in I for j in I)
conditioned = [[C[i][j] / (sum(C[i]) or 1) for j in I] for i in I]
assert trace(power(conditioned, q)) != cycles
flow = sum(p[i] * X[i][2] for i in A)
assert flow == sum(p[i] * (1 - sum(C[i])) for i in A)
assert flow < 1 - sum(p[i] * sum(C[i]) for i in I)

S = power(X, q // 2)
row_cost = sum(p[i] * X[i][j] * (S[i][k] - S[j][k])**2 / (2 * p[k])
               for i, j, k in product(I, repeat=3))
assert row_cost == trace(T) - trace(power(X, q + 1))
assert row_cost != sum(p[i] * X[i][j] * (S[i][k] - S[j][k])**2 / 2
                       for i, j, k in product(I, repeat=3))
print("total, kept, flow, row energy", trace(T), cycles, flow, row_cost)

# Independent conditional draws, holding the crossed endpoints fixed.
x, v = 0, 2
for b in (1, 3):
    U = power(X, b)
    draws = [(S[x][y] * U[v][d],
              S[x][v] * U[d][y] / (S[x][y] * U[d][v]))
             for y, d in product(I, repeat=2)]
    mean = sum(prob * val for prob, val in draws)
    repeat = sum(prob * val**2 for prob, val in draws)
    fresh = sum(p1 * p2 * a1 * a2 for (p1, a1), (p2, a2)
                in product(draws, repeat=2))
    assert mean == S[x][v] / p[v] == 1 - z**2
    assert fresh == mean**2 < repeat
    print("auxiliary, mean, fresh product, reused product", b, mean, fresh, repeat)

# The Fejer variable for a0=3. Repeated nodes force a large initial slope.
D, N, t = 300, 16, F(1, 36)


def variable(y):
    c = 1 - 2 * y
    expansion = F(2, 9) * (2 * (1 - c) + 2 * (1 - c**2))
    assert expansion == 1 - (1 - F(4, 3) * y)**2
    return expansion


root = variable(t)
coeff = [sum(comb(D + i - 1, i) * comb(N + j - 1, j) / root**j
             for i in range(k + 1) for j in (k - i,)) for k in range(N + 1)]
# Independent polynomial multiplication catches a lost repeated factor.
base = [F(1)] + [F(0)] * N
for a in [F(1)] * D + [1 / root] * N:
    base = [base[0]] + [base[k] - a * base[k - 1] for k in range(1, N + 1)]
assert all(sum(coeff[i] * base[k - i] for i in range(k + 1)) == (k == 0)
           for k in range(N + 1))


def values(y):
    w = variable(y)
    raw = (1 - w)**D * (1 - w / root)**N
    return raw, raw * sum(c * w**i for i, c in enumerate(coeff))


assert values(F(0)) == (1, 1) and values(t) == (0, 0)
raw, flat = values(t / 10)
assert 0 < raw < F(1, 10) < F(999, 1000) < flat < 1
assert all(abs(values(y)[1]) < F(1, 1000)
           for y in (F(1, 9), F(1, 4), F(1, 2), F(1)))
print("flatness without and with correction (rounded)", f"{float(raw):.8f}",
      f"{float(flat):.8f}")
