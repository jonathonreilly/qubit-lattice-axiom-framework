"""Rational enclosures and covering tests for the critical power in CP166i."""

from fractions import Fraction as F
from math import factorial

P = (F("0.13946428"), F("0.13946429"))
K = (F("1.58720"), F("1.58721258"), F("1.58723"))
CENTERS = ((F("0.13084127"), F("0.08537722")),
           (F("0.14239859"), F("0.08282723")))


def enclose(z, p):
    """Return a lower bound with error strictly below 10^(-14) for z^(-p)."""
    w = (1-z)/(1+z)
    assert 0 < w < 1
    r = 2*p*sum(w**(2*j+1)/(2*j+1) for j in range(40))
    high = r + 2*p*w**81/(81*(1-w*w))
    scale = 10**17
    a, b = F(r*scale//1, scale), F(high*scale//1 + 1, scale)
    assert 0 < a < b < 1
    lo = sum(a**j/factorial(j) for j in range(24))
    hi = sum(b**j/factorial(j) for j in range(24)) + F(3, factorial(24))
    val = F(lo*scale//1, scale)
    assert val <= lo and hi-val < F(1, 10**14)
    return val


def optima():
    # Bounds on 10^9 times center value minus 4*10^9, inclusive of errors.
    ranges = ((((-753, -751), (1318, 1320)), ((-23, -22), (-26, -25)),
               ((988, 989), (-1889, -1888))),
              (((-697, -696), (1381, 1382)), ((32, 33), (36, 37)),
               ((1043, 1044), (-1826, -1825))))
    for i, p in enumerate(P):
        c = (1+p)/(1-p)
        for t, (x, y) in enumerate(CENTERS):
            u, v = x/(1-x-y), y/(1-x-y)
            a, b = enclose(2*x, p), enclose(4*y, p)
            for j, k in enumerate(K):
                lo, hi = ranges[i][j][t]
                # Affine in each power for fixed p,k. Test all four corners.
                for aa in (a, a+F(1, 10**14)):
                    for bb in (b, b+F(1, 10**14)):
                        xx, yy, z = 2*aa, bb, 2*c*v*bb
                        h = c*u*aa if t else k*u
                        dx = p*(x-1)*xx + p*x*(yy+z) + h*(1+t*p*(x-1))
                        dy = p*y*xx + p*(y-1)*yy + (1+p*(y-1))*z + h*t*p*y - k*v
                        assert max(abs(dx), abs(dy)) < F(3, 10**6)
                        assert lo < 10**9*(xx+yy+z+h-k*v-4) < hi
        print("p", p, "bounds in billionths", ranges[i])


N = 8000
D = 10**6


def floor_power(z, a, b):
    # z is in units of 1/N. Round (z/N)^(-a/b) down at scale D.
    assert 0 < z <= N
    v, w = 0, D*10
    bound = D**b * N**a
    assert w**b * z**a > bound
    while v+1 < w:
        mid = (v+w)//2
        if mid**b * z**a <= bound:
            v = mid
        else:
            w = mid
    return v


def low(z):
    return floor_power(z, 5, 36)


def cover():
    # Adjacent sum in JA reduced by symmetry and convexity to a single r.
    # All products of a length and a power are scaled by 100*N*D.
    for r in range(1, N//2+1):
        s = min(158*D, 132*low(2*r)) * (r-1)
        assert 100*(N-r+1)*(low(2*r)+2*low(r)) + s >= 400*D*(N-r+1)
    # AC has L=(1-r)/2. Here use the length scale 2*N.
    for r in range(1, N*98//100+1):
        l = N-r
        small = min(l, 2*r-2)
        big = max(l, 2*r-2)
        rect = (100*big+132*small)*low(min(l+1, 2*r))
        sl = l*min(158*D, 132*low(l+1))
        upper = min(2*r, 2*(N-r+1), N)
        sr = upper*min(159*D, 133*(floor_power(upper, 7, 50)+1))
        assert rect + sl - sr >= 200*D*(l+1)
    print("JA and AC intervals", N//2, N*98//100)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    optima()
    cover()
