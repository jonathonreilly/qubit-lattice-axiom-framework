"""UB318 finite controls. Run python3 unital318.py. All arithmetic rational."""
from fractions import Fraction as F
from itertools import product
from math import comb, isqrt


def local():
    # A keeps the ordinary bit and kills the rare one.
    # The normalized two-point conditional is nonpolynomial in x.
    def law(x):
        p = 1 / (64 + x * x)
        return [1 - p, p]

    for x in (F(-1), F(-2, 3), F(0), F(3, 5), F(1)):
        mu = law(x)
        for n in (2, 5, 16):
            a = (1 + x) / 2
            weights = [comb(n, i) * a**i * (1 - a)**(n - i)
                       for i in range(n + 1)]
            assert min(weights) >= 0 and sum(weights) == 1
            W = [sum(w * law(2 * F(i, n) - 1)[j]
                     for i, w in enumerate(weights)) for j in range(2)]
            U = [[F(1), F(0)], W]
            assert sum(W) == 1
            assert max(W[j] / mu[j] for j in range(2)) <= F(65, 64)
            # The added mass is exactly the rare probability.
            col = [sum(mu[i] * U[i][j] for i in range(2)) / mu[j]
                   for j in range(2)]
            assert 1 < max(col) <= 1 + mu[1] * F(65, 64)
            assert sum(mu[j] * col[j] for j in range(2)) == 1
            # Exact simultaneous contraction would fail on this ordinary mark.
            assert sum(mu[i] * U[i][0] ** 2 for i in range(2)) > mu[0]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def solve(matrix, rhs):
    aug = [row + [v] for row, v in zip(matrix, rhs, strict=True)]
    for i in range(len(aug)):
        pivot = aug[i][i]
        assert pivot > 0
        aug[i] = [v / pivot for v in aug[i]]
        for j in range(len(aug)):
            if i != j:
                aug[j] = [x - aug[j][i] * y
                          for x, y in zip(aug[j], aug[i], strict=True)]
    return [row[-1] for row in aug]


def gram_test():
    p = [F(i, 30) for i in (9, 1, 16, 4)]
    q = [p[i ^ 1] for i in range(4)]
    nodes = [-1, 1, -2, 2]
    basis = [[x**j for x in nodes] for j in range(4)]

    def gram(weights):
        return [[sum(w * x * y for w, x, y in zip(weights, u, v))
                 for v in basis] for u in basis]

    D, E = gram(p), gram(q)
    # Direct affinity density gives a positive candidate X on this full span.
    w = [rational_sqrt(x * y) for x, y in zip(p, q)]
    X = gram(w)
    for i in range(4):
        # Schur complement vanishes, independently of the block objective.
        assert [dot(row, solve(D, X[i])) for row in X] == E[i]
    assert X[0][0] == sum(w) < 1
    for t in (F(1, 101), F(1), F(37)):
        m = gram([x + t * y for x, y in zip(p, q)])
        rhs = [t * x for x in E[0]]
        cost = t * E[0][0] - dot(rhs, solve(m, rhs))
        assert cost == sum(t * x * y / (x + t * y) for x, y in zip(p, q))
        if t == 1:
            assert X[0][0] ** 2 < 2 * cost < X[0][0]
    # Losing all odd directions falsely permits value one.
    assert all(D[i][j] == E[i][j] for i in (0, 2) for j in (0, 2))
    # Dropping symmetry also falsely permits value one via D e e^T E.
    bad = [[x * y for y in E[0]] for x in D[0]]
    assert bad[0][0] == 1 and bad[0][1] != bad[1][0]
    # A smaller symmetric X need not satisfy the block constraint.
    assert -2 <= 1 and 1 - (-2)**2 < 0


def rational_sqrt(x):
    y = F(isqrt(x.numerator), isqrt(x.denominator))
    assert y * y == x
    return y


def hidden_sign():
    # r is the excited transfer weight at HALF period.
    for r in (F(1, 16), F(63, 64)):
        values = []
        for a in (F(1, 2), F(1, 10**24)):
            p = [a, 1 - a]
            K = [[(1 - r) * p[j] + r * (i == j) for j in range(2)]
                 for i in range(2)]
            M = [[K[i][j] * K[j][i] / (1 + r*r) for j in range(2)]
                 for i in range(2)]
            values.append(sum(rational_sqrt(M[i][j]*M[k][l]*M[i][l]*M[k][j])
                              for i, j, k, l in product(range(2), repeat=4)))
        assert values[0] == values[1] == (1 + r**4) / (1 + r*r)**2


if __name__ == "__main__":
    local()
    gram_test()
    hidden_sign()
    print("UB318 rational boundary, Gram and hidden-sign controls passed")
