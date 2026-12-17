"""Exact finite tests for the PA37 dyadic packet. No Wilson samples."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product


def step(x, j, delta):
    y = list(x)
    y[j] += delta
    return tuple(y)


def path(x, m, sign):
    # Build actual positively oriented link keys in geometric coordinates.
    y = (0 if sign == 1 else m - 1, 0, 0)
    e = {}
    for k in reversed(range(m.bit_length() - 1)):
        for j, direction in enumerate((sign, 1, 1)):
            if abs(x[j] - y[j]) & (1 << k):
                for _ in range(1 << k):
                    z = step(y, j, direction)
                    e[min(y, z), j] = direction
                    y = z
    assert y == x
    return e


def check(m, sign):
    paths = {x: path(x, m, sign) for x in product(range(m), repeat=3)}
    dist, counts, corrected = Counter(), Counter(), 0
    for x, px in paths.items():
        for j in (0, 1):
            if x[j] == 0:
                continue
            y = step(x, j, -1)
            t = m - x[j] if sign < 0 and j == 0 else x[j]
            h = t & -t
            r = [(m-1-x[i] if sign < 0 and i == 0 else x[i])
                 % (h if i < j else 2*h) for i in range(3) if i != j]
            a = [(2 if i < j else 1) for i in range(3) if i != j]
            H = max([1] + [v * (1 << (u.bit_length()-1))
                           for u, v in zip(r, a) if u])
            length = len(px.keys() ^ paths[y].keys())
            assert length == 2*(sum(r) + H)-1
            corrected += (length != 2*(sum(r) + h)-1)
            dist[j, h] += length
            counts[j, h] += 1
    assert corrected  # Falsifies always splitting immediately at the carry.
    for (j, h), n in counts.items():
        assert n*2*h == m**3
        assert Fraction(dist[j, h], n) == (
            Fraction(40*h, 7) - j*h - 3 + Fraction(2, 7*h*h))
    print('side', m, 'sign', sign, 'distances', sum(counts.values()),
          'naive failures', corrected)
    if m > 8:
        return

    A = defaultdict(int)
    faces = {}
    for x, px in paths.items():
        if not all(0 < v < m-1 for v in x):
            continue
        f = 2*x[0] + x[1] - 3*x[2]
        curl = {(x, 0): 1, (step(x, 0, 1), 1): 1,
                (step(x, 1, 1), 0): -1, (x, 1): -1}
        faces[x] = f, curl
        for a, v in px.items():
            for e, w in curl.items():
                A[a, e] += f*v*w

    def depth(e):
        x, j = e
        return min(len(paths[x]), len(paths[step(x, j, 1)]))

    def val(e, k):
        (x, y, z), j = e
        return ((x+2*y)*(z+k+1)+7*j+3*k*y) % 13 - 6

    def wedge(a, e):
        return val(a, 1)*val(e, 2)-val(a, 2)*val(e, 1)

    M = defaultdict(int)
    for (a, e), c in A.items():
        if c*A.get((e, a), 0):
            assert abs(depth(a)-depth(e)) <= 1
        M[a, e] += 2*c
        M[e, a] -= 2*c
    raw = sum(2*f*v*w*wedge(a, e) for x, (f, curl) in faces.items()
              for a, v in paths[x].items() for e, w in curl.items())
    assert raw and raw == sum(c*val(a, 1)*val(e, 2) for (a, e), c in M.items())
    overlap = sum(c*A.get((e, a), 0) for (a, e), c in A.items())
    assert sum(c*c for c in M.values()) == 8*(sum(c*c for c in A.values())-overlap)
    print('bilinear form', raw, 'HS squared', sum(c*c for c in M.values()))


for side in (8, 16):
    for orientation in (1, -1):
        check(side, orientation)
