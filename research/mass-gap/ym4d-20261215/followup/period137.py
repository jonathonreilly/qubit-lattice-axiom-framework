"""CG137. Finite identities and adverse controls. Python 3, standard library."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import cos, pi, sin, sqrt


def shift(x, j, a=1):
    return x[:j] + (x[j] + a,) + x[j + 1:]


def rectangle(shape):
    vertices = list(product(*(range(n) for n in shape)))
    edges = {(x, a) for x in vertices for a in range(len(shape)) if x[a] + 1 < shape[a]}
    faces = []
    for x in vertices:
        for a, b in combinations(range(len(shape)), 2):
            if (x, a) in edges and (x, b) in edges:
                faces.append({(x, a): 1, (shift(x, a), b): 1,
                              (shift(x, b), a): -1, (x, b): -1})
    return edges, faces


def tree(x, a):
    return not any(x[:a])


def pair(h, d, axis):
    # Two open boxes, with unequal lengths in the crossing direction.
    shape = tuple(2 * h + 1 if a == axis else h for a in range(d))
    edges, faces = rectangle(shape)
    known, seam = set(), set()
    for e in edges:
        x, a = e
        if a == axis and x[a] == h - 1:
            seam.add(e)
        elif tree(shift(x, axis, -h) if x[axis] >= h else x, a):
            known.add(e)
    assert len(known) == (2 * h + 1) * h ** (d - 1) - 2
    corner = (shift((0,) * d, axis, h - 1), axis)
    assert corner in seam and len(seam) == h ** (d - 1)

    def close(start):
        known_now = set(start)
        while True:
            size = len(known_now)
            for face in faces:
                missing = face.keys() - known_now
                if len(missing) == 1:
                    known_now.update(missing)
            if len(known_now) == size:
                return known_now

    assert close(known) == edges - seam
    assert close(known | {corner}) == edges
    return shape, edges, faces, known, corner, seam


def hodge():
    shape, edges, faces, known, corner, seam = pair(2, 4, 1)
    # Form curl*curl + grad grad* directly from orientations.
    mat = {e: Counter() for e in edges}
    vertices = {}
    for e in edges:
        x, a = e
        vertices.setdefault(x, {})[e] = -1
        vertices.setdefault(shift(x, a), {})[e] = 1
    for coeff in [*faces, *vertices.values()]:
        for e, s in coeff.items():
            for f, t in coeff.items():
                mat[e][f] += s * t
    for e in edges:
        x, a = e
        row = Counter({e: 2})
        for j in range(4):
            for sig in (-1, 1):
                f = shift(x, j, sig), a
                if f in edges:
                    row[f] -= 1
                    if j != a:
                        row[e] += 1
        assert {k: v for k, v in mat[e].items() if v} == dict(row)

    # Recover the unique closed loop and invert by mixed sine/cosine modes.
    graph = {}
    for e in known | {corner}:
        x, a = e
        y = shift(x, a)
        graph.setdefault(x, []).append((y, e, 1))
        graph.setdefault(y, []).append((x, e, -1))
    target = max(seam)
    x, a = target
    y = shift(x, a)
    todo = [(y, None, {target: 1})]
    while todo:
        w, prev, loop = todo.pop()
        if w == x:
            break
        for z, e, s in graph[w]:
            if z != prev:
                todo.append((z, w, {**loop, e: s}))
    else:
        raise AssertionError("broken tree")
    for signs in vertices.values():
        assert sum(loop.get(e, 0) * t for e, t in signs.items()) == 0
    inv = {e: 0.0 for e in edges}
    for j in range(4):
        support = [e for e in edges if e[1] == j]
        for k in product(*(range(int(i == j), n) for i, n in enumerate(shape))):
            lam = sum(4 * sin(pi * r / (2 * n)) ** 2 for r, n in zip(k, shape))
            vec = {}
            for e in support:
                v = 1.
                for i, (b, r, n) in enumerate(zip(e[0], k, shape)):
                    v *= sqrt((1 + int(r > 0)) / n)
                    v *= sin((b + 1) * r * pi / n) if i == j else cos((b + .5) * r * pi / n)
                vec[e] = v
            c = sum(loop.get(e, 0) * vec[e] for e in support) / lam
            for e in support:
                inv[e] += c * vec[e]
    err = max(abs(sum(s * inv[f] for f, s in mat[e].items()) - loop.get(e, 0))
              for e in edges)
    assert err < 1.e-11
    cost = sum(plane * inv[e] for e, plane in loop.items())
    curls = sum(sum(s * inv[e] for e, s in f.items()) ** 2 for f in faces)
    assert abs(cost - curls) < 1.e-11 and cost > 0
    print("1-form inverse residual %.3g, loop cost %.9f" % (err, cost))


def filters():
    # The exact polynomial is evaluated by recurrence, including x=0 and 1.
    for t in (1, 2, 3, 7, 16, 31):
        for i in range(38):
            x = F(i, 37)
            a, b = F(0), F(1)
            for _ in range(2 * t - 1):
                a, b = b, 2 * x * b - a
            p_over_x = x * (b / (2 * t)) ** 2
            p = x * p_over_x
            assert 0 <= p <= 1
            assert t ** 2 * (1 - x * x) * p_over_x ** 2 <= 1 - p ** 2
            if i == 37:
                assert p == 1
            d = 4 * t + 2
            for u in (1, d, 3 * d):
                assert x ** (2 * u) * (1 - x ** (2 * d)) <= F(d, u)


def predictions():
    # Hidden B in {0,1}, X and U independent given B. No access to true B at U.
    prior = [F(1, 3), F(2, 3)]
    x_given_b = [F(1, 7), F(4, 5)]
    u_given_b = [F(1, 8), F(3, 4)]
    x = sum(p * a for p, a in zip(prior, x_given_b))
    post = [p * a / x for p, a in zip(prior, x_given_b)]
    h = sum(p * a for p, a in zip(prior, u_given_b))
    joint = sum(p * a * b for p, a, b in zip(prior, x_given_b, u_given_b))
    diff = [a - h for a in u_given_b]
    independent = sum(post[i] * post[j] * diff[i] * diff[j]
                      for i, j in product(range(2), repeat=2))
    shared = sum(p * d ** 2 for p, d in zip(post, diff))
    assert independent == (joint / x - h) ** 2 < shared
    print("independent posterior product", independent, "shared", shared)
    # A quiescent sign forgotten by the projection violates the required estimate.
    r = F(9999, 10000)
    assert r ** 100 > F(9, 10) and 1 - r ** 20 < F(1, 100)
    # A fixed side does not test increasing physical sizes for a massless field.
    assert all(0 < 2 * pi / (2 * d) < 2 * pi / d for d in (1, 10, 100))


if __name__ == "__main__":
    for dimension in (3, 4):
        for side in (2, 3, 4):
            for mu in range(dimension):
                pair(side, dimension, mu)
    hodge()
    filters()
    predictions()
    print("Finite geometry, mixed inverse, polynomial and posterior tests completed.")
