"""UT34H arithmetic and finite geometry checks. No Wilson simulation."""
from collections import Counter
from fractions import Fraction as F
from itertools import product


def powers():
    # Exponents of lambda, e.g. the support cutoff is lambda**v.
    V, u, L = F(3, 4), F(5, 8), F(1, 5)
    assert max((V-3)/2, V-2, -F(3, 2)) == -F(9, 8)
    assert V-F(3, 4)-1 == -1  # first iteration using sqrt(lambda)
    for v, inner, odd in [(V, u, False), (F(11, 15), u, False),
                          (F(5, 8), F(1, 2), True)]:
        costs = (-1-L/2, -F(9, 8), v-1-3*inner/2, v-2,
                 (-2 if odd else -F(3, 2))*v)
        assert max(costs) == -F(11, 10)
        assert 2-4*v <= -F(1, 2)
        if odd:
            assert -3*v/2 > -F(11, 10)  # the unaggregated row cost fails
    # D tail, signed Taylor errors, rotating inner row, coefficient sum.
    assert max(-L, 4*L-1, 3*L-1, 4*L+max(-3*u/2, L/2-1)) == -F(1, 10)
    assert 3*F(7, 5) == F(21, 5)
    assert 3*F(13, 10)+F(1, 4) < F(21, 5) and F(1, 4) > F(5, 24)
    print("rational powers OK, odd-row gain necessary at the shorter margin")


def orders():
    # Two levels of the high-moment estimate, including angular rounding.
    for J in (10**8, 10**10, 10**12, 10**14):
        p = max(4, J//10**6)
        p += p % 2
        for _ in range(2):
            angular = p + ((2-p) % 4)
            assert p <= angular <= 2*p and angular % 4 == 2
            p = 4*angular
        assert 16*p <= J  # order needed by H3
        if J >= 10**12:
            assert 128*(J//10**10) <= J//10**6
    print("order bookkeeping OK")


def side(x):
    # Smallest aligned cell containing the entire unit neighborhood.
    return 1 << ((x-1) ^ (x+1)).bit_length()


def shell(origin, r):
    # Factor the four-dimensional box count in each side sublevel.
    def box(h):
        counts = Counter(side(origin+i) for i in range(-h, h+1))
        out, total = Counter(), 0
        for a in sorted(counts):
            out[a] = (total+counts[a])**4-total**4
            total += counts[a]
        return out
    return box(2*r-1)-box(r-1)


def geometry():
    for v in (256, 1024, 4096):
        origin = 64*v//3
        for r in (1, 2, 4, 8, 16, 32, 64, 128):
            counts = shell(origin, r)
            assert sum(counts.values()) == (4*r-1)**4-(2*r-1)**4
            assert max(counts) <= 32*r
            for k in (2, 3, 4, 6):
                # At side a, a boundary at level a/2 is within one
                # coordinate step. Count using a union over four axes.
                rhs = 0
                for a in counts:
                    upper = 4*(4*r)**3*2*(8*r//a+2)
                    assert counts[a] <= upper
                    rhs += upper*a**k
                assert sum(m*a**k for a, m in counts.items()) <= rhs
            if r > 4:
                continue
            # Independent brute force, also testing the convolution majorant.
            points = []
            for z in product(range(1-2*r, 2*r), repeat=4):
                if max(map(abs, z)) < r:
                    continue
                a = 1
                while any((origin+x-1)//a != (origin+x+1)//a for x in z):
                    a *= 2
                points.append((z, a))
            assert counts == Counter(a for _, a in points)
            for d in (0, r, 4*r, 12*r):
                hist = Counter()
                for z, a in points:
                    l = 1+max(abs(z[0]-d), *map(abs, z[1:]))
                    hist[l] += a
                cost = sum(F(m, (r*l)**3) for l, m in hist.items())
                # For each dyadic l-block, take its lower distance in K.
                bounds = Counter()
                for l, m in hist.items():
                    bounds[1 << (l.bit_length()-1)] += m
                upper = sum(F(m, (r*l)**3) for l, m in bounds.items())
                assert cost <= upper
                if d >= 4*r:
                    # Every occupied point is at least d/2 away.
                    assert cost <= F(sum(hist.values()), (r*d//2)**3)
                else:
                    # Same boundary count on a ball of radius 2*l
                    # centered at the convolution target.
                    for l, mass in bounds.items():
                        assert mass <= sum(a*8*(4*l)**3*(8*l//a+2)
                                           for a in counts)
        # A shift through the mark would lose the local side restriction.
        assert side(32*v) == 64*v and side(origin) <= 8
    # Powers of four give the same suffixes, general dyadic powers need not.
    assert len({(64*4**j//3) % 256 for j in range(5, 15)}) == 1
    assert len({(64*2**j//3) % 256 for j in range(5, 15)}) == 2
    print("seam counts, weighted rows, offset and suffix controls OK")


if __name__ == "__main__":
    powers()
    orders()
    geometry()
