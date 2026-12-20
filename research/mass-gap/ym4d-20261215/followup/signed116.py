"""Finite exact controls for signed116. Standard library, no Wilson sampling."""
from fractions import Fraction as Q
from itertools import product

# Projection on a two-cell cube. Directly remove one of the six free
# incident edges to kill the gradient at its unique interior vertex.
axes = range(3)
planes = [(0, 1), (0, 2), (1, 2)]


def shift(x, i):
    return tuple(t + (k == i) for k, t in enumerate(x))


def faces(n, periodic=False):
    for i, j in planes:
        for x in product(range(n if periodic else n + 1), repeat=3):
            if x[i] < n and x[j] < n:
                yield x, i, j


def boundary(face):
    x, i, j = face
    return {(x, i): 1, (shift(x, i), j): 1,
            (shift(x, j), i): -1, (x, j): -1}


fs = list(faces(2))
free = [(x, i) for x in product(range(3), repeat=3) for i in axes
        if x[i] < 2 and all(x[j] == 1 for j in axes if j != i)]
assert len(free) == 6
free.pop()
rows = [[Q(boundary(f).get(e, 0)) for e in free] for f in fs]
p = ((0, 0, 1), 0, 1)
n = len(free)
m = [[sum(row[i] * row[j] for row in rows) for j in range(n)]
     + [rows[fs.index(p)][i]] for i in range(n)]
for i in range(n):
    scale = m[i][i]
    m[i] = [c / scale for c in m[i]]
    for j in range(n):
        if j != i:
            m[j] = [a - m[j][i] * b for a, b in zip(m[j], m[i])]
phi = [r[n] for r in m]
direct = [sum(a * b for a, b in zip(row, phi)) for row in rows]
assert 0 < direct[fs.index(p)] < 1

# On the doubled periodic cube, project the eight signed reflected faces
# via d d* Delta^{-1} on 2-forms. All Fourier phases are fourth roots of
# unity, so the integer-valued complex intermediates are represented exactly.
I = (1, 1j, -1, -1j)
images = {(x, y, z): (1 if z == 1 else -1)
          for x, y, z in product((0, 3), (0, 3), (1, 3))}
periodic = [Q(0) for _ in fs]
for k in product(range(4), repeat=3):
    u = [I[t] - 1 for t in k]
    norm = int(sum((v.conjugate() * v).real for v in u))
    if not norm:
        continue

    def phase(x):
        return I[sum(a * b for a, b in zip(x, k)) % 4]

    g = sum(sign * phase(x).conjugate() for x, sign in images.items())
    vector = [-u[1].conjugate() * g, u[0].conjugate() * g, 0]
    for a, (x, i, j) in enumerate(fs):
        term = phase(x) * (u[i] * vector[j] - u[j] * vector[i])
        assert term.real == int(term.real)
        periodic[a] += Q(int(term.real), 64 * norm)
assert periodic == direct

# Independent scalar checks using the 3D chi-square moments and the
# two-variable precision inverse, including the coincident endpoint.
moments = [1, 3, 15, 105]
for a in [Q(1, 7), Q(1, 2), Q(4, 5), Q(99, 100)]:
    delta = a * (moments[3] - 6 * moments[2] + 9 * moments[1]) / 6 - 3*a
    assert delta == 4*a
    for b in [Q(-1), Q(-1, 3), Q(0), Q(7, 8), Q(1)]:
        if b*b == 1:
            variance = 1 / (2 / a - 1)
        else:
            d = 1 / (1 - b*b) + 1 / a - 1
            c = -b / (1 - b*b)
            variance = d / (d*d - c*c)
        r = variance / a
        assert r == (1 - (1-a)*b*b) / (1 - (1-a)**2*b*b)
        sign = (moments[2] * r*r - 6*moments[1]*r + 9) / 6 - 1
        assert sign == (r-1)*(5*r-1)/2
        assert sign < 0 if b else sign == 0
print("signed116 finite reflection and radial checks pass", direct[fs.index(p)])
