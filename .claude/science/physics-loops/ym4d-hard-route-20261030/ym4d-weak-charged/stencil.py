"""Integer Laurent stencils for the hard ternary block in four dimensions.

Axes are numbered 0 to 3. The wave varies along axis 0 on links of axis 1.
Columns are flat S, B0, B1, B2, C2 and N2. See the note for the divisors.
This module needs only the Python standard library.
"""
from collections import defaultdict
from itertools import combinations, permutations, product
from math import factorial

DIM = 4
DEN = 3**DIM * factorial(DIM)
ZERO = (0,) * DIM
CELL = tuple(product((-1, 0, 1), repeat=DIM))


def shift(x, axis, delta):
    return x[:axis] + (x[axis] + delta,) + x[axis + 1:]


def cell_and_offset(x):
    cell = tuple((u + 1) // 3 for u in x)
    return cell, tuple(u - 3*v for u, v in zip(x, cell))


def free_links():
    tree = set()
    for x in CELL:
        for j, u in enumerate(x):
            if u:
                tree.add((shift(x, j, -1) if u > 0 else x, j))
                break
    bonds = [(x, j) for x in CELL for j in range(DIM) if (x, j) not in tree]
    return {bond: i for i, bond in enumerate(bonds)}


def combine(a, b, sign=1):
    return tuple(x + sign*y for x, y in zip(a, b))


def path_data(x, word, loc):
    # Moments give sum s exp(i p x0/3) before the common factor 1/3.
    prefix = (0, 0, 0)
    entries = []
    for step in word:
        j = abs(step) - 1
        sign = 1 if step > 0 else -1
        start = x if sign > 0 else shift(x, j, -1)
        cell, offset = cell_and_offset(start)
        index = loc.get((offset, j))
        pos = start[0]
        angle = (sign, sign*pos, sign*pos**2) if j == 1 else (0, 0, 0)
        mid = combine(combine(prefix, prefix), angle)
        if index is not None:
            entries.append(((cell, index), sign, mid))
        prefix = combine(prefix, angle)
        x = shift(x, j, sign)
    return prefix, entries


def build():
    loc = free_links()
    st = defaultdict(lambda: [0] * 6)

    def bucket(row, col):
        a, i = row
        b, j = col
        return st[(tuple(y-x for x, y in zip(a, b)), i, j)]

    def insert_odd(row, col, moment, weight):
        # Translation to the output cell puts -3*a[0] into the position.
        m0, m1, m2 = moment
        for e, h, sign in ((row, col, 1), (col, row, -1)):
            origin = 3 * e[0][0]
            vals = bucket(e, h)
            vals[1] += sign * weight * m0
            vals[2] += sign * weight * (m1-origin*m0)
            vals[3] += sign * weight * (m2-2*origin*m1+origin**2*m0)

    def square2(moment):
        m0, m1, m2 = moment
        return m1*m1 - m0*m2

    for x in CELL:
        for j, k in combinations(range(1, DIM+1), 2):
            f, chain = path_data(x, (j, k, -j, -k), loc)
            for n, (e, sign, u) in enumerate(chain):
                bucket(e, e)[4] -= DEN * square2(f)
                for h, other, _ in chain:
                    weight = DEN * sign * other
                    v = bucket(e, h)
                    v[0] += weight
                    v[5] -= weight * square2(f)
                for h, other, v in chain[n+1:]:
                    moment = combine(combine(v, u, -1), f, -1)
                    weight = DEN * sign * other
                    insert_odd(e, h, moment, weight)
                    for a, b in ((e, h), (h, e)):
                        bucket(a, b)[4] -= weight * square2(moment)

    length2 = 0
    for j in range(DIM):
        c = (ZERO, len(loc) + j)
        for x in CELL:
            signed = tuple((k+1)*v for k, v in enumerate(x) if v)
            weight = factorial(DIM) // factorial(len(signed))
            for legs in permutations(signed):
                word = legs + (j+1,)*3 + tuple(-s for s in reversed(legs))
                f, chain = path_data(ZERO, word, loc)
                assert f[0] == 3 * (j == 1)
                # The mean first moment of the paths at this root is zero.
                length2 += weight * f[1]**2
                for e, sign, u in chain:
                    moment = combine(u, f, -1)
                    w = weight * sign
                    insert_odd(c, e, moment, w)
                    for a, b in ((c, e), (e, c)):
                        v = bucket(a, b)
                        v[0] += w
                        v[4] -= w * square2(moment)
                        v[5] -= w * f[1]**2
    assert length2 * 27 == 4 * DEN * 81
    return len(loc) + DIM, {k: tuple(v) for k, v in st.items() if any(v)}, length2
