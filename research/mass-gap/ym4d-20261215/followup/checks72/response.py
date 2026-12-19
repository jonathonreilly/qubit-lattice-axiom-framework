"""IR72. Rational local responses and a separate periodic curl test."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations
import sys

from wall import budget
from cycles import family, shift


def plaquette(x, i, j):
    return {(x, i): 1, (shift(x, i, 1), j): 1,
            (shift(x, j, 1), i): -1, (x, j): -1}


def around(e):
    x, i = e
    for j in range(4):
        if j != i:
            for dx in (-1, 0):
                yield plaquette(shift(x, j, dx), i, j)


def solve(matrix, rhs):
    rows = [list(map(F, row))+[F(t)] for row, t in zip(matrix, rhs)]
    for i, row in enumerate(rows):
        den = row[i]
        assert den > 0
        rows[i] = [v/den for v in row]
        for j in range(len(rows)):
            if j != i:
                c = rows[j][i]
                rows[j] = [v-c*w for v, w in zip(rows[j], rows[i])]
    return [row[-1] for row in rows]


def response(e):
    stars = [a for p in around(e) for a in p if family(a) == 1]
    blocks = [e]+stars
    data = [p for u in stars for p in around(u)]
    assert len(data) == 36 and len(set(blocks)) == 7

    def gram(i, j):
        return sum(p.get(i, 0)*p.get(j, 0) for p in data)

    mat = [[gram(i, j) for j in blocks] for i in blocks]
    col = solve(mat, [1]+[0]*6)
    assert col[0] == F(1, 5) and all(abs(c) == F(1, 30) for c in col[1:])
    counts = Counter(y for p in data if e not in p for y in p if family(y) == 2)
    out = {}
    for y in set(counts) | {y for p in around(e) for y in p if family(y) == 2}:
        if y == e:
            continue
        coefficient = -sum(c*gram(i, y) for i, c in zip(blocks, col))
        if counts[y] == 1 and not gram(e, y):
            assert abs(coefficient) == F(1, 30)
        out[y] = coefficient
    assert sum(counts[y] == 1 and not gram(e, y) for y in out) == 40
    return out


def parity(e):
    return tuple(x % 2 for x in e[0]), e[1]


def modes():
    reps = [e for e in product(product((0, 1), repeat=4), range(4)) if family(e) == 2]
    local = {e: response(e) for e in reps}
    print("local rows by absolute coefficient in units 1/30",
          dict(Counter(tuple(sorted(Counter(int(abs(c)*30) for c in row.values()).items()))
                       for row in local.values())))
    for row in local.values():
        assert Counter(30*abs(c) for c in row.values()) == {1: 40, 2: 6, 5: 2, 7: 4}
        assert sum(map(abs, row.values())) == 3
    # Independent construction. Enumerate the six oriented faces per cell on
    # the two-periodic lattice. Minimize over the integrated link of each face.
    rows = []
    for x in product((0, 1), repeat=4):
        for i, j in combinations(range(4), 2):
            p = {parity(e): v for e, v in plaquette(x, i, j).items()}
            a, = (u for u in p if family(u) == 1)
            rows.append((a, p))

    def times_six(values):
        alpha = Counter()
        for a, p in rows:
            alpha[a] -= p[a]*sum(val*values.get(e, 0) for e, val in p.items())
        out = Counter()
        for a, p in rows:
            curl = p[a]*alpha[a]+6*sum(val*values.get(e, 0) for e, val in p.items())
            for e in p:
                if family(e) == 2:
                    out[e] += p[e]*curl
        return out

    for e in reps:
        column = times_six({e: 1})
        for z in reps:
            assert column[z] == 30*((e == z) - sum(
                c for y, c in local[z].items() if parity(y) == e))
    print("local solve and periodic minimization agree", len(reps)**2, "entries")
    # A Rayleigh quotient above ten implies an expanding signed parallel update.
    # A smaller result decides nothing about instability on larger periodic cells.
    v = {reps[0]: 1}
    for _ in range(10):
        v = times_six(v)
    w = times_six(v)
    ray = F(sum(v[e]*w[e] for e in reps), 6*sum(v[e]**2 for e in reps))
    print("two-periodic exact Rayleigh above ten", ray > 10, "value %.9f" % float(ray))

    assert ray > F(1059, 100)
    # A sign choice requiring only parity and order of the two directions.
    z = {e: (-1)**(sum(e[0])+index%2) for index, e in enumerate(reps)}
    y = times_six(z)
    assert all(y[e] == 64*z[e] for e in reps)
    assert 1-F(64, 30) == -F(17, 15)
    # Control. The integrated variables must be eliminated before reading
    # the parallel derivative. The uneliminated diagonal is six, not five.
    unelim = sum(sum(v*z.get(e, 0) for e, v in p.items())**2 for a, p in rows)
    assert F(unelim, len(reps)) != F(32, 3)
    print("raw and eliminated energies", unelim, F(32, 3)*len(reps))
    print("parity signed action", Counter(z[e]*y[e] for e in reps),
          "Rayleigh", F(sum(z[e]*y[e] for e in reps), 6*len(reps)))


if __name__ == "__main__":
    budget()
    modes()
    print("peak bytes", budget(), file=sys.stderr)
