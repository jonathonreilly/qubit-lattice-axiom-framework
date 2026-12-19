"""Exact finite tests for row 2122. Run from any directory with Python 3."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial


def torus_star(periods):
    """Read the four corners of each positive plaquette incident to the origin."""
    origin = (0, 0, 0, 0)

    def shift(site, axis, step):
        target = list(site)
        target[axis] = (target[axis] + step) % periods[axis]
        return tuple(target)

    spokes = {shift(origin, axis, sign): 2 * axis + index
              for axis in range(4) for index, sign in enumerate((1, -1))}
    assert len(spokes) == 8
    adjacent = [set() for _ in range(8)]
    diagonal_sites = set()
    for mu, nu in combinations(range(4), 2):
        for u, v in product((0, -1), repeat=2):
            base = shift(shift(origin, mu, u), nu, v)
            mu_corner = shift(base, mu, 1)
            face = (base, mu_corner, shift(mu_corner, nu, 1), shift(base, nu, 1))
            i = face.index(origin)
            a = spokes[face[(i - 1) % 4]]
            b = spokes[face[(i + 1) % 4]]
            assert b not in adjacent[a]
            adjacent[a].add(b)
            adjacent[b].add(a)
            diagonal_sites.add(face[(i + 2) % 4])
    assert len(diagonal_sites) == 24
    assert all(row == {b for b in range(8) if a // 2 != b // 2}
               for a, row in enumerate(adjacent))
    return adjacent


def marked_cycles(adjacent):
    """Fix oriented first edge 0 -> 2. Each undirected marked cycle has one reading."""
    counts = [0] * 9

    def extend(end, used):
        length = len(used)
        if length >= 3 and 0 in adjacent[end]:
            counts[length] += 1
        for nxt in adjacent[end]:
            if nxt not in used:
                extend(nxt, used | {nxt})

    extend(2, {0, 2})
    return counts[3:]


def inclusion_exclusion(j):
    """Arrange j-2 internal spokes, excluding the two bad ends and two opposite pairs."""
    k = j - 2
    total = 0
    for ends in range(3):
        for pairs in range(3):
            free = k - ends - 2 * pairs
            if free >= 0:
                choices = comb(2, ends) * comb(2, pairs) * 2**pairs
                choices *= comb(6 - ends - 2 * pairs, free)
                choices *= factorial(k - ends - pairs)
                total += (-1)**(ends + pairs) * choices
    return total


def ratio_bounds(beta, depth=7):
    """R_n=I_(n+1)/I_n=beta/(2(n+1)+beta R_(n+1)), with 0<R_D<beta/(2D+2)."""
    lower, upper = Q(0), beta / (2 * depth + 2)
    for n in range(depth - 1, 0, -1):
        lower, upper = (beta / (2*n + 2 + beta*upper),
                        beta / (2*n + 2 + beta*lower))
    return lower, upper


M_LO = Q(793700525, 10**9)
M_HI = Q(793700526, 10**9)


def cycle_test(r, m, counts):
    return sum(2 * count * r**(j-1) * m**(j-2)
               for j, count in enumerate(counts, 3))


def test_bounds(beta, counts):
    lo, hi = ratio_bounds(beta)
    return cycle_test(lo, M_LO, counts), cycle_test(hi, M_HI, counts)


def enclosing_grid(lo, hi, denominator):
    return (lo.numerator * denominator // lo.denominator,
            -((-hi.numerator * denominator) // hi.denominator))


def coarse_endpoint_checks(counts):
    """Short outward-rounded Horner bounds used in the written certificate."""
    for beta, z, upper in [(Q(499, 500), Q(19035, 100000), True),
                           (Q(999, 1000), Q(19043, 100000), False)]:
        r_lo, r_hi = ratio_bounds(beta)
        if upper:
            assert r_hi < Q(1199, 5000)
            assert Q(1199, 5000) * Q(127, 160) < z
        else:
            assert Q(4799, 20000) < r_lo
            assert z < Q(4799, 20000) * Q(50, 63)
        p = Q(counts[-1])
        steps = []
        for c in reversed(counts[:-1]):
            term = c + z * p
            n, m = enclosing_grid(term, term, 1000)
            p = Q(m if upper else n, 1000)
            steps.append(m if upper else n)
        r = Q(1199, 5000) if upper else Q(4799, 20000)
        bound = 2 * r * z * p
        assert (bound < 1) if upper else (bound > 1)
        print(f"beta {beta}: Horner thousandths {steps}, bound {bound}")


def main():
    counts = marked_cycles(torus_star((4, 4, 4, 4)))
    assert marked_cycles(torus_star((6, 6, 6, 6))) == counts
    assert counts == [inclusion_exclusion(j) for j in range(3, 9)]
    assert counts[0] == 4
    assert M_LO**3 < Q(1, 2) < M_HI**3
    print("4^4 and 6^4, cycle lengths 3 through 8:", *counts)
    for beta in (Q(7, 10), Q(4, 5), Q(1)):
        lo, hi = test_bounds(beta, counts)
        left, right = enclosing_grid(lo, hi, 10**6)
        print(f"beta {beta}: {left}/1000000 < test < {right}/1000000")
    left, right = 0, 2 * 10**6
    while right - left > 1:
        middle = (left + right) // 2
        lo, hi = test_bounds(Q(middle, 10**6), counts)
        if hi < 1:
            left = middle
        elif lo > 1:
            right = middle
        else:
            raise ArithmeticError("rational intervals do not separate the grid point")
    print(f"threshold between {left}/1000000 and {right}/1000000")
    coarse_endpoint_checks(counts)


if __name__ == "__main__":
    main()
