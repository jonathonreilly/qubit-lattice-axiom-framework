"""Finite algebra for AC125. Exact control problems, no Wilson sampling."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import isqrt


def surface(cell, r):
    x, dirs = cell
    return (all(-r <= a <= r + 1 - (i in dirs) for i, a in enumerate(x))
            and any(a in (-r, r + 1) and i not in dirs for i, a in enumerate(x)))


def level(cell):
    x, dirs = cell
    return max(max(-a, a + (i in dirs) - 1) for i, a in enumerate(x))


def cells(k):
    for dirs in combinations(range(4), k):
        for x in product(*(range(-2, 4 - (i in dirs)) for i in range(4))):
            cell = x, dirs
            if level(cell) > 0 or surface(cell, 0):
                yield cell


def boundary(cell):
    x, dirs = cell
    for i in dirs:
        rest = tuple(j for j in dirs if j != i)
        yield x, rest
        yield tuple(a + (j == i) for j, a in enumerate(x)), rest


def solve(rows):
    # Highest pivot first, then increasing variable order.
    pivots = {}
    for a, b in rows:
        while a:
            j = a.bit_length() - 1
            if j not in pivots:
                pivots[j] = a, b
                break
            c, d = pivots[j]
            a, b = a ^ c, b ^ d
        else:
            if b:
                return None
    ans = 0
    for j in sorted(pivots):
        a, b = pivots[j]
        ans |= ((b ^ (ans & a).bit_count()) & 1) << j
    return ans


def grow(marked, seed, cubes):
    found = marked & seed
    while True:
        count = len(found)
        for group in cubes:
            if found & group:
                found.update(marked & group)
        if count == len(found):
            return found


def check_glue():
    # A four-dimensional cubical collar with sides 1,3,5.
    edges = {e: 1 << i for i, e in enumerate(cells(1))}
    faces = set(cells(2))
    cubes = {c: set(boundary(c)) for c in cells(3)}
    inc = {p: sum(edges[e] for e in boundary(p)) for p in faces}
    walls = [{p for p in faces if surface(p, r)} for r in (0, 1, 2)]
    masks = [sum(v for e, v in edges.items() if surface(e, r)) for r in (0, 1, 2)]
    inner = {p for p in faces if level(p) <= 1}
    outer = (faces - inner) | walls[1]
    c_out = [g for c, g in cubes.items() if level(c) == 2 or surface(c, 1)]
    o_edges = sum(v for e, v in edges.items() if level(e) == 2 or surface(e, 1))

    def curvature(bits):
        return {p for p in faces if (inc[p] & bits).bit_count() & 1}

    def pins(r, v):
        return [(bit, int(bool(bit & v))) for bit in edges.values() if bit & masks[r]]

    def equations(domain, target):
        return [(inc[p], int(p in target)) for p in sorted(domain)]

    # One spanning thread and another component starting only at the middle.
    line = sum(edges[((0, -j, 0, 0), (0,))] for j in range(3))
    later = sum(edges[((0, j, 2, 2), (0,))] for j in (2, 3))
    z = line ^ later
    dz = curvature(z)
    w = grow(dz, walls[0], cubes.values())
    t = grow(w & outer, walls[2], c_out)
    restarted = grow(dz & outer, walls[2], c_out)
    assert t & walls[1] and t & walls[2] and t < restarted
    assert (restarted - t) & walls[1]
    assert all(len(g & w) % 2 == 0 for g in cubes.values())
    assert all(len(g & t) % 2 == 0 for g in c_out)
    assert solve(equations(faces, w) + pins(0, z) + pins(2, 0)) is None
    outside = solve(equations(outer, w - t) + pins(2, 0))
    assert outside is not None
    restricted = equations(inner, w) + pins(0, z)
    assert solve(restricted + pins(1, outside)) is None  # no cap
    cap = next(v for v in edges.values() if v & masks[1]
               and curvature(v) & walls[1] == t & walls[1])
    # A second valid cap adds a vertex gauge. It costs more at the seam.
    vertex = (2, 2, 2, -1)
    star = sum(v for e, v in edges.items()
               if v & masks[1] and (vertex, ()) in set(boundary(e)))
    assert star and not (curvature(star) & walls[1])
    penalties = []
    for b in (cap, cap ^ star):
        inside = solve(restricted + pins(1, outside ^ b))
        assert inside is not None
        glued = (inside & ~o_edges) | outside
        assert glued & masks[0] == z & masks[0] and not (glued & masks[2])
        flip = curvature(glued)
        assert flip & outer == (w - t) & outer and not flip & t
        errors = (flip ^ w) & (inner - walls[1])
        assert errors == curvature(b) & (inner - walls[1])
        assert len(errors) <= 6*b.bit_count()
        # Center-valued SU(2) fields. Face costs are 0 or 2.
        for u in (0, cap, line, star, later):
            v = z ^ u
            uu, vv = u ^ glued, v ^ glued
            assert (uu ^ vv, uu ^ glued, vv ^ glued) == (z, u, v)
            assert curvature(v) & t == curvature(vv) & t
            action = lambda x, y: 2*(len(curvature(x)) + len(curvature(y)))
            diff = abs(action(u, v) - action(uu, vv))
            assert diff <= 24*b.bit_count()
            penalties.append(diff)
    assert max(penalties) > 0
    print("spanning faces, with false restart, cap size, max cost change",
          len(t), len(restarted), cap.bit_count(), max(penalties))


def check_cut():
    # C=1, epsilon=1/4. If no cheap cut then a^2>t/4 and r^3 a>t^2/16.
    # All t' from 1 up to t-a are then allowed by the decrement alone.
    for n in (2, 4, 8):
        upper = 16*(2*n)**3
        r = 2*n
        while upper and r < 100*n:
            upper = max(0, max(t - max(isqrt(t//4), t*t//(16*r**3)) - 1
                               for t in range(1, upper+1)))
            r += 1
        assert not upper and 3*n < r < 100*n
        print("inner radius, first impossible no-cut endpoint", n, r)
    # Without a decrement the constant t=100, a=10 never gives such a cut.
    assert all(16*r**3*10 > 100**2 and 4*10**2 > 100 for r in range(4, 400))


def check_controls():
    signs = [-1, 1]
    for r in [Q(1, 2), Q(1)] + [1-Q(1, 2**k) for k in range(2, 10)]:
        joint = {(x, a, y): (1+r*x*a)*(1+r*a*y)/8 for x, a, y in product(signs, repeat=3)}
        for (x, a, y), mass in joint.items():
            assert mass == 2*sum(joint[x, a, t] for t in signs)*sum(joint[t, a, y] for t in signs)
        assert sum(x*y*p for (x, a, y), p in joint.items()) == r*r
    for p in (Q(1, 2), Q(1, 2**64)):
        assert sum(m*(i-p)**2 for i, m in enumerate((1-p, p)))/(p*(1-p)) == 1
    # A small weight of a slower eigenvector changes which term dominates.
    weight = Q(1, 2**36)
    fast, slow = Q(1, 2), Q(63, 64)
    assert weight*slow < fast and weight*slow**64 > fast**64
    print("visible positive, closing and zero rates, hidden bit and late wait passed")


if __name__ == "__main__":
    check_glue()
    check_cut()
    check_controls()
