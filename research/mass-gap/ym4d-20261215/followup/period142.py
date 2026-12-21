"""Exact finite controls for CP142. No simulations or third-party packages."""
from fractions import Fraction as Q
from itertools import combinations, product


def dot(x, y):
    return (x & y).bit_count() % 2


def swap_bits(x):
    return 2 * (x & 1) + (x >> 1)


def chi(x, y):
    return (-1) ** (dot(x % 4, swap_bits(y >> 2))
                    + dot(y % 4, swap_bits(x >> 2)))


def transform(f):
    return [sum(chi(i, j) * f[j] for j in range(16)) / Q(4)
            for i in range(16)]


def pairing():
    pentads = [s for s in combinations(range(1, 16), 5)
               if all(chi(i, j) == -1 for i, j in combinations(s, 2))]
    assert pentads == [(1, 8, 11, 13, 15), (1, 9, 10, 12, 14),
                       (2, 4, 7, 14, 15), (2, 5, 6, 12, 13),
                       (3, 4, 6, 10, 11), (3, 5, 7, 8, 9)]
    for w in range(16):
        assert sum(w in s for s in pentads) == 2 * int(w != 0)
        for s in pentads:
            assert sum(chi(v, w) for v in s) == (5 if w == 0 else -3 if w in s else 1)
    # Self-dual spectra from independent two-dimensional subspaces.
    planes = []
    for x, y in combinations(range(1, 16), 2):
        if chi(x, y) != 1:
            continue
        plane = frozenset((0, x, y, x ^ y))
        if plane not in planes:
            planes.append(plane)
    assert len(planes) == 15
    for a, b in product(planes, repeat=2):
        for x in (Q(1, 1000), Q(1, 2), Q(1)):
            f = [(v in a) + x * (v in b) for v in range(16)]
            assert transform(f) == f
            assert all(sum(f[i] for i in s) == f[0] for s in pentads)
            assert all(f[v] + f[w] <= f[0] + f[v ^ w]
                       for v, w in product(range(16), repeat=2))
            # Minimal rank decomposition per sector subject to cap one.
            entries = sorted((p for v in f for p in (min(v, 1), max(v-1, 0))),
                             reverse=True)
            assert f[0]-1 <= sum(entries[7:])
            assert f[0]-1 > sum(entries[8:])  # wrong truncation
    # Equal total 4L and no Fourier relation need not suffice.
    f = [Q(5, 4)] + [Q(1)] * 3 + [Q(3, 4)] + [Q(0)] * 11
    assert sum(f) == 4 * f[0] and transform(f) != f
    assert f[0] > 1 and sum((int(v > 0) + int(v > 1)) for v in f) <= 7


def axis_exchange():
    # Twist table on the cube is symmetric under u,b -> Jb,Ju.
    # Positive combinations built directly in the raw variables.
    w = [[Q(40 * int(b == 0 and u == 0) + 10 * int(b == 0)
            + 10 * int(u == 0) + 8 + (1 if u == swap_bits(b) else 0))
          for u in range(4)] for b in range(4)]
    f = [sum(w[b][u] * (-1) ** dot(q, u) for u in range(4)) / 4
         for b, q in product(range(4), repeat=2)]
    assert min(f) >= 0 and transform(f) == f
    w[0][1] += 1
    bad = [sum(w[b][u] * (-1) ** dot(q, u) for u in range(4)) / 4
           for b, q in product(range(4), repeat=2)]
    assert transform(bad) != bad
    # Reread a general electric table via the Pfaffian convolution.
    table = {(e, b): (9 + e) * (4 + b) + (e ^ b) ** 2
             for e, b in product(range(8), repeat=2)}
    conv = {(e, b): sum((-1) ** dot(e ^ j, b ^ l) * t
                        for (j, l), t in table.items()) / Q(8)
            for e, b in table}
    for q, b in table:
        assert sum((-1) ** dot(e, q) * (conv[e, b] - table[e, q ^ b])
                   for e in range(8)) == 0


def draw():
    # Four nonidentical magnetic blocks. State labels range over two points.
    kernels = [[[4 + b, 1], [1, 2 + b * b]] for b in range(4)]
    den = sum(v * v for k in kernels for row in k for v in row)
    val = wrong = trace = Q(0)
    for k in kernels:
        for i, j, p, q in product(range(2), repeat=4):
            l, w = k[i][p] * k[j][q], k[i][q] * k[j][p]
            val += Q(8 * l * l * w, (l + w) * den**2)
            wrong += Q(8 * l * l * w * w, (l*l + w*w) * den**2)
            trace += Q(4 * k[i][j] * k[j][p] * k[p][q] * k[q][i], den**2)
    assert val == trace and wrong < val


def budgets():
    for k, threshold, d in ((3, 906, Q(232, 1000)), (4, 876, Q(1, 3)),
                            (6, 843, Q(482, 1000)), (8, 828, Q(578, 1000))):
        assert Q(threshold, 1000) >= 4 * (4 + d*d) / (4 + d)**2
        assert d**k / 4 <= Q(1, 316)
    d = Q(437, 1000)
    assert Q(852, 1000) >= 4 * (4 + d*d) / (4 + d)**2
    assert d**4 / 4 <= Q(1, 108)
    for k, threshold, divisor in ((24, 690, 316), (32, 637, 316),
                                  (64, 564, 316), (32, 616, 108)):
        def budget(s):
            rho = Q(500, s)
            h = (2*rho - 1)**k
            return (1 + h) * (1 + h + 7*rho**k) - 1
        assert budget(threshold) <= Q(1, divisor) < budget(threshold - 1)
    # k=3 can fail the scalar maximization used in (6), e.g. z=1.
    assert Q(1, 3) * Q(2, 9)**2 > Q(1, 4)**3
    # k=2 does not allow the last binomial payment used for (2).
    assert 2**2 - 1 < 6 <= 2**3 - 1
    for k in (3, 4, 64):
        for x in (Q(99999, 100000), Q(1, 100)):
            s = (1 + x*x) / (1+x)**2
            r = (1 + x**k)**2 / (1 + x**(2*k)) - 1
            assert s > Q(1, 2)
            if x > Q(1, 2):
                assert s < Q(501, 1000) and r > Q(99, 100)
                assert 4*s > 1  # wrongly reuse the magnetic draw
            else:
                assert s > Q(97, 100) and r < Q(1, 316)
                assert s**100 < Q(1, 2)
    # 2*pi < 7, exp(1) < 3, enough for the two-quantum control.
    assert Q(21, 3**7) > Q(1, 316) > Q(1, 3**7)


if __name__ == '__main__':
    pairing()
    axis_exchange()
    draw()
    budgets()
    print('CP142 pairing, Fourier symmetry, independent assignments and budgets pass')
