"""MW46 finite checks, exact arithmetic. No Wilson trajectory or imported log."""
from collections import Counter
from fractions import Fraction as F
from itertools import product


def boundary(side):
    # One enlargement width. Every noninterior parent is subdivided.
    pending = [(0,) * 4]
    t = side
    counts = []
    while pending:
        counts.append(len(pending))
        if t == side:
            assert len(pending) == 1
        else:
            m = side // (2 * t)
            assert len(pending) == 16 * (m**4 - max(m - 2, 0)**4)
        assert len(pending) * t**3 <= 16 * side**3
        if t == 1:
            break
        pending = [tuple(a + j * (t // 2) for a, j in zip(x, z))
                   for x in pending if min(*x, *(side-t-a for a in x)) < t
                   for z in product(range(2), repeat=4)]
        t //= 2
    # Stabilizing all through the top corner pays the full matrix difference.
    assert counts[-1] > 8 * side**3
    return counts


def reflected(l, d):
    h = l * d

    def potential(x, z):
        return F(x, h**2) + F(x*x-z*z, h**3)

    def curl(x, z):
        return potential(x+1, z) - potential(x, z)

    # Two spectator directions give l^2 copies, cancelling the weight l^(-2).
    xsum, ysum, wrong = F(0), F(0), F(0)
    for x, z in product(range(l), repeat=2):
        assert sum(potential(x+k, z) + potential(x, z+k)
                   for k in [-1, 1]) == 4 * potential(x, z)
        xsum += curl(x, z)
        ysum -= curl(-x-1, z)
        wrong -= curl(-x, z)
    assert xsum == F(1, d**2) + F(1, d**3)
    assert xsum + ysum == F(2, d**3)
    assert wrong != ysum
    return (xsum + ysum) * d**2


def path_check(m):
    levels = [1 << j for j in range(m.bit_length()-2)]
    data = Counter()
    paths = 0
    choices = [list(product(range(d, 2*d), range(2*d))) for d in levels]
    for choices_i in product(*choices):
        path = [(0, 0)]
        for col, height in list(choices_i) + [(m//2, choices_i[-1][1])]:
            x, h = path[-1]
            path.extend((z, h) for z in range(x+1, col+1))
            step = 1 if height > h else -1
            path.extend((col, z) for z in range(h+step, height+step, step))
        path.extend([(m-x, y) for x, y in path[-2::-1]])
        assert path == [(m-x, y) for x, y in reversed(path)]
        assert all(0 <= x <= m and 0 <= y < m//2 for x, y in path)
        for a, b in zip(path, path[1:]):
            assert abs(b[0]-a[0]) + abs(b[1]-a[1]) == 1
            data[tuple(sorted((a, b)))] += 1
        paths += 1
    sq = sum(F(n, paths)**2 for n in data.values())
    assert 2 <= sq < m
    return paths, sq


def strip():
    # Unit complex subgroup. The two independent ends can be real rotations.
    ends = [(F(3, 5), F(s*4, 5)) for s in [1, -1]]
    norm2 = lambda a, b: sum((x-y)**2 for x, y in zip(a, b))
    cut = (1, 0)
    pairs = list(product(ends, repeat=2))
    double = sum(norm2(x, y) for x, y in pairs) / 4
    twice_single = sum(norm2(x, cut) for x in ends)
    assert double == twice_single - 2 * norm2((F(3, 5), 0), cut)
    # Illegal common connector chosen after reading both ends.
    leaked = sum(norm2(x, x if x == y else cut) for x, y in pairs) / 2
    assert leaked < double <= twice_single
    return double, twice_single, leaked


def powers(p, b, c, z=F(0), reflected_strip=True):
    n = p-b
    f = F(1, 2) if reflected_strip else F(1)
    return (2*(p-c)+z+n+b/2-1, (2+f)*n+c-b-1,
            z+2*n+b/2-1, (3+f)*n-1, 3*n-1)


if __name__ == '__main__':
    print('Whitney children', boundary(16))
    print('D^2 times signed harmonic sum',
          *(reflected(11, d) for d in [4, 8, 16, 32]))
    print('slab path count, squared inclusion', *path_check(16))
    print('double, twice single, leaked connector', *strip())
    rows = [(F(47, 42), F(5, 6), F(1), '-5/84 -5/42 -1/84 0 -1/7'),
            (F(23, 20), F(1), F(1), '-1/20 -5/8 -1/5 -19/40 -11/20'),
            (F(5, 4), F(1), F(23, 20), '-1/20 -9/40 0 -1/8 -1/4')]
    for idx, (p, b, c, expected) in enumerate(rows):
        got = powers(p, b, c)
        assert got == tuple(map(F, expected.split()))
        print('p =', p, '   upper powers', *got)
        # Affine exponents on the closed slack triangle, including worst edge.
        for delta in [F(0), F(1, 100)]:
            for eta in [F(0), delta/10]:
                slacks = powers(p-(delta if idx != 1 else 0), b-eta, c,
                                eta, reflected_strip=(idx == 0))
                assert max(slacks) <= 0
                if delta:
                    assert max(slacks) < 0
    assert powers(F(5, 4), F(1), F(1))[0] == F(1, 4)
    assert powers(F(47, 42), F(5, 6), F(1), reflected_strip=False)[3] == F(1, 7)
    print('single-return and absolute-strip adverse powers', F(1, 4), F(1, 7))
