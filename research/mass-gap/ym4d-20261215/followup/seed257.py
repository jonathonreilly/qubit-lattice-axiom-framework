"""SE257. Rational checks on inequalities, crossed incidences and controls."""
from fractions import Fraction as Q
from itertools import product, combinations


def check_constants():
    k, d, cap = 49, Q(1, 256), Q(3126, 100000)
    e = 8 * Q(1, 2) ** (k-1)
    assert e < Q(1, 10**12)
    assert 2**k * d**5 > Q(9, 8)**k
    assert 2**48 * d**5 < Q(9, 8)**48   # the margin fails one step earlier
    assert (d-e)**2 / 8 > 3 * e
    assert (1+d+2*e)/2 < Q(503, 1000)
    assert 4*(1+d)+4*e < 5
    assert 11*2*(1-Q(503, 1000)) > 10
    assert 8*d + 84*e < cap < Q(1, 31)
    assert (1+cap)**(-2) > Q(481, 512)
    assert (1-cap**2)/(1+cap**2) > Q(998, 1000)
    assert 8*cap**2 < Q(8, 1000)
    assert 2*Q(4, 3)**3/10**5 < Q(1, 4096)


def swap(p):
    return 2*(p % 2) + p//2


def pairing(v, w):
    b, q = divmod(v, 4)
    d, p = divmod(w, 4)
    return (-1)**((q & swap(d)).bit_count()+(p & swap(b)).bit_count())


def check_incidence():
    # Reconstruct the five-sets directly from the bilinear form.
    sets = [s for s in combinations(range(1,16),5)
            if all(pairing(v,w) == -1 for v,w in combinations(s,2))]
    assert len(sets) == 6
    assert all(sum(v in s for s in sets) == 2 for v in range(1,16))
    letters = 'oXXVYULJYLUJZKKH'
    for s in sets:
        for w in range(16):
            assert sum(pairing(v,w) for v in s) == (5 if w == 0 else -3 if w in s else 1)
    assert sorted(''.join(sorted(letters[i] for i in s)) for s in sets) == \
           sorted(''.join(sorted(x)) for x in ('XYJKH', 'XLUZK', 'VYLUJ')*2)
    # After o,X,Y, count the possible uses of the remaining places.
    def cases(limit):
        rows = set()
        for V,Z,U,L,J,K,H in product(range(3), repeat=7):
            if 6+V+Z+H+2*(U+L+J+K) > limit:
                continue
            if L+U+Z > 0 and V+L+U > 0:
                rows.add((V,Z,U,L,J,K,H))
        return rows
    assert cases(8) == {(1,1,0,0,0,0,0),(0,0,1,0,0,0,0),(0,0,0,1,0,0,0)}
    assert any(row[-1] for row in cases(9))  # a ninth place defeats the inference


def fourier(table):
    return {(b,q):sum((-1)**((q & e).bit_count())*table[e,b]
                      for e in range(8))/8 for b,q in product(range(8), repeat=2)}


def control(kind, z, p):
    v=z**p
    const, spike = {'electric':(1,v), 'magnetic':(v,1), 'neutral':(1+v,0)}[kind]
    table = {(e,b):Q(const + 8*spike*(e == b == 0))
             for e,b in product(range(8), repeat=2)}
    f = fourier(table)
    assert min(f.values()) >= 0
    visible = sum(f[b,q] for b,q in product(range(4), repeat=2))
    # Average all twists on the fixed long axis. All nonzero twists agree here.
    c = sum(table[4*e,b] for e,b in product(range(2), range(4)))/8
    assert visible == 4*c
    for b,q in product(range(8), repeat=2):
        assert f[b,q] == const*(q == 0)+spike*(b == 0)
    return c, sum(f[0,q] for q in range(8)), sum(f[b,0] for b in range(8)), \
           table[1,0]/table[0,0]


def check_controls():
    k, z, d = 49, Q(89,100), Q(1,256)
    assert z**k < d
    def score(kind, value):
        first, second, mid, final = [control(kind, value, p) for p in (1,2,k,2*k)]
        return second[0]/first[0]**2, mid[1]-1, mid[2]-1, final[-1], final[1]/mid[1]**2
    a, b, c = [score(kind, z) for kind in ('electric','magnetic','neutral')]
    assert a[0] == b[0] == c[0] == (1+z*z)/(1+z)**2
    assert a[1] == b[2] == 8*z**k > 7*z**k
    assert a[3] > Q(998,1000) and b[3] < Q(8,1000)
    assert a[4] > Q(481,512) and b[4] < Q(1,2)
    # A near-static neutral level fails by monotonicity in the level.
    assert Q(999,1000)**k > d
    assert score('neutral', Q(999,1000))[0] < c[0]
    # Above d the ordinary target can fail even with a high twist.
    weakened = score('electric', Q(9,10))
    assert weakened[3] > Q(998,1000) and weakened[4] < Q(481,512)
    return a,b,c


if __name__ == '__main__':
    check_constants()
    check_incidence()
    for row in check_controls():
        print('S, O-1, A-1, twist, ordinary purity', *(float(x) for x in row))
