"""Finite quaternion and polynomial checks for DW136. No Wilson sampling."""
from itertools import product
from math import comb, dist, sqrt
from random import Random

SEED = Random(13136143)
ONE = (1.0, 0.0, 0.0, 0.0)
FIELD = {}
B = 11


def mul(q, p):
    a, b, c, d = q
    e, f, g, h = p
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def inv(q):
    return (q[0], -q[1], -q[2], -q[3])


def mean(seq):
    items = list(seq)
    return tuple(sum(xs) / len(items) for xs in zip(*items))


def line(point, axis, length):
    """Transport through positive links on the finite patch."""
    point = list(point)
    q = ONE
    for _ in range(length):
        key = tuple(point), axis
        if key not in FIELD:
            x = [SEED.gauss(0.0, 1.0) for _ in range(4)]
            norm = sqrt(sum(u*u for u in x))
            FIELD[key] = tuple(u/norm for u in x)
        q = mul(q, FIELD[key])
        point[axis] += 1
    return q


def attach(left, a, right):
    return mul(mul(left, a), inv(right))


def rails(y, z, dy, dz, reverse=False):
    def path(x):
        if reverse:
            return mul(line((x, y, z), 2, dz), line((x, y, z+dz), 1, dy))
        return mul(line((x, y, z), 1, dy), line((x, y+dy, z), 2, dz))
    return path(0), path(B)


def shift(y, z, dy, dz, a, reverse=False):
    l, r = rails(y, z, dy, dz, reverse)
    return attach(l, a, r)


def square(y, z, s):
    return mean(shift(y, z, i, j, line((0, y+i, z+j), 0, B))
                for i, j in product(range(s), repeat=2))


def endpoint_price(y, z, dy, dz):
    return sum(dist(a, b) for a, b in zip(rails(y, z, dy, dz),
                                         rails(y, z, dy, dz, True)))


def raise_end(h2, h4, jump):
    """Compare a straight raised run with the s=4 narrow run."""
    heights = [0, h2] + [h2]*(jump-2) + [h4]*(4-jump)
    heights += [h4]*(B-8) + heights[::-1]
    q = ONE
    old = 0
    for x, h in enumerate(heights + [0]):
        v = line((x, 0, min(old, h)), 2, abs(old-h))
        q = mul(q, v if h >= old else inv(v))
        if x < B:
            q = mul(q, line((x, 0, h), 0, 1))
        old = h
    raised = shift(0, 0, 0, h4, line((0, 0, h4), 0, B))
    bound = 0.0
    for start in (0, B-4):
        bound += dist(mul(line((start, 0, 0), 2, h4),
                          line((start, 0, h4), 0, 4)),
                      mul(line((start, 0, 0), 0, 4),
                          line((start+4, 0, 0), 2, h4)))
        for x in range(start, start+4):
            h = heights[x]
            bound += dist(mul(line((x, 0, 0), 2, h), line((x, 0, h), 0, 1)),
                          mul(line((x, 0, 0), 0, 1), line((x+1, 0, 0), 2, h)))
    assert dist(raised, q) <= bound + 1e-12
    return q, raised


def main():
    pairs = [raise_end(*args) for args in product(range(2), range(4), (2, 3))]
    # The shared central path has uniform height under the exact mixture.
    assert dist(mean(p for _, p in pairs),
                mean(shift(0, 0, 0, j, line((0, 0, j), 0, B))
                     for j in range(4))) < 1e-12
    defects = []
    for s in (1, 2, 4):
        sub = mean(shift(0, 0, a, b, square(a, b, s))
                   for a, b in product((0, s), repeat=2))
        full = square(0, 0, 2*s)
        price = sum(endpoint_price(a, 0, i, b)
                    for a, b in product((0, s), repeat=2)
                    for i in range(s))/(4*s)
        defects.append(dist(sub, full))
        assert defects[-1] <= price + 1e-12
        # Compare across a long y step by concatenating the two y rails.
        direct = shift(0, 0, 6, 0, square(6, 0, s))
        expanded = mean(shift(0, 0, i+6, j, line((0, i+6, j), 0, B))
                        for i, j in product(range(s), repeat=2))
        assert dist(direct, expanded) < 1e-12
    assert max(defects) > 1e-4  # Dropping endpoint comparisons is false.
    for p in (1, 2, 9, 40):
        c = [comb(2*h, h)/4**h for h in range(p)]
        for r in (0.0, 0.13, 0.4, 0.8, 1.0):
            v = 1-r*r
            tangential = sum(a*v**h for h, a in enumerate(c))
            radial = tangential - 2*r*r*sum(h*c[h]*v**(h-1) for h in range(1, p))
            assert abs(radial - (2*p-1)*c[-1]*v**(p-1)) < 1e-12
            assert 0 <= 1-r*tangential + 1e-13 <= v**p+2e-13
        assert sum(c) <= 2*sqrt(p)
    assert sum(c) > 2  # Uniform first derivative independent of p fails at zero.
    print("square endpoint discrepancies", [round(x, 8) for x in defects])
    print("radial multiplier at zero, p=40", round(sum(c), 8))


if __name__ == "__main__":
    main()
