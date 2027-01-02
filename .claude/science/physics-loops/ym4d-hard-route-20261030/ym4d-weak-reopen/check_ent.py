#!/usr/bin/env python3
"""Row 2029, Lemma ENT and Lemma SAND: exact interval test on toy spectra.

Run: nice python3 -I -B ym4d-weak-reopen/check_ent.py   (from the lane folder)

Scope. This script tests the algebra of two hand lemmas on finite spectra.
It is NOT a proof of them and it says nothing about the Wilson transfer matrix.
All arithmetic is exact (fractions.Fraction).  Logarithms are enclosed in
rational intervals by the series log x = 2 atanh((x-1)/(x+1)) with an explicit
geometric remainder, after an exact reduction by powers of two.

Spectrum: eigenvalues 2^(-e) with integer e >= 0 and integer multiplicity m.
For integer tau:  Z(tau) = sum m 2^(-e tau)            (exact rational)
                  E(tau) = log 2 * sum e p_e(tau)      (H = -log T)
                  S(tau) = log Z(tau) + tau E(tau)     (von Neumann entropy)
                  J(t)   = 2 log Z(t) - log Z(2t)      (minus log purity)
Tests, for integers a < b:
  (SAND)  S(2t) <= J(t) <= S(t)
  (MONO)  S(b) <= S(a)
  (ENT-d) S(b) (1/a - 1/b) <= log Z(a)/a - log Z(b)/b <= S(a) (1/a - 1/b)
(ENT-d) is the discrete form of  d/dtau [log Z/tau] = -S/tau^2  with S
nonincreasing.  Summed over a = t..2t-1, b = a+1 it brackets J(t)/(2t).
"""
from fractions import Fraction as F
import sys

TERMS = 60


def _atanh_iv(z):
    """Interval for atanh(z), 0 <= z <= 1/3, z rational."""
    assert 0 <= z <= F(1, 3)
    s, p = F(0), z
    z2 = z * z
    for k in range(TERMS):
        s += p / (2 * k + 1)
        p *= z2
    rem = p / ((2 * TERMS + 1) * (1 - z2))  # tail <= z^(2N+1)/((2N+1)(1-z^2))
    return s, s + rem


LN2 = tuple(2 * v for v in _atanh_iv(F(1, 3)))  # log 2 = 2 atanh(1/3)


def log_iv(x):
    """Rational interval containing log x for rational x > 0."""
    x = F(x)
    assert x > 0
    k = 0
    while x > F(3, 2):
        x /= 2
        k += 1
    while x < F(3, 4):
        x *= 2
        k -= 1
    z = (x - 1) / (x + 1)
    if z >= 0:
        lo, hi = _atanh_iv(z)
        lo, hi = 2 * lo, 2 * hi
    else:
        lo, hi = _atanh_iv(-z)
        lo, hi = -2 * hi, -2 * lo
    if k >= 0:
        return lo + k * LN2[0], hi + k * LN2[1]
    return lo + k * LN2[1], hi + k * LN2[0]


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def sub(a, b):
    return a[0] - b[1], a[1] - b[0]


def scale(c, a):
    assert c >= 0
    return c * a[0], c * a[1]


def le(a, b):
    """Certified a <= b up to enclosure width: passes when a.lo <= b.hi.
    Returns (ok, strict) where strict means a.hi <= b.lo."""
    return a[0] <= b[1], a[1] <= b[0]


def Z(spec, tau):
    return sum(F(m, 2 ** (e * tau)) for e, m in spec)


def logZ(spec, tau):
    return log_iv(Z(spec, tau))


def S(spec, tau):
    z = Z(spec, tau)
    ebar = sum(e * F(m, 2 ** (e * tau)) for e, m in spec) / z  # exact
    return add(log_iv(z), scale(tau * ebar, LN2))


def J(spec, t):
    return sub(scale(2, logZ(spec, t)), logZ(spec, 2 * t))


SPECTRA = {
    "two-level": [(0, 1), (1, 1)],
    "degenerate ground pair": [(0, 2), (3, 5)],
    "dense tail": [(0, 1), (1, 7), (2, 40), (3, 300), (5, 10000)],
    "wide gap": [(0, 1), (9, 1000)],
    "pure": [(0, 1)],
    "flat (all equal)": [(2, 17)],
}


def main():
    bad = 0
    strict = 0
    total = 0
    for name, spec in SPECTRA.items():
        for t in (1, 2, 3, 5, 8):
            j, s1, s2 = J(spec, t), S(spec, t), S(spec, 2 * t)
            for lab, (ok, st) in (("S(2t)<=J(t)", le(s2, j)), ("J(t)<=S(t)", le(j, s1))):
                total += 1
                strict += st
                if not ok:
                    bad += 1
                    print("FAIL", name, t, lab)
            lo = hi = F(0)
            for a in range(t, 2 * t):
                b = a + 1
                w = F(1, a) - F(1, b)
                sa, sb = S(spec, a), S(spec, b)
                d = sub(scale(F(1, a), logZ(spec, a)), scale(F(1, b), logZ(spec, b)))
                for lab, (ok, st) in (
                    ("MONO", le(sb, sa)),
                    ("ENT-d lower", le(scale(w, sb), d)),
                    ("ENT-d upper", le(d, scale(w, sa))),
                ):
                    total += 1
                    strict += st
                    if not ok:
                        bad += 1
                        print("FAIL", name, t, a, lab)
                lo += w * sb[0]
                hi += w * sa[1]
            # bracket of J(t)/(2t) by the summed (ENT-d)
            jj = (j[0] / (2 * t), j[1] / (2 * t))
            total += 1
            if not (lo <= jj[1] and jj[0] <= hi):
                bad += 1
                print("FAIL", name, t, "sum bracket")
    width = LN2[1] - LN2[0]
    print(f"log 2 enclosure width < 10^-{len(str(width.denominator // max(width.numerator, 1))) - 1}")
    print(f"tests {total}, certified strict {strict}, failures {bad}")
    print("PASS" if bad == 0 else "FAIL")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
