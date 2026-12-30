"""SV286. Exact finite algebra and adverse controls, not Wilson data."""
from fractions import Fraction as F
from itertools import combinations, permutations, product


def constants():
    a0, a, L = F(9, 32), F(289, 1024), 4096
    assert a * L == 1156 and (a * L) % 2 == 0
    assert a - a0 - F(2, L) == F(1, 2048)
    assert F(1, 8) / a0 == F(4, 9)
    assert F(1, 4) + F(1, L) < F(1, 2)
    assert 2 * a < 1
    A, B = F(0), F(0)
    for p in (2 * a, a, a):
        A = (A + int(p == 2 * a)) / (1 - p)
        B = (B + int(p == a)) / (1 - p)
    A, B = a * A, a * B
    assert A == a / ((1 - 2 * a) * (1 - a) ** 2)
    assert B == a * (2 - a) / (1 - a) ** 2
    b = A - (1 + B) / 2
    P = (1 + B + 2 * A) / 4 - b / 3
    assert min(b, P, 1 - B) > 0
    assert 27 * P * (1 - B) ** 2 > 4 * b**3
    print("period slack and cubic certificate verified")


def twists():
    axes = range(4)
    pairs = list(combinations(axes, 2))
    patterns = list(product(range(2), repeat=6))
    for order in permutations(axes):
        def decompose(z):
            def read(i, j):
                return z[pairs.index(tuple(sorted((order[i], order[j]))))]
            return (tuple(read(0, j) for j in (1, 2, 3)),
                    (read(2, 3), read(1, 3), read(1, 2)))

        decomposition = {z: decompose(z) for z in patterns}
        assert len(set(decomposition.values())) == 64
        eps = F(1, 16)
        raw = {z: eps if any(z) else 8 - 7 * eps for z in patterns}
        signed, blocks = F(0), {}
        for z, (e, b) in decomposition.items():
            sign = (-1) ** sum(x * y for x, y in zip(e, b))
            assert sign == (-1) ** (z[0]*z[5] + z[1]*z[4] + z[2]*z[3])
            signed += sign * raw[z] / 8
            for q in product(range(2), repeat=3):
                chi = (-1) ** sum(x * y for x, y in zip(e, q))
                blocks[b, q] = blocks.get((b, q), F(0)) + chi * raw[z] / 8
        assert signed == 1 == sum(v for (b, q), v in blocks.items() if b == q)
        assert raw[(0,)*6] > 2
        for (b, q), value in blocks.items():
            if any(b):
                assert value == (0 if any(q) else eps)
            else:
                assert value == (1 - eps if any(q) else 1)
    print("24 axes orders, 64 twists and projected-sector control verified")


def folds():
    # A marked slab may be nonsymmetric. Parent H is a power of T.
    def mul(X, Y):
        return [[sum(a*b for a, b in zip(row, col)) for col in zip(*Y)]
                for row in X]

    def tr(M):
        return sum(M[i][i] for i in range(2))

    def power(M, n):
        out = [[1, 0], [0, 1]]
        for _ in range(n):
            out = mul(out, M)
        return out

    T = [[3, 2], [2, 3]]
    flip = [[0, 1], [1, 0]]
    for ell, d in [(6, 1), (8, 2), (12, 3)]:
        H = power(T, d)
        for mask in product([F(0), F(1, 2), F(1)], repeat=4):
            K = [[H[i][j] * mask[2*i+j] for j in range(2)] for i in range(2)]
            Kstar = list(zip(*K))
            marked = mul(K, power(T, ell-d))
            doubled = tr(mul(mul(K, Kstar), power(T, ell-2*d)))
            assert tr(mul(flip, marked))**2 <= tr(power(T, ell))*doubled
            assert doubled <= tr(marked)

    # Pointwise down, odd trace up.
    def odd(M):
        return F(tr(M) - tr(mul(flip, M)), 2)

    G = [[3, 1], [1, 3]]
    assert odd(power(G, 6)) == 2**6 * odd(power(T, 6)) > 0
    print("folds and invalid projected monotonicity checked")


def penalties():
    # Write y for exp(-h). Mixed patterns cost at most a disagreement.
    y, N = F(2, 3), 8
    for bits in product([0, 1], repeat=N):
        r = sum(bits)
        error = 1 + y**N - y**r - y**(N-r)
        assert 0 <= error <= sum(a != b for a, b in zip(bits, bits[1:]))
        assert (error == 0) == (r in (0, N))

    # Stationary rarity need not persist at the compact trace.
    for n in (8, 16, 32):
        p, r = F(1, n**2), 1 - F(1, n)
        assert p + (1-p) * r**n > F(1, 4) > p
    print("two-penalty comparison and rare-state control verified")


if __name__ == "__main__":
    constants()
    twists()
    folds()
    penalties()
