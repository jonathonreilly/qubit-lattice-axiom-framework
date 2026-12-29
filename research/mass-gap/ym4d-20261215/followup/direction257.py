"""DT257. Rational pin obstruction and direct polynomial check, no Wilson data."""
from fractions import Fraction as F
from itertools import product


def kernel(r, p):
    return [[r * (i == j) + (1-r) * (1-p, p)[j] for j in range(2)]
            for i in range(2)]


def angle(P, b, d):
    joint = [(P[b][a] * P[a][0] * P[0][c] * P[c][d],
              P[b][a] * P[a][1] * P[1][c] * P[c][d])
             for a, c in product(range(2), repeat=2)]
    total = sum(x+y for x, y in joint)
    mass = sum(y for x, y in joint) / total
    v = sum((x+y)*(y/(x+y)-mass)**2 for x, y in joint) / total
    return v/(mass*(1-mass))


def binary():
    P = kernel(F(1, 10), F(3, 1000))
    table = {(b, d): angle(P, b, d) for b, d in product(range(2), repeat=2)}
    assert table[1, 1] > F(54, 100)
    def payment(x, u, v):
        m = [P[u][d]*P[d][v] for d in range(2)]
        return sum(m[d]/(F(174, 100)-table[x, d]) for d in range(2)) / sum(m)
    single = max(payment(*pins) for pins in product(range(2), repeat=3))
    p = P[1][1]**2 / (P[1][1]**2 + P[1][0]*P[0][1])
    assert p == F(1054729, 1297000)
    fail = (1-(1-p)**2)/(F(7, 4)-F(54, 100)) + (1-p)**2/F(7, 4)
    assert single < F(4, 5) < F(817, 1000) < fail
    for r in [F(1, 4), F(9999, 10000)]:
        Ps = kernel(r, F(1, 2))
        for b, d in table:
            assert angle(Ps, b, d) == 2*r**2/(1+r**2)**2
    print("scalar one-copy upper and two-copy lower", float(single), float(fail))


def direct(r, p, b, e, q, erase=True):
    import sympy as sy
    M = kernel(r, p)
    pts = list(product(range(2), repeat=4))
    def mass(x):
        a = (b,)+x+(e,)
        return sy.prod(M[i][j] for i, j in zip(a, a[1:]))
    w = [mass(x) for x in pts]
    W = sy.diag(*w)
    def proj(i):
        def entry(a, b):
            x, y = pts[a], pts[b]
            z = x[:i]+(1-x[i],)+x[i+1:]
            return w[b]/(w[a]+mass(z)) if y in (x, z) else 0
        return sy.Matrix(16, 16, entry)
    A, Q, C, E = [proj(i) for i in range(4)]
    I = sy.eye(16)
    S = sy.Rational(5, 4)
    U = A*C*Q*A*C
    K = (I-Q)*U
    # Indicators of the four possibilities for rows two and four.
    G = sy.Matrix(16, 4, lambda a, b: int(2*pts[a][1]+pts[a][3] == b))
    X = E*K if erase else K
    cost = G.T*(q*W*U*(I-U)*((q+S)*I-U)-S*X.T*W*X)*G
    # Modulo functions of the right pin this is two dimensional.
    assert cost.is_symmetric() and cost[:, 0] == -cost[:, 2] and cost[:, 1] == -cost[:, 3]
    Z = cost[:2, :2]
    return min(Z[0, 0], Z[1, 1], Z.det()) >= 0


if __name__ == "__main__":
    binary()
    for b, e in product(range(2), repeat=2):
        assert direct(F(1, 10), F(3, 1000), b, e, F(49, 100))
        assert not direct(F(9999, 10000), F(1, 2), b, e, F(49, 100))
        if b == 1:
            assert not direct(F(1, 10), F(3, 1000), b, e, F(49, 100), erase=False)
    print("polynomial, slow sign and missing-pin controls passed")
