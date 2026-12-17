"""LW47. Exact exponent and adverse-signal diagnostics. No Wilson sampling."""
from fractions import Fraction as F
from math import log


def exponents():
    # Basis represents powers of L, D and log L, ignoring fixed constants.
    L, D, ell = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    add = lambda *v: tuple(sum(s) for s in zip(*v))
    mul = lambda q, v: tuple(q*x for x in v)
    r = add(L, mul(-1, D))
    K = mul(F(1, 3), add(mul(2, r), mul(-1, L)))
    b = add(K, mul(-1, D), mul(-1, ell))
    V = add(L, b)
    k = add(V, mul(-1, ell))
    assert V == (F(4, 3), F(-5, 3), -1)
    assert V == add(r, K, mul(-1, ell))
    assert K == add(b, D, ell)
    assert V == add(k, ell)
    assert F(5, 4) < F(13, 10) < F(4, 3) < 2
    print("L, D, log L powers of V", *(str(x) for x in V))
    print("Time price and plane exponent match. Newton and group scales match.")


def regimes():
    # Take D = (log L)^a, and H_j at most L^gamma. No rounding of times
    # is needed for these power diagnostics, which suppress fixed constants.
    gamma = F(13, 10)
    for a in (0, F(1, 2), 1):
        logL = 10000
        logD = float(a)*log(logL)
        logK = (logL-2*logD)/3
        logb = logK-logD-log(logL)
        logV = logb+logL
        logk = logV-log(logL)
        assert abs(logV-(4*logL-5*logD)/3+log(logL)) < 1e-9
        assert logk > float(gamma)*logL and logb > 0
        print("D exponent", str(a), "log(k/L^gamma)", "%.4f" % (logk-float(gamma)*logL))
    # At finite scales the asymptotic advantage over L^(13/10) can be absent.
    for logL in (10, 100, 1000):
        logratio = logL/30-log(logL)
        assert (logratio > 0) == (logL == 1000)
        print("log L", logL, "log(V0/L^(13/10))", "%.5f" % logratio)


def rare():
    # One normalized direction with stationary probability 2^-h. Its energy
    # is zero in this diagnostic, and the fast energy is log 2.
    for h in (32, 128, 512):
        p = F(1, 2**h)
        mass = 4*p*(1-p)
        ratio = mass*2**(2*h)
        assert mass < 4*p and ratio > 2**h
        print("bits", h, "initial slow share at most", "2^"+str(2-h),
              "waited squared slow/fast above", "2^"+str(h))
    # The sign at e^(-L²) has log splitting L² - log T + o(1).
    for L in (2**10, 2**40):
        assert L*L - log(3*log(L)) > L**(4/3)/log(L)
    print("Slow sign beyond V0 rejected by the infinite cost test.")


if __name__ == "__main__":
    exponents()
    regimes()
    rare()
