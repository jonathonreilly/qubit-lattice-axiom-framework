"""Exact finite controls for CC248. Run with python3 -E crit248.py."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt
from random import Random

D = 4
O = (F(1), F(0), F(0), F(0))
units = tuple(tuple(F(i == j) for i in range(4)) for j in range(1, 4))


def mul(u, v):
    a, b, c, d = u
    x, y, z, t = v
    return (a*x-b*y-c*z-d*t, a*y+b*x+c*t-d*z,
            a*z-b*t+c*x+d*y, a*t+b*z-c*y+d*x)


def inv(q):
    return (q[0], *(-x for x in q[1:]))


def add(x, i):
    return tuple(a + (j == i) for j, a in enumerate(x))


def face_links(p):
    x, i, j = p
    return (((x, i), 1), ((add(x, i), j), 1),
            ((add(x, j), i), -1), ((x, j), -1))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def det3(a, b, c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0])
            + a[2]*(b[0]*c[1]-b[1]*c[0]))


def solve(columns, rhs):
    # Exact independent left inverse via the Gram equations.
    n = len(columns)
    rows = [[dot(v, u) for u in columns] + [dot(v, rhs)] for v in columns]
    for j in range(n):
        assert rows[j][j] > 0
        rows[j] = [a/rows[j][j] for a in rows[j]]
        for i in range(n):
            if i != j:
                rows[i] = [a-rows[i][j]*b for a, b in zip(rows[i], rows[j])]
    ans = [row[-1] for row in rows]
    assert all(dot(ans, col) == y for col, y in zip(zip(*columns), rhs))
    return ans


def geometry():
    faces = set()
    for i, j in combinations(range(D), 2):
        ranges = [range(2 if a in (i, j) else 3) for a in range(D)]
        faces.update((x, i, j) for x in product(*ranges))
    faces.update(((a, 0, 0, 0), 0, 1) for a in range(-31, 37))
    faces.update(((4, b, 1, 0), 1, 3) for b in range(-18, 20))
    faces = sorted(faces)
    links = sorted({e for p in faces for e, _ in face_links(p)})
    rng = Random(248)
    field = {}
    for e in links:
        v = [rng.randrange(-99, 100) for _ in range(3)]
        r = dot(v, v)
        field[e] = (F(10000-r, 10000+r), *(F(200*x, 10000+r) for x in v))
        assert mul(field[e], inv(field[e])) == O

    # Wilson derivatives at beta=1. Compute each column by a cyclic product.
    J = defaultdict(dict)
    for p in faces:
        path = face_links(p)
        words = [field[e] if sign == 1 else inv(field[e]) for e, sign in path]
        for k, (e, sign) in enumerate(path):
            start = (k + (sign == -1)) % 4
            z = O
            for q in words[start:] + words[:start]:
                z = mul(z, q)
            J[e][p] = tuple(sign*x for x in z[1:])

        # Verify in the original ordered product by finite group rotations.
        if p[0][0] == 0 and p[0][1] == 0:
            for e, sign in path:
                for a, u in enumerate(units):
                    def action(t):
                        left = (F(3, 5), *(t*F(4, 5)*x for x in u[1:]))
                        z = O
                        for edge, orientation in path:
                            q = mul(left, field[edge]) if edge == e else field[edge]
                            z = mul(z, q if orientation == 1 else inv(q))
                        return 1-z[0]
                    assert (action(1)-action(-1))*F(5, 8) == J[e][p][a]
    for row in J.values():
        for triple in combinations(row.values(), 3):
            assert det3(*triple) != 0
    # A fourth simultaneous column cannot be linearly independent in R^3.
    cols = next(list(row.values())[:4] for row in J.values() if len(row) >= 4)
    coeff = [(-1)**i * det3(*(cols[:i]+cols[i+1:])) for i in range(4)]
    assert any(coeff) and not any(dot(coeff, v) for v in zip(*cols))

    hidden = {p: F((17*i+3) % 23 - 11, i % 5 + 1) for i, p in enumerate(faces)}
    data = {e: tuple(sum(hidden[p]*v[a] for p, v in row.items())
                     for a in range(3)) for e, row in J.items()}
    found = {}

    def recover(e):
        row = J[e]
        current = [p for p in row if p not in found]
        if not current:
            return
        assert len(current) <= 3
        rhs = [data[e][a]-sum(found[p]*v[a] for p, v in row.items() if p in found)
               for a in range(3)]
        found.update(zip(current, solve([row[p] for p in current], rhs)))

    l = isqrt(len(faces)-1)+1
    # Minimize the total number of crossing incidences by independent shifts.
    shift = [min(range(l), key=lambda a: sum(i in p[1:] and p[0][i] % l == a
                                             for p in faces)) for i in range(D)]

    def crosses(e):
        x, i = e
        return x[i] % l == shift[i]

    cuts = {p for p in faces if any(crosses(e) for e, _ in face_links(p))}
    assert 0 < len(cuts)*l <= 2*len(faces)
    for e in sorted(links):
        if crosses(e):
            recover(e)
    assert set(found) == cuts

    def level(x):
        return sum((a-s-1) % l for a, s in zip(x, shift))
    for x in sorted({p[0] for p in faces}, key=level):
        for i in range(D):
            if (x, i) in J:
                recover((x, i))
    assert found == hidden
    print("Wilson derivative and recovery", len(faces), "faces,", len(cuts), "cut faces")


def interpolation():
    # X=2G, N independent standard, score X/2 with derivative 2*d/dx.
    # Q(v)=(v^2-1)/2, Phi=Q^2. Wick moments of V=sX+sqrt(1-s^2)N.
    for s in (F(1, 7), F(2, 3), F(8, 9)):
        a = 1+3*s*s
        analytic = (6*a-2)*6*s/4  # derivative of (3a^2-2a+1)/4
        score = F(1, 2)*(3*(4*s)*a-4*s)
        jacobian = s*(3*a-1)
        assert score+jacobian == analytic and score != analytic and jacobian != analytic
        assert F(4-1, 2) != F(4, 4)-1  # Q(X) need not be conditionally centered
    print("Quadratic interpolation and omitted-term controls")


def sectors():
    for p in (F(1, 3), F(1, 10**12)):
        for reveal in (F(1, 23), F(1)):
            # The centered raw unit supported on revealed states is proportional
            # to E[hidden centered bit | observed erasure channel].
            rows = [(1-reveal, reveal, F(0)), (1-reveal, F(0), reveal)]
            v = (F(0), -p, 1-p)
            pi = [(1-p)*a+p*b for a, b in zip(*rows)]
            den = sum(x*y*y for x, y in zip(pi, v))
            static = ((1-p)*dot(rows[0], v)**2+p*dot(rows[1], v)**2)/den
            assert static == reveal
            if reveal == 1:
                assert den < p and static == 1
    for n in (8, 16, 32):
        L = 2**n
        # Period n log 2. Independent signs with rate 4 and rate 4|max j|/L.
        assert L**3*F(1, L**4) == F(1, L)
        r = L//(4*n)
        assert 4*r*n <= L <= 8*r*n
        assert (F(r**3, 3) > L) == (n >= 16)  # the coarse lower is too small at n=8
    print("Rare static normalization and two physical heat scales")


if __name__ == "__main__":
    geometry()
    interpolation()
    sectors()
