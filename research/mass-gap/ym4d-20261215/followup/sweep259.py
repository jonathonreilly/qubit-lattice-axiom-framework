"""SW259. Exact scalar, kernel and finite-ring controls. No Wilson simulation."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product


def F(x):
    return 1 + x * (1 - x) ** 2 / (1 + x * x) ** 2


def scalar_tests():
    assert F(Q(4, 25)) == 1 + Q(44100, 410881)
    assert F(Q(4, 25)) > F(Q(2, 5)) == Q(931, 841)
    assert Q(4, 25) ** 2 < Q(1, 31)
    assert Q(17, 10) ** 2 < 3 and Q(3, 10) ** 3 < Q(1, 31)
    assert (1 + Q(1, 100000)) ** 64 < Q(931, 841)
    # Lists with multiplicity. Compute D before applying the Cauchy bound.
    for a in product((Q(0), Q(1, 12), Q(1, 4), Q(4, 5)), repeat=4):
        x, v, w = (sum(z**i for z in a) for i in (1, 2, 3))
        if x:
            D = (1 + x) * (1 + w) / (1 + v) ** 2
            assert D >= (1 + x) * (1 + v * v / x) / (1 + v) ** 2
            if x >= Q(4, 25) and v <= Q(4, 25):
                assert D >= Q(931, 841)
    # A slowly relaxing bit. Dropping a single period misses this one.
    r = Q(255, 256)
    periods = [2**j for j in range(2, 11)]
    assert [h for h in periods if F(r**h) >= Q(931, 841)] == [256]
    assert r**8 > Q(1, 31) and r**1024 < Q(4, 25)
    assert F(Q(1)) == 1  # A static extra level evades every period test.
    assert all(F(Q(1, 2)**h) < Q(931, 841) for h in periods)


def mm(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]


def bit(r, w):
    # Orthogonal eigenvectors (1,w), (-w,1), with eigenvalues 1,r.
    return [[v / (1 + w * w) for v in row]
            for row in ((1 + r * w * w, w * (1 - r)),
                        (w * (1 - r), r + w * w))]


def pair_test(r, w):
    # h=4, enumerate both retained pairs. Compute powers from the matrix.
    T = bit(r, w)
    K = mm(T, T)
    L = mm(mm(K, K), K)
    mass = score = wrong = Q(0)
    for i, j, k, l in product(range(2), repeat=4):
        a = K[i][j] * L[k][l]
        b = K[k][l] * L[i][j]
        c = K[i][l] * L[k][j]  # Swap only second endpoints.
        mass += a * a
        score += a * a * 2 * a * b / (a * a + b * b)
        wrong += a * a * 2 * a * c / (a * a + c * c)
    assert mass == (1 + r**4) * (1 + r**12)
    assert score / mass == 1 / F(r**4)
    assert wrong == 1 + r**16 and wrong != score


def cap_test():
    # Uniform probability measure on two rows and nonconstant half weights.
    w, r = Q(1, 2), Q(1, 2)
    g, omega = (Q(1), Q(1, 2)), (Q(1), w)
    T = [[v / 4 for v in row] for row in bit(r, w)]
    I = range(2)
    C = [[T[i][j] / (g[i] * g[j]) for j in I] for i in I]
    eps = min(map(min, C))
    assert eps == Q(1, 10) and max(map(max, C)) <= 1
    lam = Q(1, 8)
    gg = sum(v * v for v in g) / 2
    hs = sum(v * v for row in T for v in row) / 4
    gtg = sum(g[i] * T[i][j] * g[j] for i, j in product(I, repeat=2)) / 4
    assert eps * gg <= lam and hs <= gtg <= lam * gg
    for i in I:
        p = [T[i][j] * omega[j] / (2 * lam * omega[i]) for j in I]
        assert sum(p) == 1
        for j in I:
            assert p[j] >= eps * g[j] * omega[j] / sum(g[k] * omega[k] for k in I)
    assert r <= 1 - eps
    # log(10)<3, hence H<52. Check both geometric tail bounds at 52.
    assert 1 + 3 + Q(9, 2) + Q(27, 6) > 10
    assert r**52 <= (1 - eps)**50 / eps < Q(4, 25)


def mesh_test():
    # T(j) has diagonal 1, off-diagonal z^j. Coupling j log(16/15).
    z = Q(15, 16)
    counts = Counter(sum(a != b for a, b in zip(field, field[1:] + field[:1]))
                     for field in product(range(2), repeat=8))

    def Z(n, j):
        return (1 + z**j)**n + (1 - z**j)**n

    def p(j):
        return Z(8, j)**2 / (Z(4, j) * Z(12, j))

    def q(a, b):
        assert (a + b) % 2 == 0
        expected = Z(8, (a + b) // 2)**2 / (Z(8, a) * Z(8, b))
        total = Q(0)
        for i, j in product(counts, repeat=2):
            ratio = z**((b - a) * (i - j) // 2)
            total += counts[i] * counts[j] * z**(i * a + j * b) * 2 / (ratio + 1 / ratio)
        assert total / (Z(8, a) * Z(8, b)) == expected
        return expected

    def mesh(a, b):
        affinity = q(a, b)
        if affinity >= Q(31, 32):
            return [min(p(a), p(b)) * affinity**2 > Q(8, 9)]
        m = (a + b) // 2
        return mesh(a, m) + mesh(m, b)

    assert all(mesh(0, 8))
    assert not all(mesh(0, 64))
    # Both endpoints pass in isolation but the excited excess is too high.
    assert min(p(0), p(64)) > Q(8, 9)
    assert min(p(0), p(64)) * q(0, 64)**2 <= Q(8, 9)
    assert ((1 - z**64) / (1 + z**64))**12 > Q(1, 31)


if __name__ == "__main__":
    scalar_tests()
    for weight in (Q(1), Q(1, 10000)):
        pair_test(Q(3, 4), weight)
    cap_test()
    mesh_test()
    print("SW259 exact finite controls completed")
