"""Finite exact controls for SR225. No stochastic data or Wilson spectral input."""
from fractions import Fraction as F
from itertools import permutations, product
from math import isqrt


def signed_permutations():
    for axes in permutations(range(3)):
        for signs in product((-1, 1), repeat=3):
            yield axes, signs


def act(h, pt, side):
    axes, signs = h
    return tuple((s * pt[a]) % side for a, s in zip(axes, signs))


def minus(x, y, side):
    return tuple((a - b) % side for a, b in zip(x, y))


def canonical(points, side):
    return min(tuple(sorted(minus(x, origin, side) for x in points))
               for origin in points)


def generic(points, side):
    """Test the cyclic matching test (3) directly using minimal containing arcs."""
    r, d = len(points), isqrt(side)
    for j, k, sign, perm in product(range(3), range(3), (-1, 1), permutations(range(r))):
        if j == k and ((sign == 1 and perm == tuple(range(r)))
                       or (sign == -1 and perm == (1, 0))):
            continue
        delta = sorted((points[a][j] - sign * points[perm[a]][k]) % side
                       for a in range(r))
        gaps = [y - x for x, y in zip(delta, delta[1:] + [side + delta[0]])]
        if side - max(gaps) <= 2 * d:
            return False
    for j in range(3):
        if any((x[j] - y[j]) % side <= 10 * d
               for x, y in permutations(points, 2)):
            return False
    return True


def sign_orbit(points, side):
    """Independent stationary fair site signs with common one-step ratio 3/5."""
    hset = list(signed_permutations())
    r = len(points)
    assert generic(points, side)
    assert len(hset) == 48
    # Independent sign monomials are orthonormal by their sets of sites.
    # Average each transformed orbit against the reference normalized orbit.
    orbit = set()
    overlaps = 0
    for h in hset:
        transformed = [act(h, x, side) for x in points]
        orbit.add(canonical(transformed, side))
        for y in transformed:
            overlaps += {minus(x, y, side) for x in transformed} == set(points)
    norm2 = F(overlaps, len(hset))
    expected = F(1 + (r == 2), 48)
    assert norm2 == expected == F(1, len(orbit))
    for t in (0, 1, 5):
        assert norm2 * (F(3, 5)**r)**t == expected * (F(3, 5)**t)**r
    print(f"r={r} distinct orbits under translations {len(orbit)}"
          f", scalar squared norm {norm2}")


def energy_selector(r):
    """Translation Fourier modes on the cyclic group of order four."""
    # Distinct transfer values in two positive bands, plus a collapsing value.
    x = [F(1, 4), F(3, 5), F(999, 1000)]
    p = [[1, 4, 1, 4], [2, 1, 4, 1], [1, 1, 3, 1]]
    p = [[F(a, 24) for a in row] for row in p]
    assert sum(map(sum, p)) == 1
    # Direct count at total momentum zero, against powers of one transfer.
    def transfer(j):
        return x[j // 4]

    def weight(j):
        return p[j // 4][j % 4]

    mass, moments = F(0), [F(0)] * 4
    for a in product(range(12), repeat=r):
        if sum(a) % 4:
            continue
        e, w = F(1), F(4)
        for j in a:
            e *= transfer(j)
            w *= weight(j)
        for k in range(4):
            moments[k] += w * e**k
        if F(1, 2)**r < e < F(2, 3)**r:
            mass += w
    for t in range(4):
        q = [sum(weight(j) * transfer(j)**t * [1, 0, -1, 0][(j * y) % 4]
                 for j in range(12)) for y in range(4)]
        assert sum(v**r for v in q) == moments[t]
    assert mass >= sum(p[1])**r
    print(f"r={r} positive band {mass}, lower {sum(p[1])**r}")


if __name__ == "__main__":
    shape = [(0, 0, 0), (4100, 5300, 7120), (11900, 16700, 20303),
             (25500, 29701, 34107)]
    for degree in (2, 4):
        sign_orbit(shape[:degree], 50000)
        energy_selector(degree)
