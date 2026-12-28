"""Finite controls for CA245. Standard library. No sampled Wilson laws."""

from cmath import exp as cexp
from fractions import Fraction as F
from math import exp, factorial, pi, sin, sinh


def bump(t):
    return min(F(1), max(F(0), 4-abs(t)))


def area(a, b):
    points = [a] + [t for t in (-4, -3, 3, 4) if a < t < b] + [b]
    return sum((r-l)*(bump(r)+bump(l))/2 for l, r in zip(points, points[1:]))


def pressure():
    # The area under the trapezoid is a rectangle plus two half-wings.
    assert area(-4, 4) == 7
    for N in (64, 256, 1024):
        for k in (0, 2, N//3, N-3, N-1):
            n = N+k
            mean = area(-k, N-k)/N
            # Integrate independently by the composite trapezoid rule,
            # exact for this choice of linearly interpolated bump.
            vals = [bump(F(j-k))-mean for j in range(N+1)]
            assert sum(vals)-(vals[0]+vals[-1])/2 == 0
            assert 0 < mean <= F(16, n)
            assert sum(bump(j-k) for j in range(N)) > 0  # omitting centering
            # For |u| >= 1/(4 n^2), this is the worst linear-to-quadratic
            # comparison, using exp(n) >= n^6/6! to avoid underflow.
            assert F(1, 4)*F(factorial(6), n**6) <= F(2, 9*n)*F(1, 4*n*n)
            assert pi*pi/(8*16) < .5 < pi*pi/8  # coefficient one fails


def coverage():
    for N in (64, 256, 1024):
        for c in (F(1, 7), F(1, 2), F(8, 9)):
            k = int(N*c)
            n = N+k
            # At j=ceil(exp(n)), log(j)-n lies in [0, exp(-n)].
            # The rational upper follows from the exponential series.
            for error in (0, F(6, n**3)):
                x = c+error
                assert F(1, N) <= x <= 1-F(1, N)
                assert abs(N*x-k) <= 2
                for u in (-F(1, 4*n*n), F(1, 4*n*n)):
                    moved = x-(n+x)*u
                    assert 0 < moved < 1 and bump(N*moved-k) == 1
            assert bump(N*c) == 0  # fixed k=0 misses this offset


def sine_covariance():
    # On a finite cyclic group compare the Fourier transform of the
    # Gaussian sine covariance with convolution powers, including aliases.
    n, g = 9, .8
    h = [1/(g*g+4*sin(pi*k/n)**2) for k in range(n)]
    cov = [sum(v*cexp(2j*pi*x*k/n) for k, v in enumerate(h)).real/n
           for x in range(n)]
    direct = [sum(sinh(v)*cexp(-2j*pi*x*k/n) for x, v in enumerate(cov))
              for k in range(n)]
    power, total = h, h.copy()
    for ell in range(2, 18):
        power = [sum(power[j]*h[(k-j)%n] for j in range(n))/n for k in range(n)]
        if ell % 2:
            total = [a+b/factorial(ell) for a, b in zip(total, power)]
    assert max(abs(a-b) for a, b in zip(direct, total)) < 1e-12
    assert abs(direct[0]-h[0]) > 1e-3  # discarding all nonlinear terms


def diagonal():
    for c in (.1, .5, .9):
        def diff(j, order):
            g = exp(-c)/j**order
            def value(s):
                return g*g/(g*g+16*sin(s/(2*j))**2)
            return value(1)-value(2)
        v = exp(-2*c)
        expected = v/(v+4)-v/(v+16)
        assert 0 < abs(diff(1024, 1)-expected) < abs(diff(32, 1)-expected)
        assert diff(1024, 2) < 1e-5 < expected


if __name__ == "__main__":
    pressure()
    coverage()
    sine_covariance()
    diagonal()
    print("CA245 finite identities and planted defects passed")
