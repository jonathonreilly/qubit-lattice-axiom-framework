"""PB240b finite algebra controls. Python 3 standard library only."""
from fractions import Fraction as Q
from itertools import product

ONE = (1, 0, 0, 0)
I = (0, 1, 0, 0)
J = (0, 0, 1, 0)
K = (0, 0, 0, 1)
U = (Q(3, 5), Q(4, 5), 0, 0)
V = (0, 0, Q(5, 13), Q(12, 13))


def mul(a, b):
    r, i, j, k = a
    s, x, y, z = b
    return (r*s-i*x-j*y-k*z, r*x+i*s+j*z-k*y,
            r*y-i*z+j*s+k*x, r*z+i*y-j*x+k*s)


def bar(a):
    return (a[0], -a[1], -a[2], -a[3])


def minus(a):
    return tuple(-x for x in a)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def link(g, u, h):
    return mul(mul(g, u), bar(h))


def adj(u, x):
    return link(u, x, u)


def temporal():
    wrong = False
    for u, a, b, c, d in product((U, I, J, V), (ONE, U), (I, V), (J, V), (K, U)):
        h = mul(bar(a), c)
        z = mul(bar(b), d)
        pairing = dot(link(a, u, b), link(c, u, d))
        assert pairing == dot(h, adj(u, z)) == -dot(link(a, u, b), link(c, minus(u), d))
        wrong |= pairing != dot(h, adj(bar(u), z))
    assert wrong


def positive_definite(A):
    # Exact symmetric elimination.
    A = [[Q(x) for x in row] for row in A]
    for k in range(len(A)):
        if A[k][k] <= 0:
            return False
        for i in range(k+1, len(A)):
            for j in range(k+1, len(A)):
                A[i][j] -= A[i][k]*A[k][j]/A[k][k]
    return True


def cell():
    # Vertices indexed by three bits. Removing the tree edge to the
    # parent clears the lowest set bit.
    edges = [(v, v | b) for v in range(8) for b in (1, 2, 4) if not v & b]
    chords = [(x, y) for x, y in edges if x != y & (y-1)]
    assert len(edges) == 12 and len(chords) == 5
    for second in (J, ONE):
        result = []
        labels = {chords[0]: I, chords[1]: second}
        for axis in (I, J, K):
            A = [[0]*8 for _ in range(8)]
            for x, y in edges:
                t = dot(axis, adj(labels.get((x, y), ONE), axis))
                assert abs(t) == 1
                A[x][x] += 1
                A[y][y] += 1
                A[x][y] -= t
                A[y][x] -= t
            result.append(positive_definite(A))
        assert result == ([True]*3 if second == J else [False, True, True])


def seam():
    # Scalar restrictions of a time path with g_0=g_2=1. Both
    # increments equal g_1. A correction at just one time would fail.
    n = 8

    def energy(x, twisted):
        return sum((-1 if twisted and i == n-1 else 1)*x[i]*x[(i+1) % n]
                   for i in range(n))

    failed = failed_one_time = False
    for x in product((-1, 1), repeat=n):
        y = x[n//2:] + x[:n//2]
        z = tuple((-v if i < n//2 else v) for i, v in enumerate(y))
        assert energy(x, True) == energy(z, True)
        assert x[1]*x[5] == -z[1]*z[5]
        failed |= energy(x, True) != energy(y, True)
        failed_one_time |= (energy(x, True)+energy(x, False)
                            != energy(z, True)+energy(z, False))
    assert failed and failed_one_time


def chessboard(K):
    # All masks of a six-site circle. A mark fixes its spin to one.
    n = 6
    words = list(product((0, 1), repeat=n))
    mass = {}
    for x in words:
        w = 1
        for i in range(n):
            w *= K[x[i]][x[(i+1) % n]]
        mass[x] = w
    total = sum(mass.values())
    all_bad = mass[(1,)*n]
    for mask in words:
        p = sum(w for x, w in mass.items() if all(not m or a for m, a in zip(mask, x)))
        r = sum(mask)
        if p**n > all_bad**r * total**(n-r):
            return False
    return True


if __name__ == "__main__":
    temporal()
    cell()
    seam()
    assert chessboard([[3, 1], [1, 2]])
    assert not chessboard([[1, 4], [4, 1]])
    print("PB240b exact checks: relative rotations, cell metric, seam, chessboard")
