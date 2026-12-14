#!/usr/bin/env python3
"""Exact checks for FINITE_TOTAL_MASS_BOUND_BOUNDED_THEOREM_NOTE_2026-12-14.

Checks (|s| m)^2 <= (sum e)^2 - (sum u)^2 in rational arithmetic on the joint
model and fixed families that satisfy the hypotheses, and two controls that
must fail: mixed-sign energies, and the sum without cross terms. Instances
are evidence for the reader; the Lean declaration
CurrentMassThreshold.finite_total_mass_bound is the proof.
"""
from __future__ import annotations

import sys
from fractions import Fraction as F

AUDIT_TIMEOUT_SEC = 30


def hypotheses_hold(m, e, u):
    return all(ei >= 0 and m * m <= ei * ei - ui * ui for ei, ui in zip(e, u))


def gap(m, e, u):
    """Right side minus left side of the bound."""
    n = len(e)
    return sum(e) ** 2 - sum(u) ** 2 - (n * m) ** 2


FAMILIES = [
    ("joint model", F(1), [F(1), F(1)], [F(0), F(0)]),
    ("empty family", F(3), [], []),
    ("negative m", F(-2), [F(5), F(3)], [F(1), F(-1)]),
    ("boundary pair", F(3), [F(5), F(5)], [F(4), F(-4)]),
    ("three mixed", F(1, 2), [F(2), F(3, 2), F(7, 3)], [F(1), F(-1), F(2)]),
]


def main() -> int:
    failures = 0
    for name, m, e, u in FAMILIES:
        ok_h = hypotheses_hold(m, e, u)
        g = gap(m, e, u)
        ok = ok_h and g >= 0
        failures += not ok
        print(f"{'PASS' if ok else 'FAIL'} instance {name}: hypotheses={ok_h} gap={g}")

    # Control 1: drop the sign hypothesis. e = (1, -1) still has e_i^2 - u_i^2 = 1.
    m, e, u = F(1), [F(1), F(-1)], [F(0), F(0)]
    sign_needed = (not hypotheses_hold(m, e, u)
                   and all(m * m <= ei * ei - ui * ui for ei, ui in zip(e, u))
                   and gap(m, e, u) < 0)
    failures += not sign_needed
    print(f"{'PASS' if sign_needed else 'FAIL'} control mixed-sign energies: "
          f"right side {sum(e) ** 2 - sum(u) ** 2}, left side {(len(e) * m) ** 2}; bound fails as expected")

    # Control 2: without cross terms the right side is sum_i (e_i^2 - u_i^2).
    m, e, u = F(1), [F(1), F(1)], [F(0), F(0)]
    diagonal = sum(ei * ei - ui * ui for ei, ui in zip(e, u))
    cross_needed = diagonal < (len(e) * m) ** 2 <= sum(e) ** 2 - sum(u) ** 2
    failures += not cross_needed
    print(f"{'PASS' if cross_needed else 'FAIL'} control no cross terms: "
          f"diagonal sum {diagonal} < left side {(len(e) * m) ** 2}; cross terms carry the bound")

    print(f"SUMMARY: {'PASS' if failures == 0 else 'FAIL'} ({failures} failures)")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
