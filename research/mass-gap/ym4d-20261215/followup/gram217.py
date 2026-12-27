"""Exact finite diagnostics for PG217. No physical estimates or sampling."""
from fractions import Fraction as F
from math import comb, factorial, prod


def rising(a, j):
    return prod((a + i for i in range(j)), start=F(1))


def direct_haar(k, c, d):
    # x=e0, y=c e0 + d e1. Even coordinate moments follow from
    # independent real Gaussians divided by their common radius.
    total = F(0)
    for i in range(k + 1):
        for j in range(k + 1):
            for h in range(j + 1):
                p, q = i + h, j - h
                if p % 2 or q % 2:
                    continue
                moment = (rising(F(1, 2), p // 2) * rising(F(1, 2), q // 2)
                          / rising(2, (p + q) // 2))
                total += (comb(k, i) * comb(k, j) * comb(j, h)
                          * c**h * d**q * moment)
    return total / 4**k


def profiles():
    alpha, cap = F(3, 2), 9
    coeff = {}
    for k in range(cap + 1):
        scale = rising(alpha, k)**2 * factorial(k)**2 / rising(2 * alpha, 2 * k)
        for j in range(k + 1):
            coeff[k, j] = scale / (rising(alpha, j) * factorial(j) * factorial(k-j)**2)
        for c, d in [(F(-1), F(0)), (F(0), F(1)), (F(3, 5), F(4, 5)), (F(1), F(0))]:
            u = (1 + c) / 2
            assert direct_haar(k, c, d) == sum(coeff[k, j] * u**j for j in range(k+1))

    # Formal coefficients through degree nine in z=2 beta, using
    # the gamma moments and the inverse of the Bessel series.
    inverse = [F(1)]
    for n in range(1, cap + 1):
        inverse.append(-sum(inverse[n-i] / factorial(i)**2 for i in range(1, n+1)))
    for n in range(cap + 1):
        weights = [rising(2*alpha, 2*k) * rising(alpha, n) * inverse[n-k]
                   / (rising(alpha, k)**2 * factorial(k)**2) for k in range(n+1)]
        assert weights[n] == F((n+1)*4**n, factorial(n))
        for j in range(n+1):
            assert sum(coeff[k, j] * weights[k] for k in range(j, n+1)) == (
                F(int(n == j), factorial(j)))
    # Omitting the division by b(R) leaves a spurious linear constant term.
    assert coeff[1, 0] * 8 != 0


def multiply(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def gauge():
    # Single self-loop control, without a spatial potential. For degrees
    # 0 and 1 use unit weights and the signed coordinate axes for Q_1.
    # Vertex conjugation averages (1+z.x)/2 to (1+z_0 x_0)/2.
    affine = [(F(1), F(0), F(1))]
    for z0 in (1, -1, 0, 0, 0, 0, 0, 0):
        affine.append((F(1, 2), F(z0, 2), F(1, 8)))
    # Conjugate the symmetric Gram matrix by sqrt of the weights.
    gram = [[(a*c + b*d/4)*w for c, d, w in affine] for a, b, _ in affine]
    power = gram
    for period in range(1, 9):
        actual = sum(row[i] for i, row in enumerate(power))
        # Direct spherical integration gives 5/4 + x_0 y_0/16.
        assert actual == F(5, 4)**period + F(1, 64)**period
        # Sharing the gauge would retain the other three linear coordinates.
        assert actual != F(5, 4)**period + 4 * F(1, 64)**period
        power = multiply(power, gram)


def projection():
    # Two-state swap symmetry, Perron root 4, charged eigenvalue 2.
    # The common HS normalizer of Y cancels in both calculations.
    m = [[3, 1], [1, 3]]
    y = multiply(m, m)
    shifts = [[F(y[i ^ g][j]) for i in range(2) for j in range(2)] for g in range(2)]
    c = [[sum(v[i] * v[j] for v in shifts)/2 for j in range(4)] for i in range(4)]
    w = sum(z*z for row in c for z in row)
    assert w / 4**8 == 1 + F(1, 2)**8
    independent = sum(((x+y)/2)**2 for x, y in zip(*shifts))**2
    assert independent / 4**8 == 1
    sample = [[F(0)]*4 for _ in range(4)]
    for a in shifts:
        for b in shifts:
            weights = [x*y for x, y in zip(a, b)]
            overlap = sum(weights)
            prob = overlap**2 / (4*w)
            for i in range(4):
                for j in range(4):
                    sample[i][j] += prob * weights[i]/overlap * weights[j]/overlap
    assert sample == [[z*z/w for z in row] for row in c]
    assert sum(map(sum, sample)) == 1


if __name__ == "__main__":
    profiles()
    gauge()
    projection()
    print("PG217 exact finite controls passed")
