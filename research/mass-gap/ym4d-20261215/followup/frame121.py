"""Finite diagnostics for DF121, using only the Python standard library.

All quaternion coordinates here are small dyadic rationals exactly representable
by floats. The aggregate triangle and square-root checks allow rounding.
No Wilson trajectory or normalization estimate is supplied.
"""
from collections import defaultdict
from itertools import product
from math import sqrt


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def scale(x, t):
    return tuple(t * a for a in x)


def sub(x, y):
    return add(x, scale(y, -1))


def norm2(x):
    return sum(a * a for a in x)


def mul(x, y):
    w, a, b, c = x
    W, A, B, C = y
    return (w*W-a*A-b*B-c*C, w*A+a*W+b*C-c*B,
            w*B-a*C+b*W+c*A, w*C+a*B-b*A+c*W)


def inv(x):
    return (x[0], -x[1], -x[2], -x[3])


Q8 = tuple(tuple(sign * int(i == j) for j in range(4))
           for i in range(4) for sign in (1, -1))
ONE = Q8[0]
ZERO = (0, 0, 0, 0)
B = 4
SIDE = 8 * B


def step(x, j, d):
    return tuple(a + d * int(i == j) for i, a in enumerate(x))


def rotor(x):
    a, b, c = (u % SIDE for u in x)
    return Q8[(a + b * c + 3 * b + c * c) % 8]


def link(x, j):
    return Q8[(2 * x[(j+1) % 3] + (j+1) * x[(j+2) % 3] + j + 2) % 8]


def straight(x, y, gauged=False):
    j, = [j for j in range(3) if x[j] != y[j]]
    d = 1 if y[j] > x[j] else -1
    out = ONE
    while x != y:
        u = step(x, j, d)
        z = link(x, j) if d > 0 else inv(link(u, j))
        if gauged:
            z = mul(mul(rotor(x), z), inv(rotor(u)))
        out = mul(out, z)
        x = u
    return out


def transport(x, path):
    q = ONE
    for j, d in path:
        y = step(x, j, d)
        q = mul(q, straight(x, y))
        x = y
    return q


def build(gauged):
    # A closed coarse cube in lifted coordinates with a torus seam at zero.
    seed = {x: (1, x[0] + 1, 2 * x[1], 1 - x[2])
            for x in product((-B, 0), repeat=3)}
    if gauged:
        seed = {x: mul(rotor(x), v) for x, v in seed.items()}
    field = dict(seed)
    parents = {}
    spacing = [B] * 3
    h = B

    def act(u, v, a):
        return mul(straight(u, v, gauged), a)

    def diff(u, v):
        return sub(field[u], act(u, v, field[v]))

    while h > 1:
        for j in range(3):
            spacing[j] //= 2
            for v in product(*(range(-B, 1, m) for m in spacing)):
                if v in field:
                    continue
                a, b = step(v, j, -h//2), step(v, j, h//2)
                parents[v] = ((a, j, -h//2), (b, j, h//2))
                field[v] = scale(add(act(v, a, field[a]),
                                     act(v, b, field[b])), 0.5)
                assert norm2(diff(a, b)) == 4 * norm2(diff(a, v))
                assert norm2(diff(a, b)) == 4 * norm2(diff(v, b))
                for k in range(3):
                    if k == j or v[k] == -B:
                        continue
                    u = step(v, k, -spacing[k])
                    total = ZERO
                    for r in (a, b):
                        t = step(r, k, -spacing[k])
                        correction = sub(act(v, r, act(r, t, field[t])),
                                         act(v, u, act(u, t, field[t])))
                        total = add(total, add(act(v, r, diff(r, t)), correction))
                    assert diff(v, u) == scale(total, 0.5)
        h //= 2
    return field, seed, parents


def enumerate_paths(x, parents):
    if x not in parents:
        yield x, (), 1
        return
    for v, j, d in parents[x]:
        for endpoint, path, p in enumerate_paths(v, parents):
            yield endpoint, ((j, d),) + path, p / 2


def sort_path(x, y, path):
    original = transport(x, path)
    net = tuple((j, y[j] - x[j]) for j in range(3) if y[j] != x[j])
    pieces = list(path)
    total = load = 0.0
    swaps = 0
    for k in range(1, len(pieces)):
        while k > 0 and pieces[k-1][0] > pieces[k][0]:
            before = transport(x, pieces)
            base = x
            for j, d in pieces[:k-1]:
                base = step(base, j, d)
            (i, a), (j, b) = pieces[k-1:k+1]
            rect = ((i, a), (j, b), (i, -a), (j, -b))
            chord2 = norm2(sub(ONE, transport(base, rect)))
            pieces[k-1], pieces[k] = pieces[k], pieces[k-1]
            assert norm2(sub(before, transport(x, pieces))) == chord2
            total += sqrt(chord2)
            load += sqrt(abs(a*b))
            swaps += 1
            k -= 1
    assert transport(x, pieces) == transport(x, net)
    delta = sqrt(norm2(sub(original, transport(x, net))))
    assert delta <= total + 1e-12
    assert load <= sum(sqrt(abs(d)) for _, d in path) ** 2 + 1e-12
    assert load <= 54 * B
    return delta, swaps


def test_cube():
    field, seeds, parents = build(False)
    changed, _, _ = build(True)
    paths = swaps = good = 0
    for x in field:
        assert changed[x] == mul(rotor(x), field[x])
        d = mass = 0.0
        coefficients = defaultdict(lambda: ZERO)
        for y, path, p in enumerate_paths(x, parents):
            delta, n = sort_path(x, y, path)
            d += p * delta
            mass += p
            swaps += n
            paths += 1
            coefficients[y] = add(coefficients[y], scale(transport(x, path), p))
        assert mass == 1 and len(coefficients) <= 8
        assert sum(sqrt(norm2(q)) for q in coefficients.values()) >= 1-d-1e-12
        reconstructed = ZERO
        for y, q in coefficients.items():
            reconstructed = add(reconstructed, mul(q, seeds[y]))
        assert field[x] == reconstructed
        if d <= 0.5:
            good += 1
            assert sum(norm2(q) for q in coefficients.values()) >= 1/32
    assert 0 < good < len(field) and swaps > 0
    print(f"dyadic cube: {len(field)} sites, {paths} paths, {swaps} swaps,"
          f" {good} sites with d <= 1/2")


def test_common_gauge():
    # The quaternion group suffices for these second moments.
    X, Y = (1, 2, 3, -2), (2, -1, 1, 0)
    xx = [[0] * 4 for _ in range(4)]
    xy = [[0] * 4 for _ in range(4)]
    for a, b, c in product(Q8, repeat=3):
        u, v = mul(mul(a, X), inv(b)), mul(mul(b, Y), inv(c))
        for i, j in product(range(4), repeat=2):
            xx[i][j] += u[i] * u[j]
            xy[i][j] += u[i] * v[j]
    for i, j in product(range(4), repeat=2):
        assert xx[i][j] * 4 == 8 ** 3 * norm2(X) * int(i == j)
        assert xy[i][j] == 0
    print("common vertex rotations: diagonal blocks, zero adjacent cross moments")


def test_hidden_sign():
    # Endpoint decision H = first auxiliary state. Its complement swaps coordinates.
    for j in (2, 8, 32):
        q = 1 - 1 / j
        rho = q*q
        a, b = (1+q)/2, (1-q)/2
        assert a*a+b*b == (1+rho)/2 and 2*a*b == (1-rho)/2
        for length in (4, 8, 16):
            diagonal = (1+rho**length)/2
            cross = (1-rho**length)/2
            marked_trace = (a*a+b*b)**(length-1)*(
                (a*a+b*b)*diagonal + 2*a*b*cross)
            assert marked_trace + 1e-14 >= rho**(2*length)
    print("independent slow sign: marked norm and lower for the trace")


if __name__ == "__main__":
    test_cube()
    test_common_gauge()
    test_hidden_sign()
