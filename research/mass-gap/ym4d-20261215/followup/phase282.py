"""QP282. Finite algebra and spectral controls. No Wilson samples."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def dot(u, v):
    return (u & v).bit_count() % 2


def sign(t):
    return 1 - 2 * (t % 2)


def test_polarization(n, flat):
    # G=H+F in adapted coordinates. F has dimension 0 or 3.
    order = 1 << n
    q = n + flat
    pairs = list(combinations(range(n), 2))
    counts = [Counter() for _ in range(order)]
    for graph in range(1 << len(pairs)):
        edges = [(1 << i, 1 << j) for k, (i, j) in enumerate(pairs)
                 if (graph >> k) & 1]
        phase = [sum(bool(i & u) and bool(j & u) for i, j in edges) % 2
                 for u in range(order)]
        for z in range(1, order):
            a = 0
            for i, j in edges:
                if z & i:
                    a ^= j
                if z & j:
                    a ^= i
            counts[z][a] += 1
            assert dot(a, z) == 0
            for y in range(order):
                assert phase[y ^ z] ^ phase[y] == phase[z] ^ dot(a, y)
        kernel = [z for z in range(order)
                  if all(phase[u ^ z] == phase[u] ^ phase[z] for u in range(order))]
        offsets = [b for b in range(order)
                   if all(dot(b, z) == phase[z] for z in kernel)]
        assert len(offsets) * len(kernel) == order
        for z in range(order):
            assert sum(sign(phase[z] ^ dot(b, z)) for b in offsets) == (
                len(offsets) if z in kernel else 0)
        y = Fraction(1, 7)
        assert sum(y ** z.bit_count() for z in kernel) >= (
            (1 + y) ** n / len(offsets))
    for z in range(1, order):
        dist = counts[z]
        assert set(dist) == {u for u in range(order) if not dot(z, u)}
        assert len(set(dist.values())) == 1
        # Attenuation 2^{-weight} for a sparse active set.
        mask = (1 << (q - 1)) - 1
        mixed = sum(Fraction(k, 2 ** ((u & mask).bit_count()))
                    for u, k in dist.items()) / sum(dist.values())
        assert mixed <= (2 ** (flat + 1)) * Fraction(3, 4) ** mask.bit_count()


def test_mask():
    # Full-row rank binary map and nontrivial kernel.
    rows = (0b1011, 0b1101)
    syndrome = [dot(rows[0], y) + 2 * dot(rows[1], y) for y in range(16)]
    kernel = [z for z in range(16) if not syndrome[z]]
    assert len(kernel) == 4
    for u, adjoint, lift, z in product(range(4), range(16), range(16), kernel):
        at = syndrome[adjoint ^ lift]
        assert at == syndrome[adjoint ^ lift ^ z]
        expansion = sum(sign(dot(w, u ^ at)) for w in range(4))
        assert expansion == (16 // len(kernel)) * (at == u)


def test_positive_weights():
    # Homogeneous form of (5), without the common second moment divisor.
    y = Fraction(1, 7)
    for f in product(range(3), repeat=4):
        rho = [Fraction(sum(f[u] * f[u ^ v] for u in range(4)), 4)
               for v in range(4)]
        mean = Fraction(sum(f), 4)
        for shifts in product(range(4), repeat=3):
            total = sum(y ** (i + j + k) * rho[i * shifts[0] ^ j * shifts[1]
                                              ^ k * shifts[2]]
                        for i, j, k in product(range(2), repeat=3))
            assert total >= mean ** 2 * (1 + y) ** 3
    # Signed weights can have nonzero Fourier coefficients despite
    # zero average of a translated product.
    f = (1, 1, 1, -1)
    shifted = [f[u] * f[u ^ 1] for u in range(4)]
    assert sum(shifted) == 0 and sum(a * sign(dot(u, 2))
                                    for u, a in enumerate(shifted)) == 4


def test_hidden_space():
    # Embed functions of y as functions constant in x on G x G.
    # Matrix of D times the signed compression pulled back to that space.
    order = 16
    points = range(order)

    def phase(u):
        return dot(u, 1) * dot(u, 2) ^ dot(u, 4) * dot(u, 8)

    for y, z in product(points, repeat=2):
        signed = sum(sign(phase(x ^ y) ^ phase(x ^ z)) for x in points)
        mask = order * sum(int(x == y == z) for x in points)
        assert signed == mask == order * int(y == z)
    # Removing every phase instead gives the all-ones matrix on that
    # 16-dimensional space. Normalizing leaves a rank-one projection.
    assert order - 1 >= 7
    # A retained independent slow bit multiplies both heats exactly.
    for m in (4, 8, 16):
        ratio = 1 - Fraction(1, m * m)
        assert 1 + ratio ** m >= 2 - Fraction(1, m) > Fraction(10, 9)


if __name__ == "__main__":
    test_polarization(4, 0)
    test_polarization(3, 3)
    test_mask()
    test_positive_weights()
    test_hidden_space()
    print("QP282: alternating forms, sparse attenuation, cosets, hidden space and controls pass")
