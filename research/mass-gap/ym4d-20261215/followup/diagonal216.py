#!/usr/bin/env python3
"""DG216. Exact Laurent tests and finite checks of the analytic constants."""
from fractions import Fraction as F
from itertools import product
from math import asin, asinh, acosh, cos, cosh, pi, sqrt
from cmath import asin as casin, asinh as casinh, exp, sinh, sin


def conv(a, b):
    c = {}
    for i, x in a.items():
        for j, y in b.items():
            c[i+j] = c.get(i+j, 0) + x*y
    return {n: x for n, x in c.items() if x}


def rev(a):
    return {-i: x for i, x in a.items()}


def truncation():
    # Set exp(a)=5/4, avoiding cancellation error at the two poles.
    r = F(5, 4)
    q = {-1: -1, 0: r+1/r, 1: -1}
    for N, L in product((1, 2, 4), (9, 18)):
        qn, h = {0: 1}, {0: 1}
        for _ in range(N):
            qn = conv(qn, q)
            # Recurrence for the inverse, without the binomial formula.
            inv = [F(0), F(-1)]
            while len(inv) <= L:
                inv.append(q[0]*inv[-1]-inv[-2])
            h = {n: x for n, x in conv(h, dict(enumerate(inv))).items() if n <= L}
        assert min(h) == N and qn == rev(qn)
        rem = conv(qn, h)
        assert rem.pop(0) == 1 and rem
        assert min(rem) >= L+1-N and max(rem) <= L+N
        assert conv(qn, rev(h)) == rev(conv(qn, h))
        # Check both swapped Cauchy forms before discarding the tails.
        for t in (1, -1):
            shifted = {t*(n+3): x for n, x in h.items()}
            u = exp(.26j)
            w = exp(-.81j)
            val = lambda p, z: sum(complex(x)*z**k for k, x in p.items())
            g = lambda x, y: val(shifted, x)*val(qn, y)
            lhs = g(w, u).conjugate()*g(u, w)
            rhs = (u/w)**(3*t)*val(conv(qn, h), u**t)*val(conv(qn, h), w**(-t))
            assert abs(lhs-rhs) < 1e-8*max(1,abs(lhs))
        # Breaking reciprocal symmetry leaves low Fourier coefficients.
        bad = dict(qn)
        bad[1] += F(1, 7)
        err = conv(rev(bad), h)
        assert any(k <= L-N and v for k, v in err.items() if k != 0) or err[0] != 1


def strip():
    b = .68
    alpha, R = 1.54, 12.
    s = asinh(alpha/R)
    assert 2*asin(b) < alpha < pi/2
    for omega in (1e-24, 1e-30):
        for x in (0., .2*omega, 3*omega, omega**(1/3), .3, pi):
            for fraction in (-b, -.2, 0., b):
                z = x + 1j*fraction*omega
                if x <= omega**(1/3):
                    u = asinh(x/omega)
                    theta = casin((casinh(z/omega)-u)/R)
                    back = omega*sinh(u+R*sin(theta))
                else:
                    theta = casin((z-x)/(R*sqrt(omega)))
                    back = x+sqrt(omega)*R*sin(theta)
                assert 2*abs(theta.imag) < s
                assert abs(back-z) < 2e-13*max(abs(x), omega)
    assert 2*asin(.72) > pi/2  # First bound cannot be pushed this far.


def free():
    # Free dispersion with a transverse positive intercept omega.
    for omega, p in product((.08, .02, .005), (0., .1, .3)):
        E = acosh(cosh(omega)+1-cos(p))
        a = .69*omega
        assert 2*cosh(a)-cos(p) <= cosh(E)+1e-14
        assert 2*cosh(.72*omega)-cos(p) > cosh(E)+1e-12
        # Joint shift along the two spatial variables, with mass omega.
        pole = acosh((1+cosh(omega))/2)
        assert .69*omega < pole < .72*omega


if __name__ == "__main__":
    truncation()
    strip()
    free()
    print("DG216 finite Laurent, strip and free-dispersion checks passed")
