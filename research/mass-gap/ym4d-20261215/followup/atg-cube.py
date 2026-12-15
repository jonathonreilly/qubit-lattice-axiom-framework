"""Exact arithmetic checks for atg-cube.md. Standard Python only."""
from fractions import Fraction as F
from itertools import permutations, product


def traces(z, t):
    """Trace powers of diag(z)(I+t J), by positions of the rank-one term."""
    a, b, c, d = [sum(x ** k for x in z) for k in range(1, 5)]
    return ((1 + 2*t)*b + t*t*a*a,
            (1 + 3*t)*c + 3*t*t*a*b + t**3*a**3,
            (1 + 4*t)*d + t*t*(4*a*c + 2*b*b)
            + 4*t**3*a*a*b + t**4*a**4)


def orbit_test():
    t = F(1, 10_000)
    a = F(115469, 100000), F(115471, 100000)
    b = F(57734, 100000), F(57736, 100000)
    x2, x3, x4 = traces((1, 1, t, t), t)

    def enclosure(la, ha, lb, hb):
        # Every coefficient of every trace polynomial in z is nonnegative.
        low = traces((la, lb, lb, t*t/(ha*hb*hb)), t)
        high = traces((ha, hb, hb, t*t/(la*lb*lb)), t)
        return low, high

    def pieces(pair):
        l, h = pair
        return [(l + (h-l)*i/16, l + (h-l)*(i+1)/16) for i in range(16)]

    for ix in (0, 1):
        for ib in pieces(b):
            l, h = enclosure(a[ix], a[ix], *ib)
            lower = 3*(l[2]-x4) - 2*(h[0]-x2)
            upper = 3*(h[2]-x4) - 2*(l[0]-x2)
            assert upper < 0 if ix == 0 else lower > 0
        for ia in pieces(a):
            l, h = enclosure(*ia, b[ix], b[ix])
            lower = 8*(l[0]-x2) - 3*(h[2]-x4)
            upper = 8*(h[0]-x2) - 3*(l[2]-x4)
            assert upper < 0 if ix == 0 else lower > 0
    # A simultaneous zero inside exists by the rectangle fixed-point argument.
    # There x2 and x4 agree exactly with y2 and y4.
    l, h = enclosure(*a, *b)
    H = x2*x2/x4
    assert F(19, 10) < H < F(21, 10)
    assert 0 < H*(1-x3*x3/(x2*x4)) < F(1, 10**6)
    assert F(14, 100) < H*(1-h[1]**2/(x2*x4))
    assert H*(1-l[1]**2/(x2*x4)) < F(15, 100)
    print("Same normalized SL orbits, equal H. Defects below 10^-6 vs (0.14,0.15).")


def gram_det(vectors):
    m = len(vectors)
    values = [[sum(x*y for x, y in zip(a, b)) for b in vectors] for a in vectors]
    result = 0
    for p in permutations(range(m)):
        sign = (-1)**sum(a > b for i, a in enumerate(p) for b in p[i+1:])
        for i, j in enumerate(p):
            sign *= values[i][j]
        result += sign
    return result


def projected_test():
    # Real circulant, all rows have squared norm 31. X is uniform.
    idx = range(4)
    k = [[(5, 1, 2, 1)[(i-j) % 4] for j in idx] for i in idx]
    u = [[F(row[j]+row[(j+2) % 4], 2) for j in idx] for row in k]

    def expected(r, last=None):
        total = 0
        n = r + int(last is not None)
        for tup in product(idx, repeat=n):
            v = [u[j] for j in tup[:r]]
            if last is not None:
                v.append(last[tup[-1]])
            total += gram_det(v)
        return F(total, 124**n)

    leakage = F(18, 124)
    v1 = expected(1, k) / expected(1)
    assert v1 == leakage + F(2*81*25, 124*106)
    assert F(43, 124) <= v1 <= F(86, 124)
    assert expected(2, k) / expected(2) == leakage
    assert expected(2, u) == 0 and leakage > 0
    # Recover the elementary symmetric values from the averaged twisted traces.
    moments = [F(81, 124)**j + F(25, 124)**j for j in range(4)]
    elementary = [F(1)]
    for d in range(1, 4):
        elementary.append(sum((-1)**(j-1) * moments[j] * elementary[d-j]
                              for j in range(1, d+1)) / d)
    assert elementary[3] == 0
    assert v1 == 1 - moments[1] + 2*elementary[2]/elementary[1]
    print("Projected volume ratio at rank 2 captures 18/124. Projecting all legs loses it.")


if __name__ == "__main__":
    orbit_test()
    projected_test()
