"""Exact finite controls for ordered strips and the Dirichlet energy bound."""
from fractions import Fraction as F
from itertools import product

one = (1, 0, 0, 0)


def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def adj(x):
    a, b, c, d = x
    return (a, -b, -c, -d)


def chain(seq):
    x = one
    for y in seq:
        x = mul(x, y)
    return x


def step(x, j):
    return tuple(a + (l == j) for l, a in enumerate(x))


def link(x, j):
    v = [F(a + 1 + int(l == j), 7) for l, a in enumerate(x)]
    t = sum(a*a for a in v)
    q = ((1-t)/(1+t), *(2*a/(1+t) for a in v))
    assert mul(q, adj(q)) == one
    return q


def tree(x):
    y = (0, 0, 0)
    for j, length in enumerate(x):
        for _ in range(length):
            yield (y, j)
            y = step(y, j)


def path(x):
    return chain(link(z, j) for z, j in tree(x))


def strips(x, j):
    for l in reversed(range(j+1, 3)):
        for t in reversed(range(x[l])):
            z = (*x[:l], t, *(0 for _ in range(2-l)))
            yield z, j, l


def face(z, j, l):
    return chain((link(z, j), link(step(z, j), l),
                  adj(link(step(z, l), j)), adj(link(z, l))))


def rooted(z, j, l):
    return chain((path(z), adj(face(z, j, l)), adj(path(z))))


def check_cube(side):
    signs = order = root = count = 0
    for x in product(range(side+1), repeat=3):
        for j in range(3):
            if x[j] == side:
                continue
            p = list(strips(x, j))
            chord = chain((path(x), link(x, j), adj(path(step(x, j)))))
            factors = [rooted(*f) for f in p]
            assert chain(factors) == chord
            signs += chain(map(adj, factors)) != chord
            order += chain(reversed(factors)) != chord
            root += chain(adj(face(*f)) for f in p) != chord
            count += bool(p)
            for r in range(3):
                y = step(x, r)
                if y[r] > side or y[j] == side:
                    continue
                expected = {(step(z, r) if r < l else z, j, l)
                            for z, _, l in p}
                other = set(strips(y, j))
                assert expected <= other and len(other - expected) <= 1
    assert count == 2*side**3+3*side**2
    assert min(signs, order, root) > 0
    return count, signs, order, root


def solve(matrix, rhs):
    rows = [list(row) + [b] for row, b in zip(matrix, rhs)]
    for i, row in enumerate(rows):
        assert row[i] > 0
        rows[i] = row = [F(v, row[i]) for v in row]
        for j, other in enumerate(rows):
            if j != i:
                rows[j] = [v-other[i]*w for v, w in zip(other, row)]
    return [row[-1] for row in rows]


def check_energy():
    # Dirichlet scalar Laplacian on {0,1}^4 with zero outside, per component.
    sites = list(product(range(2), repeat=4))
    keys = [(x, j) for x in sites for j in range(3)]

    def lap(a):
        return {(x, j): 8*a[x, j]-sum(a[(*x[:l], 1-x[l], *x[l+1:]), j]
                                       for l in range(4)) for x, j in keys}

    def green(x, y):
        return sum(F((-1)**sum(m*(u+v) for m, u, v in zip(mask, x, y)),
                     16*(4+2*sum(mask))) for mask in sites)

    loops = []
    for x in product(range(2), repeat=3):
        for j in range(3):
            if x[j] or not list(strips(x, j)):
                continue
            row = dict.fromkeys(keys, 0)
            for z, l in [*tree(x), (x, j)]:
                row[(*z, 0), l] += 1
            for z, l in tree(step(x, j)):
                row[(*z, 0), l] -= 1
            loops.append(row)

    def dot(a, b):
        return sum(a[key]*b[key] for key in keys)

    kernels = [{(x, j): sum(green(x, y)*r[y, j] for y in sites if r[y, j])
                for x, j in keys} for r in loops]
    assert list(map(lap, kernels)) == loops
    c = [[dot(r, k) for k in kernels] for r in loops]

    def test(a):
        rhs = [dot(r, a) for r in loops]
        value = sum(v*w for v, w in zip(rhs, solve(c, rhs)))
        energy = dot(a, lap(a))
        assert value <= energy
        return value, energy

    tight = {k: sum(i*r[k] for i, r in enumerate(kernels, 1)) for k in keys}
    v, e = test(tight)
    assert e == v and v > e/2  # halving the claimed energy would fail
    perturbed = dict(tight)
    perturbed[((0, 0, 0, 1), 0)] += 1
    v1, e1 = test(perturbed)
    assert v1 == v and e1-e == 8
    return v, e1


if __name__ == "__main__":
    print("chords and discrepancies for sign, order, missing root", check_cube(3))
    print("saturated energy and perturbed energy", *check_energy())
