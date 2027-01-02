"""Rational diagnostics for the analytic bounds. Only scalar summaries are printed."""

from fractions import Fraction as F
from math import ceil, factorial


RHO = F(25, 36)
ALPHA = 1 - 3 * (1 - RHO) / 625
KAPPA = F(1147, 360)
ORDINARY = (0, 0, 4, 168, 1428, 61201, 1340000, 30000000, 690000000,
            15800000000, 365000000000, 8400000000000)
NEUTRAL = (0, 0, 0, 24, 4, 360, 5114, 110000)
MARKED = {4: 4, 8: 712, 10: 24481, 12: 447000, 14: 4 * 804974}


def collision(counts):
    size = len(counts)
    return 6 * 5**size + 16 * sum(
        (size - i) * 5**(size - i - 1) * counts[i] for i in range(2, size)
    )


def spectral_checks():
    moments = (1, 6, 70, 1166, 23814)
    square = (1764, -1512, 408, -36, 1)
    mean = sum(a * b for a, b in zip(moments, square))
    h, mass, large_root = F(841, 25), F(1, 1296), F(361, 16)

    def q(v):
        return v * v - 18 * v + 42

    assert mean == 3090
    coefficient = (mean - mass * q(36)**2) / q(h)**2
    fifth = h * mean + mass * (36 - h) * q(36)**2
    fifth -= sum(a * b for a, b in zip(moments[1:], square))
    assert 4 - 6250 + 15625 * 6 - 6250 * 70 + 875 * 1166 - 50 * 23814 + fifth < ORDINARY[5]
    assert large_root**2 - (h - 10) * large_root + 25 > 0 and 2 * large_root > h - 10
    upper_coefficient = F(211, 25000)
    assert 0 < coefficient < upper_coefficient
    for k in range(6, len(ORDINARY)):
        bound = 4 + mass * (25**k + 1) + 2 * 5**k + upper_coefficient * (large_root**k + 5**k)
        assert bound < ORDINARY[k]
    assert collision(NEUTRAL) == 6585990
    return collision(ORDINARY)


def series_pieces(x, alpha=ALPHA):
    """Return S, Z, H and their Euler derivatives x times d/dx."""
    w = 25 * x*x
    d = 1 - alpha * w**3
    assert d > 0
    t = (1 + w + w*w) / d
    et = (2*w + 4*w*w + 6*alpha*w**3*t) / d

    def series(terms, n, tail):
        value = sum(a * x**k for k, a in terms.items()) + tail * x**n * t
        slope = sum(k * a * x**k for k, a in terms.items()) + tail * x**n * (n*t + et)
        return value, slope

    s = series({2*i: 2*a for i, a in enumerate(ORDINARY)}, 24, 2*collision(ORDINARY))
    z = series({2*i: 2*a for i, a in enumerate(NEUTRAL)}, 16, 2*collision(NEUTRAL))
    h = series(MARKED, 16, 4*collision(NEUTRAL))
    return s, z, h


def prices(x, alpha=ALPHA):
    (s, es), (z, ez), (h, eh) = series_pieces(x, alpha)
    f = 48 * x**6
    u, eu = s-f, es-6*f
    d = 1-2*u
    assert d > 0
    p = z + u*h/d
    ep = ez + eu*h/d**2 + u*eh/d
    return s, z, h, u, p, KAPPA*ep


def exp_minus(v):
    assert 0 <= v < 1
    part = sum((-v)**k / factorial(k) for k in range(6))
    return part, part + v**6 / factorial(6)


def bessel_series(n, t):
    last = F(1)
    part = last
    for j in range(1, 6):
        last *= t / (j*(n+j))
        part += last
    return part, part + last*t/(6*(n+6))/(1-t/(7*(n+7)))


def r_bounds(beta):
    t = beta**2/4
    nlo, nhi = bessel_series(2, t)
    dlo, dhi = bessel_series(1, t)
    return beta*nlo/(4*dhi), beta*nhi/(4*dlo)


def enclosing_units(value, scale):
    return int(value*scale), ceil(value*scale)


def direct_price():
    x, p0 = F(1561, 8000), F(71939, 10**7)
    assert prices(x)[4] < p0
    charge = KAPPA*p0
    cubic = x*(1 - charge + charge**2/2 - charge**3/6)
    beta = F(782008, 10**6)
    t = beta**2/4
    upper_a2 = 1 + t/3 + t**2/24 + t**3/(360*(1-t/24))
    lower_a1 = 1 + t/2 + t**2/12 + t**3/144
    upper_r = beta*upper_a2/(4*lower_a1)
    assert upper_r < F(190703454, 10**9) < F(190703487, 10**9) < cubic
    print("concrete beta", beta, "Bessel upper and charged fugacity lower in 1e-9 units",
          ceil(upper_r*10**9), int(cubic*10**9))


def target_classes():
    x, c, p0 = F(39, 200), F(1391, 100000), F(704, 100000)
    s, z, h, u, p, _ = prices(x, F(1))
    assert p < F(7036, 10**6) < p0
    charge = F(17, 10)*(c+p0)
    r = F(194872, 10**6)
    assert r_bounds(F(4, 5))[1] < r and charge == F(7123, 200000)
    assert F(154, 225)**3 < F(9652, 10000)**32
    assert r*F(9652, 10000)*(1+charge+charge**2/(2*(1-charge/3))) < x
    assert r / (1-F(17, 10)*c) < F(1, 5)
    assert 4/(1-F(9, 4)*F(2, 15)**6) < F(4001, 1000)
    regular = 3*F(4001, 1000)*F(57, 100000)
    assert regular+p0 < F(139, 10000)
    print("target sector S Z H U P upper numerators in 1e-6 units",
          tuple(ceil(v*10**6) for v in (s, z, h, u, p)))
    print("target sectors combined rooted upper", regular+p0)


def main():
    print("ordinary twelve-step collision bound", spectral_checks())
    print("area contributions", tuple(14*n for n in (
        4*(6*12+192*2+12*2), 36*40*2+24*15, 40*12*2+6*64*2, 48+408+12)))
    lo, hi = F(194, 1000), F(197, 1000)
    for _ in range(32):
        mid = (lo+hi)/2
        if prices(mid)[-1] < 1:
            lo = mid
        else:
            hi = mid
    unit = 10**8
    left = F(enclosing_units(lo, unit)[0], unit)
    right = F(enclosing_units(hi, unit)[1], unit)
    assert prices(left)[-1] < 1 < prices(right)[-1]
    print("optimal x in units of 1e-8", int(left*unit), int(right*unit))
    for x in (left, right):
        vals = prices(x)
        print("x", x, "S Z H U P elasticity in 1e-9 units",
              tuple(enclosing_units(v, 10**9) for v in vals))
    ylo = left*exp_minus(KAPPA*prices(right)[4])[0]
    yhi = right*exp_minus(KAPPA*prices(left)[4])[1]
    print("target fugacity in 1e-9 units", int(10**9*ylo), ceil(10**9*yhi))
    lo, hi = F(77, 100), F(80, 100)
    for _ in range(30):
        mid = (lo + hi)/2
        if r_bounds(mid)[1] < ylo:
            lo = mid
        else:
            hi = mid
    bleft = F(int(lo * 10**6), 10**6)
    bright = bleft + F(1, 10**6)
    while r_bounds(bright)[0] <= yhi:
        bright += F(1, 10**6)
    assert r_bounds(bleft)[1] < ylo < yhi < r_bounds(bright)[0]
    print("beta in units of 1e-6", int(bleft*10**6), int(bright*10**6))
    print("bracket Bessel ratios in 1e-9 units", ceil(r_bounds(bleft)[1]*10**9),
          int(r_bounds(bright)[0]*10**9))
    print("target r(4/5) in 1e-9 units",
          int(10**9*r_bounds(F(4, 5))[0]), ceil(10**9*r_bounds(F(4, 5))[1]))
    direct_price()
    target_classes()


if __name__ == "__main__":
    main()
