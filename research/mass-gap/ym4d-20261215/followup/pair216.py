#!/usr/bin/env python3
"""PM216 finite controls. Rational identities and floating spectral diagnostics."""
from fractions import Fraction as Q
from itertools import product
from math import exp, log, sqrt, isclose


def close(x, y):
    assert isclose(x, y, rel_tol=2e-11, abs_tol=2e-11), (x, y)


def exact_projection():
    for n in (2, 3, 5):
        ix = list(product(range(n), repeat=2))
        for b in (Q(1, 5), Q(4, 5), Q(999, 1000)):
            # B=2. The amplitude is K / sqrt(H_B).
            k = [[b*(i == j)+(1-b)/n for j in range(n)] for i in range(n)]
            h = 1 + (n-1)*b**2
            a = [sum(k[i][j]*k[(i-g) % n][j] for i, j in ix)/h
                 for g in range(n)]
            assert a[0] == 1
            w = sum(t*t for t in a)/n
            assert w*h*h == 1 + (n-1)*b**4
            c = [[sum(k[(x-g) % n][u]*k[(y-g) % n][v]
                      for g in range(n))/(n*h) for u, v in ix] for x, y in ix]
            assert sum(z*z for row in c for z in row) == w
            # The constant Perron vector survives the projected amplitude.
            assert all(sum(row) == 1/h for row in c)
            d = [[z*z/w for z in row] for row in c]
            assert sum(map(sum, d)) == 1
            # Explicitly repeat the four-state trial in the smallest geometry.
            if n == 2:
                d2 = [u*v for row in d for u in row for col in d for v in col]
                error = sum(abs(p-Q(1, len(d2))) for p in d2)
                assert error**2 <= 4*(1-1/(w*h*h)**2)
                if error < 1:
                    assert (w*h*h)**2 * (1-error)**2 <= 1+error


def hidden_bit():
    # The rare case has trivial translations. Tiny stationary weights
    # must remain visible in the *thermal* joint before squaring.
    for p in (0.5, 1e-25, 1e-100):
        for L in (8, 64, 1024):
            z = exp(-log(L)/L**2)
            pi = (1-p, p)
            k = [[sqrt(z)*(i == j)+(1-sqrt(z))*sqrt(pi[i]*pi[j])
                  for j in range(2)] for i in range(2)]
            h = sum(x*x for row in k for x in row)
            close(h, 1+z)
            assert h*h > 3.8
            if p == .5:
                swap = sum(k[i][j]*k[1-i][j] for i, j in product(range(2), repeat=2))
                close((h+swap)/2, 1.)  # independent projection misses it
                close((h*h+swap*swap)/2, 1+z*z)  # common projection retains it


def rates():
    # N=L^3, a=5/2, gamma=1. Exact rate checks at growing volumes.
    for s in (2, 4, 8, 16, 32):
        L = s*s
        n = L
        power = Q(1, s**5)
        N = L**3
        h = 1+(N-1)*power
        collision = 1+(N-1)*power**2
        assert h > s and collision < 1+Q(1, L**2)
        assert (h-1)**2 == (N-1)*(collision-1)
        assert 1-Q(1, collision)**n < Q(1, L)
    # Each nonzero Fourier mode in this cube contributes at least
    # -log(1-exp(-1)) to the doubled-period log heat.
    L = 4096
    edge = int(L/(24*log(L)))
    assert edge >= 1 and 2*log(L)*2*3.142*sqrt(3)*edge/L < 1
    assert -log(1-exp(-1)) > .45


if __name__ == "__main__":
    exact_projection()
    hidden_bit()
    rates()
    print("PM216 finite controls passed (projection, repetition, hidden bits, rates)")
