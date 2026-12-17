"""Exact quaternion checks for VC44. No Wilson samples."""
from fractions import Fraction as F
from itertools import product


def mul(q, p):
    a, b, c, d = q
    w, x, y, z = p
    return (a*w-b*x-c*y-d*z, a*x+b*w+c*z-d*y,
            a*y-b*z+c*w+d*x, a*z+b*y-c*x+d*w)


def inv(q):
    return (q[0], -q[1], -q[2], -q[3])


def dist2(p, q):
    return sum((x-y)**2 for x, y in zip(p, q))


def ad(q, v):
    return mul(mul(q, v), inv(q))


def phase(v, a, b):
    assert v[0] == 0 and a*a+b*b == 1
    return (a, *(b*x for x in v[1:]))


one = (1, 0, 0, 0)
i = (0, 1, 0, 0)
j = (0, 0, 1, 0)
k = (0, 0, 0, 1)
Y = phase(i, F(3, 5), F(4, 5))
Z = phase(j, F(24, 25), F(7, 25))
d = F(56, 125)
assert dist2(mul(Y, Z), mul(Z, Y)) == d*d
loss = max(dist2(ad(v, i), i) for v in (Y, Z))
bad = max(dist2(ad(v, j), j) for v in (Y, Z))
assert loss == d*d / F(4, 5)**2 <= 2*d < bad

# Nonconstant frames on a period-four pair of circles. Only the
# two outgoing wraps have seam factors before the change of frame.
def frame(y, z):
    return mul((one, Z, Y, inv(Z))[y], (one, Y, Z, inv(Y))[z])


def link(a, axis):
    b = list(a)
    b[axis] = (b[axis]+1) % 4
    seam = (Y, Z)[axis] if b[axis] == 0 else one
    return tuple(b), mul(mul(inv(frame(*a)), seam), frame(*b))


def initial(a):
    route, v = one, (0, 0)
    for axis, length in enumerate(a):
        for _ in range(length):
            v, edge = link(v, axis)
            route = mul(route, edge)
    assert v == a
    return ad(inv(route), i)


wraps = 0
for a in product(range(4), repeat=2):
    for axis in range(2):
        b, P = link(a, axis)
        wraps += b[axis] == 0
        actual = dist2(initial(a), ad(P, initial(b)))
        assert actual == (loss if axis == 1 and b[1] == 0 else 0)
assert wraps == 8

# Initial tree in the two normal directions with a branching trunk.
parents = (0, 1, 1, 2, 3, 3)
edges = (Z, Y, mul(Y, Z), inv(Z), inv(Y), mul(Z, Y))


def rotate(links, sign, wrong_side=False):
    axes, result = [i], []
    for parent, edge in zip(parents, links):
        axis = axes[parent]
        axes.append(ad(inv(edge), axis))
        u = phase(axis, F(5, 13), sign * F(12, 13))
        result.append(mul(edge, u) if wrong_side else mul(u, edge))
    return tuple(result), axes


moved, before = rotate(edges, 1)
back, after = rotate(moved, -1)
assert before == after and edges == back and moved != edges
wrong, _ = rotate(edges, 1, True)
assert rotate(wrong, -1, True)[1] != before
print("axis loss", loss, "bound", 2*d, "smaller-axis control", bad)
print("wrapped edges", wraps, "tree links", len(edges),
      "inverse exact, reversed-side control failed as intended")
