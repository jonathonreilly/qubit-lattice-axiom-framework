"""Finite rational controls for CR142. No Wilson sampling."""
from fractions import Fraction as F
from itertools import combinations, product

R = range(8)
PAIRS = list(combinations(range(4), 2))
TWISTS = range(64)


def sign(q, e):
    return (-1) ** (q & e).bit_count()


def encode(e, b, axis=0):
    value = 0
    for k, j in enumerate(i for i in range(4) if i != axis):
        edge = tuple(sorted([axis, j]))
        comp = tuple(sorted(set(range(4)) - set(edge)))
        value |= ((e >> k) & 1) << PAIRS.index(edge)
        value |= ((b >> k) & 1) << PAIRS.index(comp)
    return value


def pf(z):
    a, b, c, d, e, f = [(z >> j) & 1 for j in range(6)]
    return (-1) ** (a*f + b*e + c*d)


def shear(w):
    return [sum(pf(z ^ y) * w[y] for y in TWISTS) / 8 for z in TWISTS]


def coeff(w, axis=0):
    return {(b, q): sum(sign(e, q) * w[encode(e, b, axis)] for e in R) / 8
            for b, q in product(R, repeat=2)}


def check_transform(w, positive=True):
    wp = shear(w)
    assert shear(wp) == w
    for axis in range(4):
        z, zp = coeff(w, axis), coeff(wp, axis)
        for b, q in product(R, repeat=2):
            assert pf(encode(q, b, axis)) == sign(q, b)
            assert zp[b, q] == z[b ^ q, q]
        if not positive:
            continue
        assert min(z.values()) >= 0 and min(zp.values()) >= 0
        for f in z, zp:
            for i in (1, 2, 4):
                for b, q in product(R, repeat=2):
                    if q & i:
                        assert f[0, q] <= f[0, i]
                    if not (b | q) & i:
                        assert abs(f[b, q]-f[0, q]) <= f[0, 0]-f[b, 0]
    return wp


def lists(t, high):
    x = {(b, q): [] for b, q in product(R, repeat=2)}
    if high:
        d = t*t / (1-t)
        x[0, 0] = [F(1), t-d, t, t]
        for q in range(1, 8):
            x[0, q] = [1-d]
            x[q, 0] = [2*t]
            x[q, q] = [t]
    else:
        x[0, 0] = [F(1), t]
        for b in range(1, 8):
            x[b, 0] = [F(1)]
            x[b, b] = [t]
    return x


def control(t, high):
    x = lists(t, high)
    z_tables = []
    for k in 1, 2:
        if high:
            u = 1-t*t/(1-t)
            w = [(2*t)**k + t**k*pf(z) + 8*u**k*(z == 0) for z in TWISTS]
        else:
            w = [1 + t**k*pf(z) for z in TWISTS]
        assert min(w) > 0
        wp = check_transform(w)
        if high:
            assert min(wp) < 0
        f = coeff(w)
        for b, q in product(R, repeat=2):
            assert f[b, q] == sum(a**k for a in x[b, q])
        z_tables.append(f)
    f, g = z_tables
    a, h = g[0, 0]-1, f[0, 0]-1
    diag = sum(f[q, q] for q in R)
    for i in (1, 2, 4):
        vis = [b for b in R if not b & i]
        values = [a for b, q in product(vis, repeat=2) for a in x[b, q]]
        c = sum(values)/4-1
        assert sum(v*v for v in values) == 4*(1+a)
        assert c == h
        r = (1+h)*(1+c)/(1+a)-1
        assert 0 < r <= F(1, 100)
        assert len([v for v in values if 2*v >= 1]) == 4
        s = sum(v for v in values if 2*v < 1)
        d = sum(1-v for v in values if 2*v >= 1)
        m = sum(f[q, q] for q in vis if q)
        assert s == 4*c + d and s+d <= 8*(c-a)
        assert s <= 4*(c-a)/(1-8*r) and (2-8*r)*d <= s*s-4*a
        o = sum(f[0, q] for q in vis if q)
        full = sum(f[0, q] for q in R)
        y = sum(f[b, 0] for b in vis if b)
        assert o+m+y <= 3+h+2*c
        assert s >= h+m and 2*min(o, m) <= h+2*c+d
        assert diag-1 <= h + F(7, 3)*m <= 4*(h+c) + F(7, 3)*d
        assert diag-1 <= 4*r + 24*r*r
        assert min(full, diag)-1 <= F(7, 3)*r + 12*r*r
        if not high:
            assert diag-1 == 8*t and r == 2*t/(1+t*t)
            assert diag-1 > 4*r  # deleting the quadratic allowance fails


def second_coefficient(k):
    t = F(1, k)
    u = t*t
    a = (1-u)/(1+u)
    # Bound sqrt(a) rationally. Check the doubled table exactly.
    lo, hi = 1-u, 1-u/2
    assert lo**2 < a < hi**2
    w2 = [(1+u)**3 * a**z.bit_count() for z in TWISTS]
    check_transform(w2)
    f2 = coeff(w2)
    for b, q in product(R, repeat=2):
        if q == 0:
            expected = a**b.bit_count()
        else:
            count = k**(2*(q.bit_count()-1))
            expected = a**b.bit_count() * t**2 / count
        assert f2[b, q] == expected
    def r(x):
        return (1+3*t)*(1+x)**2 / 4-1
    def excess(x):
        return t*((1+x)**3-1)
    assert 0 < r(lo) < r(hi) < F(1, 100)
    assert excess(lo) > F(7, 3)*r(hi)
    assert excess(hi) < F(7, 3)*r(lo) + 12*r(lo)**2


if __name__ == "__main__":
    # No permutation symmetry. Catches the wrong pairing of electric/magnetic bits.
    check_transform([F(j*j*j-7*j+3, j+1) for j in TWISTS], positive=False)
    for hi, denominator in product([False, True], [1024, 1701, 10000]):
        control(F(1, denominator), hi)
    for k in (1024, 2001, 10**6):
        second_coefficient(k)
    r = F(1, 100)
    assert 112 <= 24*3*(2-8*r)*(1-8*r)**2
    assert 4*F(1, 182)+24*F(1, 182)**2 <= F(1, 44)
    assert 4*F(1, 181)+24*F(1, 181)**2 > F(1, 44)
    assert F(7, 3*108)+12*F(1, 108)**2 <= F(1, 44)
    assert F(7, 3*107)+12*F(1, 107)**2 > F(1, 44)
    assert 2*(1+F(1, 108))+F(1, 2) < 3
    print("CR142: four orientations, both charge cases and doubled powers passed")
    print("Adverse controls: signed transformed entry, both linear bounds and thresholds 1/181, 1/107")
