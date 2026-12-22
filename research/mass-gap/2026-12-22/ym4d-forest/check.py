"""Exact, single-process diagnostics for the forest KP estimate. Prints aggregates only."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import floor


def cube_checks():
    vertices = tuple(product(range(2), repeat=3))
    edges = tuple((p, q) for p, q in combinations(vertices, 2)
                  if sum(a != b for a, b in zip(p, q)) == 1)
    corners = [(axis, side, v) for axis in range(3) for side in range(2)
               for v in vertices if v[axis] == side]

    def classes(labels):
        parents = {point: point for point in labels}

        def root(point):
            while point != parents[point]:
                point = parents[point]
            return point

        def join(left, right):
            left, right = root(left), root(right)
            if left == right:
                return False
            parents[left] = right
            return True

        return root, join

    tested = 0
    for bits in range(1 << len(edges)):
        _, join_sites = classes(vertices)
        fixed = {edge for i, edge in enumerate(edges) if bits & (1 << i)}
        if not all(join_sites(p, q) for p, q in fixed):
            continue
        root, join = classes(corners)
        for p, q in edges:
            faces = [(a, p[a]) for a in range(3) if p[a] == q[a]]
            if (p, q) in fixed:
                for face in faces:
                    join((*face, p), (*face, q))
            else:
                for site in (p, q):
                    join((*faces[0], site), (*faces[1], site))
        loops = len({root(c) for c in corners})
        assert Q(2**loops, 2**(12-len(fixed))) == Q(1, 16)
        tested += 1
    assert tested == 2656
    types = [set(zip(axes, signs)) for axes in combinations(range(3), 2)
             for signs in product((-1, 1), repeat=2)]
    assert sum(a.isdisjoint(b) for a, b in combinations(types, 2)) == 30
    moment = Q(1)
    for j in range(1, 6):
        moment *= Q(2*j-1, 2*j+2)
        if j == 1:
            assert moment == Q(1, 4)
    assert moment == Q(21, 512)
    print(f"Cube index contraction: {tested} forests, integral 1/16 in every case; 30 cube pairs per fixed link.")


def cut_checks(periods):
    """Probe all local contacts at selected holes, including near the coordinate seams."""
    from functools import lru_cache
    cycle = (0, 2, 3, 1)

    def moved(z, axis, step):
        p = list(z)
        p[axis] = (p[axis] + step) % periods[axis]
        return tuple(p)

    def colour(z, axis):
        value = axis
        for j in range(4):
            if z[j] % 2:
                value ^= cycle[j ^ axis]
        return value

    @lru_cache(maxsize=8192)
    def cut_index(z, axis):
        tag = 0
        phase = Q(axis, 4)
        for j, length in enumerate(periods):
            if j == axis:
                continue
            n, k = length // 2, z[j] // 2
            negative = next(a for a in range(3) if (n-2*a+periods[axis]) % 3 == 0)
            tag += k - 2*min(k, negative)
            phase -= Q(z[j], length)
        target = periods[axis]*phase-Q(1, 2)
        residue = tag % 3
        lo = residue + 3*floor((target-residue)/3)
        return (lo if target-lo <= lo+3-target else lo+3) % periods[axis]

    @lru_cache(maxsize=8192)
    def bad(face):
        return any(colour(p, i) == 0 and p[i] == cut_index(p, i)
                   for p, i in boundary(face))

    def boundary(face):
        z, i, j = face
        return ((z, i), (z, j), (moved(z, j, 1), i), (moved(z, i, 1), j))

    def incident(edge):
        z, i = edge
        for j in range(4):
            if j != i:
                axes = min(i, j), max(i, j)
                yield (z, *axes)
                yield (moved(z, j, -1), *axes)

    @lru_cache(maxsize=8192)
    def fixed_in_cube(base, axes):
        fixed = 0
        for axis in axes:
            j, k = [a for a in axes if a != axis]
            for dj, dk in product((0, 1), repeat=2):
                start = moved(moved(base, j, dj), k, dk)
                if colour(start, axis) == 0 and start[axis] != cut_index(start, axis):
                    fixed += 1
        assert 2 <= fixed <= 3
        return fixed

    def excluded_words(z, axis):
        count = 0
        for j, k in combinations((a for a in range(4) if a != axis), 2):
            axes = tuple(sorted((axis, j, k)))
            for dj, dk in product((0, -1), repeat=2):
                base = moved(moved(z, j, dj), k, dk)
                count += 2 * 5 * fixed_in_cube(base, axes)
        return count

    holes = 0
    for i in range(4):
        grid = [(0,) if j == i else (0, 1, length-2, length-1)
                for j, length in enumerate(periods)]
        for z in product(*grid):
            if colour(z, i) != 0:
                continue
            p = list(z)
            p[i] = cut_index(z, i)
            root = tuple(p)
            assert excluded_words(root, i) == 240
            assert 240 <= excluded_words(root, (i+1) % 4) <= 360
            holes += 1
            for face in incident((root, i)):
                assert bad(face)
                for edge in boundary(face):
                    if colour(*edge) == 0:
                        continue
                    neighbours = list(incident(edge))
                    assert sum(map(bad, neighbours)) == 1
                    for good in neighbours:
                        if not bad(good):
                            assert sum(any(map(bad, incident(e))) for e in boundary(good)) <= 2
    print(f"Cut contacts on {periods}: {holes} hole stars and {2*holes} rooted twelve-step deletion counts passed.")


def prices(x):
    d = 1-25*x*x
    assert d > 0
    ordinary = 2*(4*x**4 + 168*x**6 + 1428*x**8 + 67524*x**10 + 1636214*x**12/d)
    neutral = 2*(24*x**6 + 4*x**8 + 360*x**10 + 5114*x**12 + 804974*x**14/d)
    marked = 4*x**4 + 712*x**8 + 27010*x**10 + 515800*x**12 + 4*804974*x**14/d
    cube = 48*x**6
    first, middle = ordinary-cube, 2*ordinary-cube
    return ordinary, neutral, marked, first, middle


def bessel_bounds(beta):
    t = beta**2 / 4
    low_num = 1 + t/3 + t*t/24
    high_num = low_num + t**3/360/(1-t/24)
    low_den = 1 + t/2 + t*t/12 + t**3/144
    high_den = 1 + t/2 + t*t/12 + t**3/144/(1-t/20)
    return beta/4*low_num/high_den, beta/4*high_num/low_den


def scalar_checks():
    moments = [1, 6, 70, 1164, 23734]
    square = [1764, -1512, 408, -36, 1]
    m5 = sum((36*s - (square[j-1] if j else 0))*m for j, (s, m) in enumerate(zip(square, moments)))
    assert m5 == 585720
    assert 4 + m5 + sum(a*b for a, b in zip([-6250, 15625, -6250, 875, -50], moments)) == 67524
    assert 170+1440+1584+480+1440 == 5114

    def six_arc_bound(r, counts):
        return 6*5**r + 16*sum((r-i)*5**(r-i-1)*m for i, m in enumerate(counts, 2))

    assert six_arc_bound(6, [4, 168, 1428, 67524]) == 1636214
    assert six_arc_bound(6, [0, 24, 4, 360]) == 128950
    assert six_arc_bound(7, [0, 24, 4, 360, 5114]) == 804974
    x, s, v = Q(24, 125), Q(9, 1250), Q(251, 25000)
    a, b = Q(719, 100000), Q(1, 100000)
    S, Z, H, first, middle = prices(x)
    assert S < Q(14693, 100000) and Z < Q(4394, 10**6) and H < Q(13684, 10**6)
    plant = Z+first*H/(1-middle)
    assert plant < Q(719, 100000) < s
    assert 1-23*v > Q(3, 4) and 720*x**12 > Q(1, 10**6)
    assert plant-720*x**12 < Q(7189, 10**6) < a
    assert Z+middle*H/(1-middle) < Q(1003, 100000) < v
    c = a+b
    charge = 2*c+s+v-Q(3, 10)*(c+s)
    assert charge == Q(683, 25000)
    low_price = x*(1-charge+charge**2/2-charge**3/6)
    high_price = low_price+x*charge**4/24
    assert bessel_bounds(Q(76532, 100000))[1] < Q(1868253, 10**7) < low_price
    assert high_price < Q(1868257, 10**7) < bessel_bounds(Q(76533, 100000))[0]
    _, Z, H, first, middle = prices(Q(97, 500))
    assert first > Q(19, 100) and middle > Q(2, 5) and Z > Q(11, 2000) and H > Q(2, 125)
    assert Q(1440, 5**12) < Q(1, 100000) and Q(12, 5)*Q(21, 2000)+Q(2, 125)-Q(17, 10**6) > Q(1, 25)
    print("Exact scalar comparisons passed: rooted sum < 7189/1000000 < a = 719/100000, b = 1/100000.")
    print("Endpoint enclosed strictly between 76532/100000 and 76533/100000; charged test fails at 4/5.")


if __name__ == '__main__':
    cube_checks()
    for torus in [(26,)*4, (26, 28, 30, 52)]:
        cut_checks(torus)
    scalar_checks()
