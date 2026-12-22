"""Finite challenges to SM170i and rational enclosures of the power."""
from fractions import Fraction as Q
from math import factorial
from resource import RUSAGE_SELF, getrusage
import numpy as np


def powers(x, p):
    """Enclose x**p for rational x >= 1 and p >= 0, p log x <= 1."""
    t = (x - 1) / (x + 1)
    assert 0 <= t <= Q(1, 2) and p >= 0
    low = 2 * p * sum(t**n / n for n in range(1, 60, 2))
    high = low + 2 * p * t**61 / (61 * (1 - t*t))
    scale = 10**21
    l = Q(low * scale // 1, scale)
    h = Q(-(-high * scale // 1), scale)
    assert 0 <= l <= h <= 1

    def series(y):
        return sum(y**i / factorial(i) for i in range(23))

    return series(l), series(h) + Q(3, factorial(23))


def enclose():
    vl, vh = Q("0.45818585"), Q("0.45818587")
    for a, sign in [(Q("0.7848701287"), 1), (Q("0.7848701288"), -1)]:
        p = 1 - a
        for u, direction in [(vl, -1), (vh, 1)]:
            x = (1 + u) / (2*u)
            for z in powers(x, 1+p):
                slope = (2-a)*u - 6*p + 6*p/z
                assert 0 < direction * slope < Q(1, 10**5)
        u = (vl + vh) / 2
        L, H = powers(1/u, p)
        M, N = powers(Q(2), a)
        R, S = powers(2/(1+u), p)
        b = 6-u+2*u/a
        low = b*L + (1+2/a)/(N-1) - 12*S
        high = b*H + (1+2/a)/(M-1) - 12*R
        # u**(-1-p) <= (5/2)**2 everywhere on this interval.
        error = 7*Q(1, 10**5)*(vh-vl)/2
        assert min(sign*low, sign*high) > error
        print("a", float(a), "excess incl. allowance",
              float(low-error), float(high+error))
    gap = 2*Q("2.459")*(Q("1.3140")**2-1) - 1-Q("2.539")
    assert gap > Q("0.02")
    print("SB lower discrepancy", float(gap))


def contract():
    rng = np.random.default_rng(170)
    worst = 0.
    bad = 0
    for v, w in [(2, 3), (4, 2), (3, 3)]:
        for _ in range(8):
            # Alternating horizontal and vertical list dimensions.
            k = rng.normal(size=(v, w, w, v))
            a, b = rng.normal(size=(v, v)), rng.normal(size=(w, w))
            y, z = a @ a.T, b @ b.T
            left = np.einsum("ij,jzbr->izbr", y, k)
            top = np.einsum("ij,ujbr->uibr", z, k)
            i = np.einsum("uzbr,xybr,ux,zy->", k, k, y, z, optimize=True)
            pieces = [(i, np.vdot(left, top)),
                      (2*i, np.sum(left**2+top**2-(left-top)**2))]
            bound = 1.
            for j, (op, acted) in enumerate([(y, left), (z, top)]):
                # Explicitly glue along the selected index. Flip both
                # transverse half-lists of the reflected copy.
                if j == 0:
                    joined = np.einsum("uzbr,uZBR->rbBRZz", k, k[:, ::-1, ::-1, :])
                else:
                    joined = np.einsum("uzbr,UzBR->ubBrRU", k, k[::-1, :, :, ::-1])
                matrix = np.moveaxis(k, j, 0).reshape(len(op), -1)
                gram = matrix @ matrix.T
                mass = np.sum(joined**2)
                pieces.extend([(mass, np.trace(gram @ gram)),
                               (np.sum(acted**2), np.trace(gram @ op @ op))])
                bound *= mass * np.sum((op @ op)**2)
            assert i**4 <= bound*(1+1.e-12)
            wrong = np.vdot(left, np.einsum("ij,uzjr->uzir", z, k))
            bad += abs(wrong-i) > 1.e-7*abs(i)
            worst = max(worst, *(abs(x-y)/max(1., abs(x)) for x, y in pieces))
    assert worst < 1.e-12 and bad == 24
    print("24 tensors. Worst scaled residual", worst, "wrong legs detected", bad)


if __name__ == "__main__":
    enclose()
    contract()
    print("maxrss (platform units)", getrusage(RUSAGE_SELF).ru_maxrss)
