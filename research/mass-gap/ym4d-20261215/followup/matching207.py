"""Small exact controls for matching207.md, standard library only.

The controls use finite analogues. They do not verify the Wilson inputs,
convergence, or any statement about a measured trajectory.
"""
from fractions import Fraction as F
from itertools import product
from math import factorial


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def multiply(a, b):
    return [[dot(row, col) for col in zip(*b)] for row in a]


def inverse(a):
    n = len(a)
    b = [[F(c) for c in row] + [F(i == j) for j in range(n)]
         for i, row in enumerate(a)]
    for i in range(n):
        k = next(j for j in range(i, n) if b[j][i])
        b[i], b[k] = b[k], b[i]
        b[i] = [x / b[i][i] for x in b[i]]
        for j in range(n):
            if j != i:
                b[j] = [x - b[j][i] * y for x, y in zip(b[j], b[i])]
    return [row[n:] for row in b]


def temporal_kernel():
    # Spatial lattice symbol 1/2, hence root 1/2. Solve a tridiagonal
    # precision with both infinite tails eliminated by Schur complements.
    r = F(1, 2)
    size = 15
    a = [[F(5, 2) - (r if i in (0, size - 1) else 0) if i == j
          else -int(abs(i - j) == 1) for j in range(size)]
         for i in range(size)]
    c = inverse(a)
    for i, j in product(range(size), repeat=2):
        assert c[i][j] == r ** abs(i - j) / (1 / r - r)
    # Reflecting the initial vertex t=3 through zero reverses the time edge.
    # Its new initial vertex is the reflection of its other endpoint.
    reflected = tuple(-x for x in (3, 4))
    orientation = reflected[1] - reflected[0]
    val = orientation * c[min(reflected) + 6][2 + 6]
    assert val == -r ** (3 + 1 + 2) / (1 / r - r)
    assert val != -r ** (3 + 2) / (1 / r - r)
    assert val != r ** (3 + 1 + 2) / (1 / r - r)


def wick_coefficients(n):
    # Probabilists' Hermites by the generating exponential.
    return {n - 2 * k: F((-1) ** k * factorial(n),
                            2 ** k * factorial(k) * factorial(n - 2 * k))
            for k in range(n // 2 + 1)}


def wick_and_rotation():
    for n in range(1, 10):
        p = wick_coefficients(n - 1)
        out = {}
        for k, v in p.items():
            out[k + 1] = out.get(k + 1, 0) + v
            if k:
                out[k - 1] = out.get(k - 1, 0) - k * v
        assert out == wick_coefficients(n)
        if n > 1:
            assert {k + 1: v for k, v in p.items()} != out
    # Exact Gaussian rotation in whitened coordinates.
    # Centering and Wick pairing give 2*||sym J||_HS^2 directly.
    for a, b in [(9, -9), (9, -8), (3, 3)]:
        j = [[0, a], [b, 0]]
        j2 = multiply(j, j)
        cost = sum(x * x for row in j for x in row)
        divergence = cost + sum(j2[i][i] for i in range(2))
        assert divergence == (a + b) ** 2
        if a == -b:
            assert cost > 0 and divergence == 0


def compressed_trace():
    # Rotate leading and trailing modes and test (6) on the orthogonal
    # direction. The leading-coordinate approximation error is essential.
    lambdas = [F(1), F(7, 8), F(2, 5), F(1, 9)]
    for a, b in [(F(3, 5), F(4, 5)), (F(12, 13), F(5, 13))]:
        projected_trace = lambdas[0] + a*a*lambdas[1] + b*b*lambdas[2]
        v = [0, -b, a, 0]
        rayleigh = dot(lambdas, [x*x for x in v])
        assert rayleigh == sum(lambdas[:3]) - projected_trace
        assert rayleigh > lambdas[2]


def hidden_and_tiny():
    # A reversible refresh of a rare bit. The joint law converges to
    # product in variation while the normalized rare event survives.
    p = F(1, 2**80)
    pi = [1-p, p]
    for rho in (F(1, 3), 1 - F(1, 2**20), F(1)):
        joint = [[pi[i] * (rho * (i == j) + (1-rho) * pi[j])
                  for j in range(2)] for i in range(2)]
        tv = sum(abs(joint[i][j]-pi[i]*pi[j])
                 for i, j in product(range(2), repeat=2)) / 2
        assert tv < 2*p
        f = [-p, 1-p]
        form = sum(f[i]*joint[i][j]*f[j]
                   for i, j in product(range(2), repeat=2))
        assert form / dot(pi, [x*x for x in f]) == rho
        assert joint[1][1] / p >= rho
    # At each fixed time a tiny overlap can escape, while a genuinely
    # independent hidden mode survives as an orthogonal raw unit.
    overlap = F(1, 2**100)
    fast = F(1, 2)
    slow = F(3, 4)
    assert overlap * slow < fast
    assert overlap * slow**200 > fast**200
    # A gapless tower has no common geometric bound even after truncating
    # the amplitudes, by choosing one ratio above the proposed bound.
    for k in range(2, 10):
        cap = 1 - F(1, 2**k)
        rate = 1 - F(1, 2**(k+1))
        assert rate > cap and rate < 1
        assert overlap * rate**(200 * 2**k) > cap**(200 * 2**k)


if __name__ == "__main__":
    temporal_kernel()
    wick_and_rotation()
    compressed_trace()
    hidden_and_tiny()
    print("Exact shell, Wick, rotation, trace, rare-bit and overlap controls passed.")
