"""CF106. Exact finite diagnostics. No simulation or physical estimate."""
from itertools import product, combinations
from fractions import Fraction as F


def geometry(n, b):
    def shift(x, i):
        return tuple((v + (i == k)) % n for k, v in enumerate(x))

    def owner(e):
        x, i = e
        if any(x[k] % b == 0 for k in range(3) if k != i):
            return None
        return tuple(v // b for v in x)

    walls = interior = 0
    for x in product(range(n), repeat=3):
        for i, k in combinations(range(3), 2):
            face = ((x, i), (x, k), (shift(x, i), k), (shift(x, k), i))
            owners = {owner(e) for e in face} - {None}
            if not owners:
                walls += 1
                continue
            assert len(owners) == 1
            cube = owners.pop()
            for y, direction in face:
                for v in (y, shift(y, direction)):
                    assert all((a - b * c) % n <= b for a, c in zip(v, cube))
            interior += 1
    assert walls == 3 * n**3 // b
    assert walls + interior == 3 * n**3
    print("cube n b walls interior", n, b, walls, interior)


def label(x):
    return next(((i, t) for i, t in enumerate(x) if t >= 2), None)


def selection():
    # 0,1 stand for low traces. 2,3 stand for high ones.
    seq = list(product(range(4), repeat=4))
    changed = 0
    for x, y in product(seq, repeat=2):
        u, v = label(x), label(y)
        if u != v:
            changed += 1
            assert ((u and y[u[0]] != u[1]) or (v and x[v[0]] != v[1]))
    # Sum squared label class sizes and subtract from the total.
    assert changed == 16**4 - 2**8 - 2 * sum((2**i * 4**(3-i))**2 for i in range(4))
    print("ordered pairs and distinct labels", len(seq)**2, changed)


def signals():
    # Dyadic trace with 16 bins and an independent decoration.
    # Scan resamples the decoration only. Comparison physical law
    # averages within each adjacent pair, and resets with chance 1/2.
    rows = list(product(range(16), range(2)))
    signs = [[(-1)**((x >> k) % 2) for x, _ in rows] for k in range(4)]
    for i, f in enumerate(signs):
        assert sum(f) == 0
        for k, g in enumerate(signs):
            assert sum(a*z for a, z in zip(f, g)) == len(rows) * int(i == k)
    f = signs[0]
    D = 0
    for i, (x, _) in enumerate(rows):
        P = 0
        for k, (y, _) in enumerate(rows):
            scan = F(x == y, 2)
            physical = F(1, 2*len(rows)) + F(x//2 == y//2, 8)
            D += scan*(f[i]-f[k])**2 / (2*len(rows))
            P += physical*f[k]
        assert P == 0
    assert D == 0
    print("orthogonal signs, scan loss, physical image", len(signs), D, P)


if __name__ == "__main__":
    for pair in ((8, 2), (9, 3), (8, 4), (15, 5)):
        geometry(*pair)
    selection()
    signals()
    assert 2000*2**2-3 == 7997
    assert 7 < 3*7997 and 2*7997 == 15994
    print("rate margins verified")
