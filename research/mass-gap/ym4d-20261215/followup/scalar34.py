"""Finite failure tests for AN34. Python standard library, no trajectory data."""
from fractions import Fraction as F
from itertools import product
from math import exp


def angular():
    # K=exp(cos(theta)-1). Differentiate the multiplier of K as a
    # polynomial in c=cos(theta), s=sin(theta), testing the actual kernel.
    a = {(0, 0): 1}
    for order in range(1, 7):
        b = {}
        for (i, j), v in a.items():
            for u, w, z in ((i - 1, j + 1, -i), (i + 1, j - 1, j),
                            (i, j + 1, -1)):
                if z:
                    b[u, w] = b.get((u, w), 0) + z * v
        a = b
        if order in (2, 6):
            j = order // 2
            # Taylor series exp(-x^2/2+x^4/24-x^6/720+...) at 0.
            diag = -sum(v for (_, k), v in a.items() if k == 0)
            assert diag == {2: 1, 6: 31}[order]
            assert a[0, order] == 1  # mixed coefficient gets minus sign
            off = -sum(v for (k, _), v in a.items() if k == 0) * exp(-1)
            # Two sites at angles 0, pi/2, speeds 1 and 3. The mixed
            # Gram is conjugated by diag(1, 3**j).
            assert 3**(2*j) * (diag**2 - off**2) > 0
            assert diag + 3**(2*j) * diag + 2 * 3**j * off > 0
    # Dropping every lower-order term leaves a negative sum against
    # the rank-one all-ones return. For the unequal speeds, S^2 > A B
    # on the off-diagonal, so dropping the path difference also fails.
    assert -2 * 3**3 * exp(-1) < 0 and (1 + 3)**2 > 4 * 1 * 3
    print('angular orders 2,6: Gram positive; leading-only and missing difference fail')


def lag():
    # Exact enumeration on a positive symmetric two-state circle.
    P, m = 8, 3
    kernel = ((3, 1), (1, 3))
    weights = (3, -2, 5)
    K = [0] * (2*m)
    mixed = 0
    for path in product(range(2), repeat=P):
        Z, row = 1, []
        for x, y in zip(path, path[1:] + path[:1]):
            Z *= kernel[x][y]
            row.append(x - y)
        for l in range(2*m):
            K[l] += Z * row[0] * row[l]
        mixed += Z * sum(u * v for u, v in zip(weights, row))**2
    assert K[0] > 0 and max(K[1:]) < 0
    # Diagonalizing the kernel gives eigenvalues 4 and 2. An odd
    # insertion interchanges those eigenvectors with opposite signs.
    for l in range(1, 2*m):
        assert K[l] == -(4**(P-l-1)*2**(l-1) + 2**(P-l-1)*4**(l-1))
    assert -sum(K[1:m]) <= K[0]
    naive = K[0] * sum(u*u for u in weights)
    assert naive < mixed <= 3*naive
    print('circle lag signs and differing rows: diagonal-only bound fails, factor 3 holds')


def powers():
    t = F(11, 9)
    u, v, R = F(36, 100), F(44, 100), F(52, 100)
    alpha = min(3*u/2, 1-t*u, 1-u/2)
    assert t*v < alpha
    theta = (F(1, 4) - F(1, 100)) / (F(1, 2) - F(1, 100))
    improved = min(theta + (1-theta)*(1-3*v/2), 3*v/2, 1-v/2)
    assert improved == F(66, 100)
    assert (t + F(2, 9))*R < 1-F(1, 20)
    loss = min(improved - R*t, 2*R - 1, F(1, 25*4),
               1-F(8, 25), F(1, 2)-F(6, 25))
    assert loss == F(1, 100) and alpha - R*t < 0
    assert min(F(1, 4), F(1, 2)) - F(1, 2) < 0  # no row gain
    print('inner rates', alpha, improved, 'coefficient slack before logs', loss)


def spike():
    # Write symbolic n^(-1/100) powers by choosing n=m^100.
    for m in (2, 3, 7):
        n = m**100
        r = 1 - F(1, n**4)
        c = n**3 * F(1, m**401)  # n^3 * b0^2
        mass = c*(1+r)**2/4
        assert F(1, 2*m) < n*mass < F(1, m)
        assert mass/(1-r) > F(n**3, 2*m)
        # Eigenvalue curvature of a sign tilt at zero from
        # a*cosh(h) + sqrt((1-a)^2 + a^2*sinh(h)^2).
        a = (1+r)/2
        curvature = c*(a+a*a/(1-a))
        assert curvature == c*(1+r)/2 + 2*mass/(1-r)
        assert curvature != c*(1+r)/2 + 2*c/(1-r)
    print('analytic sign spike: capped weight decays, uncapped inverse diverges')


if __name__ == '__main__':
    angular()
    lag()
    powers()
    spike()
