"""SP40. Exact finite diagnostics only, no Wilson samples."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import isqrt


def mul(a, b):
    t, x, y, z = a
    u, v, w, s = b
    return (t*u-x*v-y*w-z*s, t*v+x*u+y*s-z*w,
            t*w+y*u+z*v-x*s, t*s+z*u+x*w-y*v)


def scale(a, k):
    return tuple(k*x for x in a)


def add(*args):
    return tuple(map(sum, zip(*args)))


def inv(a):
    return (a[0], *scale(a[1:], -1))


def conjugate(a, b):
    return mul(mul(a, b), inv(a))


def bracket(a, b):
    return add(mul(a, b), scale(mul(b, a), -1))


def unit(n, x, y, z):
    q = x*x+y*y+z*z
    a = tuple(Q(i, n*n+q) for i in (n*n-q, 2*n*x, 2*n*y, 2*n*z))
    assert mul(a, inv(a)) == (1, 0, 0, 0)
    return a


# A single face inserted into the current word. For the adjoint,
# Ad_(1+h) v - v = h v + v h* + h v h*. The scalar h part is quadratic.
p, tail = unit(5, 3, 4, -2), unit(3, -1, 1, 2)
v = (0, 2, -1, 1)
for sign in (1, -1):
    for n in (7, 32, 129):
        q = unit(n, 1, -3, 2)
        if sign < 0:
            q = inv(q)
        old = conjugate(mul(p, tail), v)
        new = conjugate(mul(mul(p, q), tail), v)
        inc = add(new, scale(old, -1))
        rot = conjugate(p, q)
        h = add(rot, (-1, 0, 0, 0))
        linear = bracket(rot, old)
        remainder = add(scale(old, 2*h[0]), mul(mul(h, old), inv(h)))
        assert inc == add(linear, remainder)
        assert inc != add(bracket(rot, v), remainder)  # erase current word
        assert inc != add(scale(linear, -1), remainder)
        assert sum(x*x for x in h) == -2*h[0]
print("Adjoint increments agree for both signs. Erasing the current word or reversing the sign fails.")


def bit_path(endpoint, side):
    y = [0]*4
    for bit in reversed(range(side.bit_length()-1)):
        length = 1 << bit
        for axis, coordinate in enumerate(endpoint):
            if coordinate & length:
                for _ in range(length):
                    yield length, (tuple(y), axis)
                    y[axis] += 1
    assert tuple(y) == endpoint


def plain_path(endpoint):
    y = [0]*4
    side = 1 << (max(endpoint, default=0).bit_length())
    for axis, coordinate in enumerate(endpoint):
        for _ in range(coordinate):
            yield side//2, (tuple(y), axis)
            y[axis] += 1


for side in (4, 8, 16):
    counts = Counter(key for x in product(range(side), repeat=4) for key in bit_path(x, side))
    by_length = Counter(l for l, key in counts)
    assert all(count <= (2*l)**4 for (l, key), count in counts.items())
    assert all(num <= 4*(side//l)**4*l for l, num in by_length.items())
    # Every coordinate in the full grid has mean (side-1)/2.
    assert sum(counts.values()) == 2*(side-1)*side**4
    print("Grid", side, "link-level pairs", len(counts), "occurrences", sum(counts.values()))
# A coordinate-ordered path need not have dyadic transverse coordinates.
# Give all endpoints on the upper half in axis 3 the same nominal last segment scale.
n = 16
bad = set()
for x in product(range(n), repeat=4):
    if x[3] >= n//2:
        bad.update(e for l, e in plain_path(x) if e[1] == 3 and e[0][3] < n//2)
assert len(bad) > 4*(n//(n//2))**4*(n//2)
print("Coordinate-order substitution violates the coarse link-count bound:", len(bad))


def powers(a, high_only=False):
    # Exponents add under products. Variable choices are those of (3).
    R, u, d, L, h = 2*a/3, a/2, Q(39,106), Q(38,53), Q(6,53)
    H, B = 3-2*a, Q(46,53)-a
    gamma = Q(46 if high_only else 34, 53)
    b = gamma-a
    costs = {
        "outer": max(1-a, 1+R-2*a, 3-3*a),
        "suffix": H+max(-Q(3,4), -1, -a),
        "core_real": H+max(d, L/2, L+gamma-1)-a,
        "core_div": H-2+u+max(5*d/4, 3*L/4+gamma-Q(1,2)),
        "contractions": H+max(-2+2*d, -2+d/2+L, d-a),
        "seam_tail": H-a/3+max(-L/2,gamma-1),
        "seam_res": H+max(-2*d, L-4*a/3),
        "seam_phase": H-2+u+max(0,L-a/3)+max(0,2*L-a),
        "path_square": max(1-2*a, B+1+2*R-2*a, 2*B+2*R-a, 2*B+max(0,3*R-2*a)),
        "row_square": 1+max(1-2*a, B+Q(1,2)-2*a, 2*B-a, 2*B+max(-1,R-2*a)),
        "path_correction": max(2-2*a,R-1-a),
        "row_correction": Q(1,2)+max(1-2*a,-1-a),
        "row_res": Q(3,2)-a+max(b+h,B-h),
        "path_V": 2+b-4*a/3,
        "path_U": max(2-2*a+max(0,b+a/3),5*a/12-a/2),
        "cubic": H+max(-1,-a),
    }
    return costs


a0, a1 = Q(60,53), Q(51,40)
for a in (a0, a0+Q(1,10000), a1):
    costs = powers(a)
    top = max(costs.values())
    print("lambda power", a, "largest relative power", top, "at",
          ",".join(k for k, v in costs.items() if v == top))
    assert top <= 0 and (a == a0 or top < 0)
print("At lower endpoint", "near divergence", powers(a0)["core_div"],
      "phase", powers(a0)["seam_phase"], "row residual", powers(a0)["row_res"])
assert powers(a0-Q(1,10000))["path_V"] > 0
assert powers(a0, True)["seam_tail"] > 0 and powers(a0, True)["path_V"] > 0
assert Q(3,2)+Q(46,53)-2*a0 > 0  # dropping the row split
# For a scalar spike with second norm b the fourth norm is strictly larger.
B, b = Q(1,2**14), Q(1,2**26)  # m=2**53 at a0
prob = (b/B)**2
assert prob*B**2 == b**2 and prob*B**4 > b**4
ratio = isqrt(int(B/b))
assert b**4 * ratio**4 == prob*B**4
print("High-only replacement costs", powers(a0, True)["path_V"],
      "in path_V. Spike fourth/second norm ratio", ratio)
