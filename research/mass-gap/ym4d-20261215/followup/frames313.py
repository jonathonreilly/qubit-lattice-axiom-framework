"""Finite algebra checks for LF313. Python standard library. No simulation."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb


def binary_rank(rows):
    pivots = {}
    for row in rows:
        while row:
            i = row.bit_length()
            if i not in pivots:
                pivots[i] = row
                break
            row ^= pivots[i]
    return len(pivots)


def collar():
    # Cubical annulus [1,3] in maximum norm. Independently enumerate cycles
    # by incidence rank, boundaries by the square matrix over F2.
    e, faces = {}, []
    vertices = {x: i for i, x in enumerate(product(range(-3, 4), repeat=4))
                if max(map(abs, x)) >= 1}
    def step(x, i):
        return tuple(v + (k == i) for k, v in enumerate(x))
    for x in vertices:
        for i in range(4):
            if step(x, i) in vertices:
                e[x, i] = len(e)
    for x in vertices:
        for i, j in combinations(range(4), 2):
            edges = [(x, i), (step(x, i), j), (step(x, j), i), (x, j)]
            if all(a in e for a in edges):
                faces.append(sum(1 << e[a] for a in edges))
    incidence = [(1 << vertices[x]) ^ (1 << vertices[step(x, i)])
                 for x, i in e]
    assert binary_rank(faces) == len(e) - binary_rank(incidence)
    # A periodic circle has the surviving odd-use winding.
    assert binary_rank([(1 << i) ^ (1 << ((i+1) % 7)) for i in range(7)]) == 6


def transpose(a):
    return list(zip(*a))


def mul(a, b):
    return [[sum(x*y for x, y in zip(u, v)) for v in transpose(b)] for u in a]


def adj(a):
    def minor(i, j):
        (x, y), (z, w) = [[val for k, val in enumerate(row) if k != i]
                           for h, row in enumerate(a) if h != j]
        return (-1)**(i+j) * (x*w-y*z)
    return [[minor(i, j) for j in range(3)] for i in range(3)]


def matrix_identity():
    a = [[Q(3, 5), 0, 0], [0, Q(4, 5), 0], [0, 0, 0]]
    b = [[Q(1, 3), Q(2, 3), 0], [Q(2, 3), 0, 0], [0, Q(2, 3), Q(4, 5)]]
    for frame, determinant in [(a, 0), (b, -Q(16, 45))]:
        g = mul(transpose(frame), frame)
        cleared = mul(mul(frame, adj(g)), transpose(frame))
        assert cleared == [[determinant**2 * (i == j) for j in range(3)]
                           for i in range(3)]
        if determinant:
            assert mul(frame, transpose(frame)) != cleared


def quaternion():
    # Rotation columns by conjugation, then reconstruct all ten quadratic
    # coordinates. Changing orientation must change the skew entries.
    def times(p, q):
        a, x, y, z = p
        b, X, Y, Z = q
        return (a*b-x*X-y*Y-z*Z, a*X+x*b+y*Z-z*Y,
                a*Y+y*b+z*X-x*Z, a*Z+z*b+x*Y-y*X)
    for p in [(Q(1, 2),)*4, (0, Q(3, 5), Q(4, 5), 0), (1, 0, 0, 0)]:
        a, *v = p
        q = (a, *(-x for x in v))
        r = transpose([times(times(p, [0]+[i == j for i in range(3)]), q)[1:]
                       for j in range(3)])
        assert 1 + sum(r[i][i] for i in range(3)) == 4*a*a
        for i in range(3):
            j, k = (i+1) % 3, (i+2) % 3
            assert r[k][j]-r[j][k] == 4*a*v[i]
            for h in range(3):
                assert r[i][h]+r[h][i] == 4*v[i]*v[h]+(4*a*a-2)*(h == i)
    assert times(times((0, 1, 0, 0), (0, 0, 1, 0)), (0, 0, 0, 1))[0] == -1


def cutoff():
    for n in range(2, 24):
        for l in range(1, n+1):
            for t in [Q(0), Q(1, 9), Q(1, 2), Q(1)]:
                p = t**l * sum(comb(n, i)*t**(i-l)*(1-t)**(n-i)
                               for i in range(l, n+1))
                # Complement computed by conditioning successively.
                q = [Q(1)]*l
                for _ in range(n):
                    q = [(1-t)*q[i]+t*(q[i-1] if i else 0) for i in range(l)]
                assert 0 <= p <= 1 and q[-1] == 1-p <= 2**l * (1-t/2)**n
    for k in (8, 16, 32):
        assert Q(1, 2**(k*k)) < Q(1, (1+k*k)**2) < 1
        assert sum(Q(1,k*k) for _ in range(k*k)) == 1


if __name__ == "__main__":
    collar()
    matrix_identity()
    quaternion()
    cutoff()
    print("LF313 finite checks passed")
