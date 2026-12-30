"""Conditional Wilson averages on a noncommutative eight-element group.

Use quaternions written as signed indices of 1, i, j and k. Enumerate
the four outgoing links and all faces incident to them. The action
outside these faces is constant under the conditional integral.
"""
from fractions import Fraction
from itertools import combinations, product


def times(u, v):
    sign = 1 if u*v > 0 else -1
    u, v = abs(u), abs(v)
    if min(u, v) == 1:
        return sign*u*v
    if u == v:
        return -sign
    return (9-u-v)*sign*(1 if (v-u) % 3 == 1 else -1)


def inv(q):
    return q if abs(q) == 1 else -q


def trace(q):
    return q if abs(q) == 1 else 0


def check(n):
    zero = (0,)*4
    sites = list(product(range(n), repeat=4))
    roots = [(zero, a) for a in range(4)]

    def walk(x, word):
        edges = []
        for letter in word:
            a = abs(letter)-1
            y = list(x)
            y[a] = (y[a]+(1 if letter > 0 else -1)) % n
            y = tuple(y)
            edges.append(((x if letter > 0 else y, a), letter < 0))
            x = y
        return edges, x

    def closed(x, word):
        edges, end = walk(x, word)
        assert end == x
        return edges

    faces = [closed(x, [a, b, -a, -b]) for x in sites
             for a, b in combinations(range(1, 5), 2)]
    faces = [p for p in faces if any(e in roots for e, _ in p)]
    assert len(faces) == 18
    _, start = walk(zero, [-3, -3])
    loops = [closed(start, [3, 3, a, a, -3, -3, -a, -a]) for a in (1, 2)]
    group = [1, -1, 2, -2, 3, -3, 4, -4]

    def config(c):
        return {(x, a): (c if sum(x) % n == 0 and x[2] != n-2
                         else -1 if x[2] == n-2 and x[0] and a == 2 else 1)
                for x in sites for a in range(4)}

    def evaluate(field, edges):
        val = 1
        for e, reverse in edges:
            val = times(val, inv(field[e]) if reverse else field[e])
        return trace(val)

    left, right = config(1), config(-1)
    changed = {x for (x, a), u in left.items() if u != right[x, a]}
    origins = {x for loop in loops for (x, _), _ in loop}
    assert changed & origins == {zero}
    for r in range(2, n//2+1):
        shifted = [x[:3] + ((x[3]+r) % n,) for x in origins]
        assert {max(min(i, n-i) for i in x) for x in shifted} == {r}
    mass = [0, 0]
    sums = [0, 0]
    for proposal in product(group, repeat=4):
        actions = []
        for j, field in enumerate((left, right)):
            field.update(zip(roots, proposal))
            f, g = [evaluate(field, loop) for loop in loops]
            assert g-f == trace(proposal[1])+trace(proposal[0])
            energy = sum(1-evaluate(field, p) for p in faces)
            actions.append(energy)
            weight = 2**(36-energy)
            mass[j] += weight
            sums[j] += weight*(g-f)
        if proposal == (1,)*4:
            assert actions[0] == 0 < actions[1]

    assert mass[0] == mass[1] and sums[0] == -sums[1]
    mean = Fraction(sums[0], 2*mass[0])
    print(n, "period,", len(changed), "changed origins, conditional means", mean, -mean)
    assert 4*mean > 3


if __name__ == "__main__":
    check(4)
    check(5)
    check(8)
