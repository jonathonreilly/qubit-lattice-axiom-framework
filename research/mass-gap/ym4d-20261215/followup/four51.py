"""Small exact adversarial checks for FP51. Python 3, standard library."""
from fractions import Fraction
from itertools import product
from math import comb, factorial


def pairings(points):
    if not points:
        yield ()
    else:
        for j in range(1, len(points)):
            for rest in pairings(points[1:j] + points[j + 1:]):
                yield ((points[0], points[j]),) + rest


def rank(rows):
    rows = [list(map(Fraction, row)) for row in rows]
    q = 0
    for col in range(len(rows[0]) if rows else 0):
        i = next((i for i in range(q, len(rows)) if rows[i][col]), None)
        if i is None:
            continue
        rows[q], rows[i] = rows[i], rows[q]
        for i in range(q + 1, len(rows)):
            r = rows[i][col] / rows[q][col]
            rows[i] = [x - r*y for x, y in zip(rows[i], rows[q])]
        q += 1
    return q


def inspect(cycles):
    # 0 = inactive. Each nonzero entry stands for a color change, in order.
    tags = [(i, sign) for i, row in enumerate(cycles) for sign in row]
    v = len(tags)//2
    total = lost = 0
    for pairs in pairings(tuple(range(2*v))):
        total += 1
        owner = {a: t for t, pair in enumerate(pairs) for a in pair}
        internal = {tags[a][0] for a, b in pairs if tags[a][0] == tags[b][0]}
        rows = [[sum(s for a, (j, s) in enumerate(tags)
                     if owner[a] == t and j == i) for t in range(v)]
                for i in range(len(cycles)) if i not in internal]
        # Flood-fill support components, count those with all columns used twice.
        left = set(range(len(rows)))
        k = 0
        while left:
            todo, seen = [left.pop()], set()
            while todo:
                i = todo.pop()
                seen.add(i)
                for j in list(left):
                    if any(x*y for x, y in zip(rows[i], rows[j])):
                        left.remove(j)
                        todo.append(j)
            if not any(sum(rows[i][t] != 0 for i in seen) == 1 for t in range(v)):
                k += 1
        deficit = len(rows) - rank(rows)
        assert 0 <= deficit <= k
        lost += bool(deficit)
    assert total == factorial(2*v)//(2**v*factorial(v))
    print("cycle sizes", [len(c) for c in cycles], "pairings", total,
          "nonzero rank deficit", lost)
    return lost


def run():
    pair = (1, -1)
    assert inspect([pair]*4) > 0  # charging full row rank would fail
    inspect([(1, 0, -1), (1, -1, 0), (1, -1, 1, -1)])
    for v in range(1, 11):
        params = [(c, b, k) for c in range(1, v+1) for b in range(c+1)
                  for k in range(c-b+1)]
        for first, second in product(params, repeat=2):
            c, b, k = map(sum, zip(first, second))
            # Exponents of L for v=L^t after both counts and rank bounds.
            for t in (Fraction(0), Fraction(1, 2), Fraction(3, 5), Fraction(1)):
                lhs = t*(4*v-c-b-k) - 4*v + c - Fraction(c-b-k, 2)
                assert lhs <= max(-2*v, (4*t-4)*v)
    print("joint count exponent at v=L^(3/5), per pair", Fraction(-8, 5))
    assert sum(comb(32, j)**2 for j in range(33)) == comb(64, 32)
    print("independent plaquette stencil factor", comb(64, 32))
    L = 16
    ties = sum(x == u and z == w for x, u, z, w in product(range(L), repeat=4))
    p = Fraction(ties, L**4)
    assert p == Fraction(1, L**2) and p > Fraction(1, L**4)
    print("one shared time, exact double-tie probability at L=16", p)


if __name__ == "__main__":
    run()
