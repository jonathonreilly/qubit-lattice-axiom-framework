#!/usr/bin/env python3
"""Guide G4b (check 2548): the masked chessboard estimate behind (V16) on a torus with a side of length 4.

Z_2 lattice gauge theory on the 4 x 2 x 2 torus, weight prod_p exp(-beta_p (1 - sigma_p)), beta_p = beta/2 on the
masked plaquettes of ONE orientation plane and beta elsewhere.  A different data path from chess.py (which
enumerated all 2^24 configurations of the 2 x 2 x 2 torus): here the partition function is computed from the
high-temperature expansion,
    Z_J = 2^links * prod_p [exp(-beta_p) cosh(beta_p)] * S_J,   S_J = sum over closed plaquette surfaces S of
          prod_{p in S} tanh(beta_p),
and the prefactors cancel exactly in every inequality tested (the letter counts on the two sides agree).
With t2 = tanh(beta/2) rational, t1 = tanh(beta) = 2 t2/(1 + t2^2) is rational and all tests are exact integers.

Tests, for masks J in the plane (0,1) (direction 0 of length 4 lies IN the plane: site reflections, masks at
half-integer layers) and in the plane (1,2) (direction 0 is perpendicular: bond-bisecting reflections, masks at
integer layers):
  chessboard : S_J^V <= S_all^|J| * S_0^(V-|J|),  V = 16 plaquettes of the plane;
  one step   : S(AB)^2 <= S(A A^rev) * S(B^rev B) for both cuts of the length-4 direction and for the two
               directions of length 2.
An exact finite example is a guide, never a proof step.
"""
import itertools
import random
import sys
from fractions import Fraction
import numpy as np

L = (4, 2, 2)
SITES = list(itertools.product(range(L[0]), range(L[1]), range(L[2])))
SIDX = {s: i for i, s in enumerate(SITES)}
V = len(SITES)


def shift(s, mu, k=1):
    s = list(s)
    s[mu] = (s[mu] + k) % L[mu]
    return tuple(s)


def link(s, mu):
    return 3 * SIDX[s] + mu


PLANES = [(0, 1), (0, 2), (1, 2)]


def plaq(s, pl):
    return 3 * SIDX[s] + pl


def boundary(s, pl):
    mu, nu = PLANES[pl]
    ls = [link(s, mu), link(shift(s, mu), nu), link(shift(s, nu), mu), link(s, nu)]
    b = 0
    for l in ls:
        b ^= (1 << l)
    assert bin(b).count("1") == 4, "degenerate plaquette"
    return b


NP = 3 * V
BND = [0] * NP
for s in SITES:
    for pl in range(3):
        BND[plaq(s, pl)] = boundary(s, pl)

# kernel of the boundary map over GF(2): all closed surfaces
rows = [(BND[p], 1 << p) for p in range(NP)]
basis = []
pivots = {}
for b, comb in rows:
    while b:
        hb = b.bit_length() - 1
        if hb in pivots:
            pb, pc = pivots[hb]
            b ^= pb
            comb ^= pc
        else:
            pivots[hb] = (b, comb)
            break
    if b == 0:
        basis.append(comb)
assert len(basis) == V + 2, len(basis)        # cubes modulo one relation, plus the three torus sections
surf = np.array([0], dtype=np.uint64)
for b in basis:
    surf = np.concatenate([surf, surf ^ np.uint64(b)])
assert len(surf) == 2 ** (V + 2)
NTOT = np.bitwise_count(surf).astype(np.int64)


HIST = {}


def hist_of(maskbits):
    """counts of closed surfaces by (number of plaquettes, number of masked plaquettes); independent of beta."""
    h = HIST.get(maskbits)
    if h is None:
        nj = np.bitwise_count(surf & np.uint64(maskbits)).astype(np.int64)
        h = np.bincount(NTOT * 64 + nj, minlength=(NP + 1) * 64)
        nz = np.nonzero(h)[0]
        h = [(int(k) // 64, int(k) % 64, int(h[k])) for k in nz]
        HIST[maskbits] = h
    return h


def S_of(maskbits, t1, t2):
    """exact integer S_J * q1^NP * q2^V, where t1 = p1/q1 = tanh(beta), t2 = p2/q2 = tanh(beta/2).
    The scaling is the same for every mask, and every inequality tested is homogeneous."""
    p1, q1, p2, q2 = t1.numerator, t1.denominator, t2.numerator, t2.denominator
    tot = 0
    for n, k, c in hist_of(maskbits):
        tot += c * p1 ** (n - k) * q1 ** (NP - (n - k)) * p2 ** k * q2 ** (V - k)
    return tot


def mask_from_fn(pl, fn):
    m = 0
    for s in SITES:
        if fn(s):
            m |= 1 << plaq(s, pl)
    return m


def run(pl, t2, nsample, rng):
    t1 = 2 * t2 / (1 + t2 * t2)
    cache = {}

    def S(bits):
        if bits not in cache:
            cache[bits] = S_of(bits, t1, t2)
        return cache[bits]

    S0 = S(0)
    Sall = S(mask_from_fn(pl, lambda s: True))
    # structured masks plus random ones; a mask is a 0/1 function on the 16 sites
    fns = []
    for s0 in SITES:
        fns.append({s0})
    for k in range(L[0]):
        fns.append({s for s in SITES if s[0] == k})
        fns.append({s for s in SITES if s[0] in (k, (k + 1) % 4)})
        fns.append({s for s in SITES if s[0] in (k, (k + 2) % 4)})
    fns.append({s for s in SITES if (s[0] + s[1] + s[2]) % 2 == 0})
    fns.append({s for s in SITES if s[1] == 0})
    fns.append({s for s in SITES if s[2] == 0})
    for _ in range(nsample):
        dens = rng.choice([0.15, 0.3, 0.5, 0.7, 0.85])
        fns.append({s for s in SITES if rng.random() < dens})
    cb_viol = 0
    os_viol = 0
    cb_n = 0
    os_n = 0
    worst = 0.0
    for J in fns:
        bits = mask_from_fn(pl, lambda s: s in J)
        SJ = S(bits)
        nJ = len(J)
        cb_n += 1
        lhs = SJ ** V
        rhs = Sall ** nJ * S0 ** (V - nJ)
        if lhs > rhs:
            cb_viol += 1
        if 0 < nJ < V:
            r = float(Fraction(lhs, rhs))
            if r > worst:
                worst = r
        # one-step reflections in direction 0 (length 4): word a_0 a_1 a_2 a_3 of transverse patterns
        a = [{(s[1], s[2]) for s in J if s[0] == k} for k in range(4)]
        for (wa, wb) in (((a[0], a[1], a[1], a[0]), (a[3], a[2], a[2], a[3])),
                         ((a[1], a[1], a[2], a[2]), (a[0], a[0], a[3], a[3]))):
            ba = mask_from_fn(pl, lambda s: (s[1], s[2]) in wa[s[0]])
            bb = mask_from_fn(pl, lambda s: (s[1], s[2]) in wb[s[0]])
            os_n += 1
            if SJ * SJ > S(ba) * S(bb):
                os_viol += 1
        # one-step reflections in the directions of length 2
        for mu in (1, 2):
            other = [d for d in range(3) if d != mu]
            b = [{(s[other[0]], s[other[1]]) for s in J if s[mu] == k} for k in range(2)]
            b0 = mask_from_fn(pl, lambda s: (s[other[0]], s[other[1]]) in b[0])
            b1 = mask_from_fn(pl, lambda s: (s[other[0]], s[other[1]]) in b[1])
            os_n += 1
            if SJ * SJ > S(b0) * S(b1):
                os_viol += 1
    return cb_viol, cb_n, os_viol, os_n, worst


def main():
    rng = random.Random(2548)
    nsample = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    print("Z_2 gauge theory, 4x2x2 torus, %d closed surfaces, exact rationals; masks in one plane" % len(surf))
    for pl, kind in ((0, "plane (0,1): length-4 direction in the plane (site reflections)"),
                     (2, "plane (1,2): length-4 direction perpendicular (bond-bisecting reflections)")):
        print("  " + kind)
        for t2 in (Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(3, 4), Fraction(9, 10)):
            cbv, cbn, osv, osn, worst = run(pl, t2, nsample, rng)
            t1 = 2 * t2 / (1 + t2 * t2)
            print("     tanh(beta/2) = %-5s tanh(beta) = %-8s chessboard violations %d/%d, one-step violations %d/%d, "
                  "largest lhs/rhs over proper masks = %.6f" % (t2, t1, cbv, cbn, osv, osn, worst))


if __name__ == "__main__":
    main()
