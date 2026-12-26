#!/usr/bin/env python3
"""Exact integer counts for section 5 of cmtey-crux-fable.md (finite subgroups of SU(2) at beta = infinity).
Integer arithmetic only.  This script is a cross-check (a guide); the proof in the note is the centraliser recursion,
and the Q_8 counts are also checked by the Lean kernel (Q8Counts.lean).

Elements are unit quaternions with doubled integer coordinates (2a, 2b, 2c, 2d).
Q_8  = {+-1, +-i, +-j, +-k};  2T = Q_8 together with the sixteen (+-1 +-i +-j +-k)/2.
For a group G and a twist tau = (tau_ab) in {0,1}^(pairs a<b of 4 directions):
  N(tau) = #{(g_1..g_4) in G^4 : g_a g_b = (-1)^tau_ab g_b g_a for all a < b}.
N(0) = c_4(G), the number of commuting 4-tuples.  Z^tau/Z at beta = infinity equals N(tau)/N(0).
"""
import itertools
from fractions import Fraction
from math import log


def qmul(p, q):
    a1, b1, c1, d1 = p
    a2, b2, c2, d2 = q
    r = (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2,
         a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
         a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2,
         a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)
    assert all(x % 2 == 0 for x in r)
    return tuple(x // 2 for x in r)


def neg(p):
    return tuple(-x for x in p)


def q8():
    out = []
    for k in range(4):
        for s in (2, -2):
            v = [0, 0, 0, 0]
            v[k] = s
            out.append(tuple(v))
    return out


def bt():
    return q8() + [t for t in itertools.product((1, -1), repeat=4)]


def check_group(G):
    S = set(G)
    for p in G:
        for q in G:
            assert qmul(p, q) in S
    assert (2, 0, 0, 0) in S and (-2, 0, 0, 0) in S


def counts(G, name):
    check_group(G)
    n = len(G)
    idx = {g: i for i, g in enumerate(G)}
    # rel[i][j] = 0 if commute, 1 if anticommute, 2 otherwise
    rel = [[2] * n for _ in range(n)]
    for i, p in enumerate(G):
        for j, q in enumerate(G):
            pq, qp = qmul(p, q), qmul(q, p)
            if pq == qp:
                rel[i][j] = 0
            elif pq == neg(qp):
                rel[i][j] = 1
    pairs = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    N = {}
    for tup in itertools.product(range(n), repeat=4):
        key = tuple(rel[tup[a]][tup[b]] for a, b in pairs)
        if 2 in key:
            continue
        N[key] = N.get(key, 0) + 1
    c4 = N[(0,) * 6]
    print(f"{name}: order {n}; c_4 = N(0) = {c4}; c_4/|G| = {Fraction(c4, n)}; 15 log(c_4/|G|) = {15 * log(c4 / n):.6f}")
    # single-plane twists
    for k, pr in enumerate(pairs):
        key = tuple(1 if m == k else 0 for m in range(6))
        print(f"  single-plane twist in plane {pr}: N = {N.get(key, 0)}, ratio = {Fraction(N.get(key, 0), c4)}")
    # the eight time-space twists v in Z_2^3: direction 0 is time, planes (0,1), (0,2), (0,3)
    tot = Fraction(0)
    for v in itertools.product((0, 1), repeat=3):
        key = (v[0], v[1], v[2], 0, 0, 0)
        z = Fraction(N.get(key, 0), c4)
        tot += z
        print(f"  time-space twist v = {v}: N = {N.get(key, 0)}, z_v = {z}")
    print(f"  zbar = mean of z_v over the eight v = {tot / 8} = {float(tot / 8):.6f}")
    # centraliser recursion c_k = sum_g c_{k-1}(C_G(g)), checked directly for k = 1..4
    for k in range(1, 5):
        ck = sum(1 for tup in itertools.product(range(n), repeat=k)
                 if all(rel[tup[a]][tup[b]] == 0 for a in range(k) for b in range(a + 1, k)))
        print(f"  c_{k} = {ck}")
    return c4


if __name__ == "__main__":
    counts(q8(), "Q_8")
    counts(bt(), "2T (binary tetrahedral)")
