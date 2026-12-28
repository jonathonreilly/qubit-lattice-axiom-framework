"""PB240c finite controls for small rotations and box interfaces."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product

ONE = (1, 0, 0, 0)
AXES = [(0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]


def mul(a, b):
    r, i, j, k = a
    s, x, y, z = b
    return (r*s-i*x-j*y-k*z, r*x+i*s+j*z-k*y,
            r*y-i*z+j*s+k*x, r*z+i*y-j*x+k*s)


def bar(a):
    return (a[0], -a[1], -a[2], -a[3])


def adj(a, x):
    return mul(mul(a, x), bar(a))


def rotor(axis, sign, c=Q(4, 5), s=Q(3, 5)):
    return tuple(c*x+sign*s*y for x, y in zip(ONE, AXES[axis]))


def comm(a, b):
    return mul(adj(a, b), bar(b))


def holonomy():
    for signs in product((-1, 1), repeat=3):
        x, y, z = [rotor(axis, s) for axis, s in enumerate(signs)]
        a, b = comm(x, y), comm(x, z)
        assert 1-a[0] == 1-b[0] == 2*Q(3, 5)**4
        assert abs(a[3]) > abs(a[1]) == abs(a[2])
        assert abs(b[2]) > abs(b[1]) == abs(b[3])
        assert mul(a, b) != mul(b, a)
        # Replacing the third link by the first leaves the axis of a
        # fixed by both loops. The genuine second loop moves that axis.
        field = (0,) + a[1:]
        assert adj(a, field) == adj(comm(x, x), field) == field
        assert adj(b, field) != field
    # A family of constant test fields. The defect decays one extra
    # power of the squared angle compared to the metric energy.
    for n in (2, 4, 20, 100):
        c, s = Q(n*n-1, n*n+1), Q(2*n, n*n+1)
        x, y, z = (rotor(j, 1, c, s) for j in range(3))
        E = sum(sum((a-b)**2 for a, b in zip(AXES[0], adj(u, AXES[0])))
                for u in (x, y, z))
        assert E == 8*s*s and 1-comm(y, z)[0] == 2*s**4
    assert E < Q(1, 200)


def walk(v, axis, step):
    q = list(v)
    q[axis] += step
    return tuple(q)


def congestion():
    for L, r in ((4, 1), (6, 2), (8, 3), (10, 4)):
        count = Counter()
        for v in product(range(L), repeat=3):
            signs = tuple(1 if j+r < L else -1 for j in v)
            for axis in (1, 2):
                u = v
                for i, side in ((0, 1), (axis, 1), (0, -1), (axis, -1)):
                    for _ in range(r):
                        w = walk(u, i, side*signs[i])
                        assert all(0 <= x < L for x in w)
                        count[tuple(sorted((u, w)))] += 1
                        u = w
                assert u == v
        assert sum(count.values()) == 8*r*L**3
        assert max(count.values()) <= 2*8*4*r*2


def interfaces():
    # Reflected 2^3 boxes of side 2 on a torus with a central seam.
    def edge(v, j):
        if v[j] % 2:
            return tuple(-x for x in ONE) if j == 0 and v[0] == 3 else ONE
        return rotor(j, -1 if v[j] >= 2 else 1)

    for v in product(range(4), repeat=3):
        for i, j in ((0, 1), (0, 2), (1, 2)):
            a = tuple(t % 4 for t in walk(v, i, 1))
            b = tuple(t % 4 for t in walk(v, j, 1))
            p = mul(mul(edge(v, i), edge(a, j)), bar(mul(edge(v, j), edge(b, i))))
            if v[i] % 2 or v[j] % 2:
                assert p == ONE
            else:
                assert 1-p[0] == 2*Q(3, 5)**4


def variation():
    def clip(t):
        return min(1, max(-1, 2*t))

    vals = [Q(j, 32) for j in range(-32, 33)]
    caught = False
    for x, y, d in product(vals, vals, [Q(1, 8), Q(1, 2), Q(3, 4)]):
        tv = d*abs(clip(x)-clip(y))
        assert tv <= 32*((x-y)**2+d*d*(2-x*x-y*y))
        caught |= tv > 32*(x-y)**2
    assert caught


if __name__ == "__main__":
    holonomy()
    congestion()
    interfaces()
    variation()
    print("PB240c exact checks: holonomy, metric loss, congestion, interfaces, clipping")
