"""AX253. Exact finite axial lift and quaternion controls."""
from fractions import Fraction as Q
from itertools import product, combinations
from random import Random


def mul(p, q):
    a, b, c, d = p
    x, y, z, w = q
    return (a*x-b*y-c*z-d*w, a*y+b*x+c*w-d*z,
            a*z-b*w+c*x+d*y, a*w+b*z-c*y+d*x)


def word(b1, b2, z):
    return mul(mul(b1, z), b2)[0]


def axis_check():
    axes = [tuple(int(i == j) for i in range(4)) for j in (1, 2, 3)]
    for b, z in product(axes, repeat=2):
        assert word(b, b, z) == 0
        assert word(b, z, b) == 0
    assert abs(word(*axes)) == 1  # crossed axes need not cancel
    print("parallel and crossed insertions passed")


def lift(n):
    rng = Random(253)
    vertices = list(product(range(n+1), repeat=4))

    def step(v, i, k=1):
        return tuple(a + k*int(i == j) for j, a in enumerate(v))

    def boundary(v):
        return 0 in v or n in v

    v0 = {(v, i): (0 if boundary(v) and boundary(step(v, i))
                     else rng.randrange(-10, 11))
          for v in vertices for i in range(4) if v[i] < n}

    def potential(v):
        if boundary(v):
            return 0
        return sum(v0[(x,) + v[1:], 0] for x in range(v[0]))

    w = {(v, i): a + potential(v) - potential(step(v, i))
         for (v, i), a in v0.items()}

    def curl(a, v, i, j):
        return a[v, i] + a[step(v, i), j] - a[step(v, j), i] - a[v, j]

    for v in vertices:
        for i, j in combinations(range(4), 2):
            if v[i] < n and v[j] < n:
                assert curl(v0, v, i, j) == curl(w, v, i, j)
    cost = 0
    strips = 0
    for (v, i), a in w.items():
        if i == 0:
            if v[0] < n-1:
                assert a == 0
            else:
                assert a == sum(v0[(x,) + v[1:], 0] for x in range(n))
        elif v[0] == n:
            # Far tangential boundary, beyond the free terminal x-links.
            assert a == 0
        else:
            seq = [curl(v0, (x,) + v[1:], 0, i) for x in range(v[0])]
            assert a == sum(seq)
            strips += sum(z*z for z in seq)
            cost += a*a
    assert cost <= n*strips
    assert sum(z*z for (_, i), z in w.items() if i == 0) <= (
        n*sum(z*z for (_, i), z in v0.items() if i == 0))
    print("four-box axial lift passed", n, len(v0))


if __name__ == "__main__":
    axis_check()
    for side in (3, 5, 8):
        lift(side)
    assert 11*Q(1, 12) < 1
    assert 8*Q(1, 12) < 1
    assert 9*Q(1, 19) - Q(1, 2) == -Q(1, 38)
    assert 13*Q(1, 27) < Q(1, 2)
    assert Q(1, 19) > Q(1, 29)
    print("scale controls passed")
