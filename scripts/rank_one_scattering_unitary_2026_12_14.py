#!/usr/bin/env python3
"""Exact checks for RANK_ONE_SCATTERING_UNITARY_BOUNDED_THEOREM_NOTE_2026-12-14.

Builds S = 1 + (s - 1) |v><v| over Gaussian rationals in dimensions 1 to 3
and checks S* S = S S* = 1 exactly when |v| = 1 and |s| = 1. Two controls
must fail: a phase off the unit circle, and a vector that is not a unit
vector. Instances are evidence for the reader; the Lean declaration
RankOneScattering.scattering_unitary is the proof.
"""
from __future__ import annotations

import sys
from fractions import Fraction as F

AUDIT_TIMEOUT_SEC = 30


class Q:
    """Exact complex number with rational parts."""

    def __init__(self, re, im=0):
        self.re, self.im = F(re), F(im)

    def __add__(self, o):
        return Q(self.re + o.re, self.im + o.im)

    def __sub__(self, o):
        return Q(self.re - o.re, self.im - o.im)

    def __mul__(self, o):
        return Q(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    def conj(self):
        return Q(self.re, -self.im)

    def norm2(self):
        return self.re * self.re + self.im * self.im

    def __eq__(self, o):
        return self.re == o.re and self.im == o.im


def scattering(v, s):
    n = len(v)
    c = s - Q(1)
    return [[(Q(1) if i == j else Q(0)) + c * v[i] * v[j].conj() for j in range(n)]
            for i in range(n)]


def adjoint(a):
    return [[a[j][i].conj() for j in range(len(a))] for i in range(len(a))]


def mul(a, b):
    n = len(a)
    out = []
    for i in range(n):
        row = []
        for j in range(n):
            acc = Q(0)
            for k in range(n):
                acc = acc + a[i][k] * b[k][j]
            row.append(acc)
        out.append(row)
    return out


def is_identity(a):
    return all(a[i][j] == (Q(1) if i == j else Q(0)) for i in range(len(a)) for j in range(len(a)))


def unitary(v, s):
    m = scattering(v, s)
    return is_identity(mul(adjoint(m), m)) and is_identity(mul(m, adjoint(m)))


def norm2(v):
    return sum((x.norm2() for x in v), F(0))


CASES = [
    ("joint model E=C, v=1, s=i", [Q(1)], Q(0, 1)),
    ("C^2, v=(3/5, 4i/5), s=(3+4i)/5", [Q(F(3, 5)), Q(0, F(4, 5))], Q(F(3, 5), F(4, 5))),
    ("C^3, v=(1/3, 2/3, 2i/3), s=-1", [Q(F(1, 3)), Q(F(2, 3)), Q(0, F(2, 3))], Q(-1)),
    ("C^3, v=(2/7, 3/7, 6/7), s=(5-12i)/13", [Q(F(2, 7)), Q(F(3, 7)), Q(F(6, 7))], Q(F(5, 13), F(-12, 13))),
]


def main() -> int:
    failures = 0
    for name, v, s in CASES:
        ok = norm2(v) == 1 and s.norm2() == 1 and unitary(v, s)
        failures += not ok
        print(f"{'PASS' if ok else 'FAIL'} instance {name}: |v|^2={norm2(v)} |s|^2={s.norm2()}")

    v, s = [Q(F(3, 5)), Q(0, F(4, 5))], Q(2)
    ok = s.norm2() != 1 and not unitary(v, s)
    failures += not ok
    print(f"{'PASS' if ok else 'FAIL'} control phase off the circle (s=2): not unitary, as expected")

    v, s = [Q(1), Q(1)], Q(0, 1)
    ok = norm2(v) != 1 and not unitary(v, s)
    failures += not ok
    print(f"{'PASS' if ok else 'FAIL'} control vector not unit (|v|^2=2, s=i): not unitary, as expected")

    print(f"SUMMARY: {'PASS' if failures == 0 else 'FAIL'} ({failures} failures)")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
