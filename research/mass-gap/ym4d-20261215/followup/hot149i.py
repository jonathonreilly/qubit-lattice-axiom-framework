"""HT149i finite controls. Run with assertions, one thread, NumPy and mpmath."""

import os
import resource
from fractions import Fraction
from math import comb, factorial

import mpmath as mp
import numpy as np


def expansion():
    # Recombine all degree contributions, before rounding.
    count = 0
    for m in range(21):
        for d in range(16):
            coeff = Fraction(0)
            for k in range(d + 1):
                l = m + 2 * k
                j = d - k
                coeff += Fraction((-1)**k * factorial(l-k) * factorial(l+1),
                                  factorial(k) * factorial(l) * factorial(j) * factorial(l+1+j))
            assert coeff == int(d == 0)
            count += 1
    print("Exact harmonic recombinations", count)


def push_through_convolution(beta, z0, z1):
    # Test C A_j exp(z.x) = x_j C exp(z.x) at the north pole for j=0,1.
    # Given x0, the first coordinate of the remaining unit two-sphere is uniform.
    angle = np.pi * np.arange(1, 65) / 65
    u, w = np.polynomial.legendre.leggauss(36)
    x0 = np.cos(angle)[:, None]
    x1 = np.sin(angle)[:, None] * u
    density = np.sin(angle)[:, None]**2 * w * np.exp(beta * x0) / 65
    density /= density.sum()
    p = z0*x0 + z1*x1
    b = (z0**2 + z1**2) / 4
    direct = np.sum(density * np.exp(p))
    one = np.ones_like(p)
    zero = np.zeros_like(p)
    prev = (zero, zero, zero)
    now = (one, zero, zero)
    reconstructed = zero
    total = np.zeros(2, complex)
    wrong = np.zeros(2, complex)
    for l in range(44):
        h, d0, d1 = now
        scale = complex(mp.hyp0f1(l+2, b))
        up = float(mp.besseli(l+1, beta) / mp.besseli(l+2, beta))
        down = float(mp.besseli(l+1, beta) / mp.besseli(l, beta))
        reconstructed = reconstructed + h * scale
        for j, (coord, derivative) in enumerate(((x0, d0), (x1, d1))):
            low = derivative / (2*l+2)
            total[j] += scale * np.sum(density * (up*(coord*h-low) + down*low))
            wrong[j] += scale * np.sum(density * (up*(coord*h-low) - down*low))
        # Homogeneous Gegenbauer recurrence differentiated before restriction.
        u0, du0, du1 = prev
        g = b / max(l, 1)
        prev, now = now, ((p*h-g*u0)/(l+1),
                          (z0*h+p*d0-g*(du0+2*x0*u0))/(l+1),
                          (z1*h+p*d1-g*(du1+2*x1*u0))/(l+1))
    assert np.max(abs(reconstructed - np.exp(p))) < 1e-11
    target = np.array([direct, 0])
    assert np.max(abs(total-target)) < 2e-10, (beta, total, target)
    assert np.max(abs(wrong-target)) > 1e-3


def fractions():
    for h in (-1, 1):
        for l in (0, 1, 7, 23):
            for a in (0.25, 2., 5.):
                b = np.diag(l+h+2.+np.arange(36))
                shift = np.eye(36, k=1)
                b += a*(shift-shift.T)
                val = a*np.linalg.solve(b, np.eye(36)[:, 0])[0]
                true = float(mp.besseli(l+h+2, 2*a)/mp.besseli(l+h+1, 2*a))
                assert abs(val-true) < 1e-13
                assert np.min(np.linalg.eigvalsh((b+b.T)/2)) >= l+h+2
    print("Finite matrix resolvents", 24)


def contour():
    # Small beta. P has one pole -2 in Re z >= -5/2 and one zero there
    # by the bound exp(1/8)-1 on |P-1| on the boundary and decay at infinity.
    mp.mp.dps = 140
    a = mp.mpf(1)/4
    poly = lambda z: mp.hyp0f1(z+2, a*a)
    pole = mp.findroot(poly, (-mp.mpf("2.05"), -mp.mpf("2.1")))
    assert -mp.mpf("2.5") < pole < -2
    residue = a * poly(pole+1) / ((pole+2) * mp.diff(poly, pole))
    ratios = [mp.besseli(k+2, 2*a) / mp.besseli(k+1, 2*a) for k in range(257)]
    errors = []
    for n in (8, 16, 32, 64, 128, 256):
        actual = mp.fsum((-1)**(n-j) * comb(n, j) * ratios[j] for j in range(n+1))
        leading = -residue * factorial(n) / mp.fprod(pole-k for k in range(n+1))
        err = abs(actual/leading - 1)
        assert err < mp.mpf("0.1") and abs(actual/leading+1) > 1
        errors.append(float(err))
    assert all(b < a for a, b in zip(errors, errors[1:]))
    print("Rightmost pole and relative residue errors", float(pole), errors)
    # At q<0 compare the signed and termwise absolute exponents in the J test.
    q = -80
    terms = [(2*l+r)*mp.mpf(q)**l/factorial(l) for l, r in enumerate(ratios)]
    signed = mp.log(abs(mp.fsum(terms)))-q
    unsigned = mp.log(mp.fsum(map(abs, terms)))-q
    assert signed < 80 and unsigned > 160
    print("Signed and unsigned log magnitudes", float(signed), float(unsigned))


if __name__ == "__main__":
    assert __debug__
    assert os.getpriority(os.PRIO_PROCESS, 0) >= 1
    assert os.environ["OPENBLAS_NUM_THREADS"] == os.environ["OMP_NUM_THREADS"] == "1"
    expansion()
    fractions()
    for beta in (0.5, 2., 9.):
        for pair in ((1.1, 0.8j), (-2.5, 1.4j), (1.5j, 1.1)):
            push_through_convolution(beta, *pair)
    print("Convolution tests and rejected down-shift changes", 9)
    contour()
    print("Peak process ru_maxrss", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
