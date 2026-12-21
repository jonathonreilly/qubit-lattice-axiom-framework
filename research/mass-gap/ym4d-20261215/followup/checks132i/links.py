"""Checks on noncommuting Q8 links and full four-dimensional incidence."""

from collections import Counter
from itertools import combinations, product
from random import Random
import os
import resource
import sys


def budget():
    assert __debug__ and sys.platform == "darwin"
    for var in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS",
                "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
        assert os.environ[var] == "1"
    nice = os.getpriority(os.PRIO_PROCESS, 0)
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert nice > 0 and 0 < rss < 1_000_000_000
    return nice, rss


GROUP = (-4, -3, -2, -1, 1, 2, 3, 4)
TABLE = ((1, 2, 3, 4), (2, -1, 4, -3), (3, -4, -1, 2), (4, 3, -2, -1))
PLANES = list(combinations(range(4), 2))


def mul(a, b):
    return (1 if a*b > 0 else -1)*TABLE[abs(a)-1][abs(b)-1]


def inv(a):
    return a if abs(a) == 1 else -a


def h(a):
    return 1-(a if abs(a) == 1 else 0)


def sites(shape):
    return product(*(range(k) for k in shape))


def move(z, axis, shape, step=1):
    return tuple((v+step) % shape[i] if i == axis else v for i, v in enumerate(z))


def face(z, a, b, shape):
    return (z, a), (move(z, a, shape), b), (move(z, b, shape), a), (z, b)


def action(links, f):
    a, b, c, d = (links[e] for e in f)
    return h(mul(mul(a, b), inv(mul(d, c))))


def patch(links, shape, x, y, origin, signs, wrong=False):
    # Independently evaluate a pulled-back rectangle with quarter charges.
    def vertex(z):
        return tuple((origin[i]+signs[i]*z[i]) % shape[i] if i < 2 else z[i]
                     for i in range(4))

    sub = (x+1, y+1, *shape[2:])
    leg = {}
    for z in sites(sub):
        for i in range(4):
            if i < 2 and z[i] == sub[i]-1:
                continue
            if i < 2 and signs[i] < 0:
                value = links[vertex(move(z, i, sub)), i]
                leg[z, i] = value if wrong else inv(value)
            else:
                leg[z, i] = links[vertex(z), i]
    total = 0
    incidence = Counter()
    for z in sites(sub):
        for a, b in PLANES:
            if any(i < 2 and z[i] == sub[i]-1 for i in (a, b)):
                continue
            count = sum(i not in (a, b) and z[i] in (0, sub[i]-1) for i in (0, 1))
            f = face(z, a, b, sub)
            pos = vertex(z)
            for i in (a, b):
                if i < 2 and signs[i] < 0:
                    pos = move(pos, i, shape, -1)
            incidence[pos, a, b] += 4 >> count
            total += (4 >> count)*action(leg, f)
    return total, incidence


def rectangle_test(x, y, fold, rng):
    shape = (x+1 if fold else 2*x, 2*y, 4, 5)
    links = {(z, i): rng.choice(GROUP) for z in sites(shape) for i in range(4)}
    if fold:
        # End rows are reflected, but the two interior arcs are independent.
        for (u, t, j, k), i in links:
            if u in (0, x) and t >= y and i:
                if i == 1:
                    links[(u, t, j, k), i] = inv(links[(u, 2*y-1-t, j, k), i])
                elif t > y:
                    links[(u, t, j, k), i] = links[(u, 2*y-t, j, k), i]
    exact = Counter()
    for z in sites(shape):
        for a, b in PLANES:
            if fold and a == 0 and z[0] == x:
                continue
            exact[z, a, b] = 2 if fold and a != 0 and z[0] in (0, x) else 4
    total = sum(w*action(links, face(*key, shape)) for key, w in exact.items())
    combined, cost = Counter(), 0
    for sx, sy in product(((1,) if fold else (1, -1)), (1, -1)):
        val, hist = patch(links, shape, x, y, (0, 0), (sx, sy))
        combined.update(hist)
        cost += val
    assert exact == combined and total == cost
    good = patch(links, shape, x, y, (0, 0), (1, -1))[0]
    bad = patch(links, shape, x, y, (0, 0), (1, -1), wrong=True)[0]
    assert good != bad
    return len(exact)


def seams(n, u, rng):
    shape = n, n, n, u
    origin = (0, 0, 0, 0)
    links = {(z, i): rng.choice(GROUP) for z in sites(shape) for i in range(4)}
    # Straight axis loops are computed before any gauge change.
    loops = []
    for i in range(4):
        w = 1
        z = origin
        for _ in range(shape[i]):
            w = mul(w, links[z, i])
            z = move(z, i, shape)
        assert z == origin
        loops.append(w)
    for a, b in PLANES:
        corners = (z for z in sites(shape) if all(z[i] == 0 for i in range(4)
                                                  if i not in (a, b)))
        cost = sum(action(links, face(z, a, b, shape)) for z in corners)
        p, q = loops[a], loops[b]
        assert h(mul(mul(p, q), inv(mul(q, p)))) <= shape[a]*shape[b]*cost

    # Independently remove the gauge tree by transporting along its paths.
    gauge = {origin: 1}
    tree = set()
    for z in sorted(sites(shape), key=sum)[1:]:
        i = next(i for i in (2, 1, 0, 3) if z[i])
        parent = move(z, i, shape, -1)
        tree.add((parent, i))
        gauge[z] = mul(gauge[parent], links[parent, i])
    fixed = {(z, i): mul(mul(gauge[z], value), inv(gauge[move(z, i, shape)]))
             for (z, i), value in links.items()}
    assert all(fixed[e] == 1 for e in tree)
    roots = {(move(origin, i, shape, -1), i) for i in range(4)}
    assert all(fixed[z, i] == loops[i] for z, i in roots)
    wrap = {(z, i) for z, i in links if i < 3 and z[i] == n-1}
    chosen = []
    for e in sorted(wrap-roots, key=lambda e: -sum(e[0])):
        z, i = e
        j = next(j for j in range(4) if j != i and z[j])
        parent = move(z, j, shape, -1)
        f = face(parent, i, j, shape)
        assert set(f) & wrap == {e, (parent, i)}
        chosen.append((e, f))
    incidence = Counter(k for _, f in chosen for k in f if k in wrap)
    for e, f in chosen:
        assert incidence[e] == 1
        incidence.subtract(f)
        saved = fixed[e]
        values = Counter()
        for v in GROUP:
            fixed[e] = v
            values[action(fixed, f)] += 1
        assert values == Counter({0: 1, 1: 6, 2: 1})
        fixed[e] = saved
    assert len(chosen) == 3*(n*n*u-1)
    assert len(links)-len(tree)-len(chosen)-3*(n-1)*n*n*u == 4

    marks = {((a, b+c % 2, c, 0), 0)
             for a, b, c in product(range(0, n, 2), range(0, n, 2), range(n))}
    assert len(marks) == n**3//4
    wrong = {((a, b-b % 2, c, t), i) for (a, b, c, t), i in marks}
    for selected, expected in ((marks, 1), (wrong, 2)):
        assert max(len(selected.intersection(face((*s, 0), a, b, shape)))
                   for s in sites(shape[:3]) for a, b in combinations(range(3), 2)) == expected
    return len(chosen)


if __name__ == "__main__":
    budget()
    rng = Random(132)
    nfaces = sum(rectangle_test(x, y, fold, rng) for x, y in ((4, 4), (5, 4), (6, 5))
                 for fold in (False, True))
    print(nfaces, "4D face incidences and 6 exact costs, 6 wrong reflections rejected")
    count = sum(seams(n, u, rng) for n, u in ((4, 4), (6, 4), (4, 8)))
    print(count, "wrapping leaf sums, 3 gauge trees, 18 axis rectangles")
    print("3 plaquette mark patterns, 3 unstaggered failures detected")
    commuting = sum(all(mul(a, b) == mul(b, a) for a, b in combinations(g, 2))
                    for g in product(GROUP, repeat=4))
    assert commuting == 3*(4**4-2**4)+2**4
    print(commuting, "of 4096 Q8 quadruples commute")
    print("nice, peak RSS bytes", budget(), file=sys.stderr)
