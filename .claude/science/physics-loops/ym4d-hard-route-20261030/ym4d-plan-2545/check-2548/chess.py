#!/usr/bin/env python3
"""Check 2548, guide G4: the masked chessboard inequality behind (V16) of the source, tested exactly on the
smallest gauge system where the geometry of the mask matters: Z_2 lattice gauge theory on the 2x2x2 torus.

Not a proof step and not SU(2): a finite example that exercises both kinds of reflection used in the proof
(planes through sites for the two directions of the plaquette plane, planes through bond midpoints for the
perpendicular direction) with an arbitrary mask.

All 2^24 link configurations are enumerated.  e_p = 1 - s_p in {0, 2}.  With x = exp(-beta):
  an unreduced frustrated plaquette (coupling beta)   has weight x^2,
  a reduced frustrated plaquette   (coupling beta/2) has weight x.
For a mask J of plaquettes in the (0,1) plane, Z_J(x) is a polynomial with integer coefficients, and the claim is
    Z_J(x)^8 <= Z_all(x)^{|J|} * Z_empty(x)^{8-|J|}      (8 = number of plaquettes in the plane = number of sites),
checked in exact integer arithmetic at rational x = p/q.  The one-step inequalities Z(AB)^2 <= Z(AA') Z(B'B) are
checked too, for each of the three directions.
"""
import itertools
from fractions import Fraction
import numpy as np

L = 2
sites = list(itertools.product(range(L), repeat=3))
sidx = {s: k for k, s in enumerate(sites)}


def shift(s, i):
    t = list(s); t[i] = (t[i] + 1) % L
    return tuple(t)


def link(s, i):
    return 3 * sidx[s] + i


planes = [(0, 1), (0, 2), (1, 2)]
plaq_masks = {}
for s in sites:
    for (i, j) in planes:
        ls = [link(s, i), link(shift(s, i), j), link(shift(s, j), i), link(s, j)]
        assert len(set(ls)) == 4
        plaq_masks[(s, (i, j))] = sum(1 << l for l in ls)
assert len(set(plaq_masks.values())) == 24

n = 1 << 24
conf = np.arange(n, dtype=np.uint32)
pattern = np.zeros(n, dtype=np.uint16)     # bit k set: the (0,1) plaquette at site k is frustrated
other = np.zeros(n, dtype=np.uint8)        # number of frustrated plaquettes in the other two planes
for s in sites:
    par = (np.bitwise_count(conf & np.uint32(plaq_masks[(s, (0, 1))])) & 1).astype(np.uint16)
    pattern |= par << np.uint16(sidx[s])
    for pl in [(0, 2), (1, 2)]:
        other += (np.bitwise_count(conf & np.uint32(plaq_masks[(s, pl)])) & 1).astype(np.uint8)
hist = np.zeros((256, 17), dtype=np.int64)
np.add.at(hist, (pattern.astype(np.int64), other.astype(np.int64)), 1)
assert hist.sum() == n
del conf, pattern, other
hist = [[int(v) for v in row] for row in hist]
pop = [bin(a).count("1") for a in range(256)]


def Z(J, p, q):
    """integer q^56 * Z_J(p/q): sum of counts * x^(2*other + 2*|a minus J| + |a and J|); the exponent is at most 48."""
    tot = 0
    for a in range(256):
        e_in = pop[a & J]
        e_out = pop[a & ~J & 255]
        row = hist[a]
        for E in range(17):
            if row[E]:
                k = 2 * E + 2 * e_out + e_in
                tot += row[E] * p ** k * q ** (56 - k)
    return tot


def reflect_mask(J, direction, kind):
    """image of a mask (set of sites labelling (0,1) plaquettes) under the reflection used for that direction.
    directions 0,1 (in the plane): reflection x_d -> -x_d through the site plane; the plaquette at x goes to the
    plaquette at x with x_d -> -x_d - 1.  direction 2 (perpendicular): x_2 -> 1 - x_2 through bond midpoints."""
    out = 0
    for s in sites:
        if J >> sidx[s] & 1:
            t = list(s)
            if direction in (0, 1):
                t[direction] = (-t[direction] - 1) % L
            else:
                t[direction] = (1 - t[direction]) % L
            out |= 1 << sidx[tuple(t)]
    return out


def halves(J, direction):
    """the two half-words of a mask in a direction: sites with coordinate 0 (A) and 1 (B)."""
    A = sum(1 << sidx[s] for s in sites if (J >> sidx[s] & 1) and s[direction] == 0)
    B = sum(1 << sidx[s] for s in sites if (J >> sidx[s] & 1) and s[direction] == 1)
    return A, B


def main():
    xs = [Fraction(1, 50), Fraction(1, 10), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(9, 10), Fraction(99, 100)]
    print("Z_2 gauge theory, 2x2x2 torus, 2^24 configurations, masks in the (0,1) plane; exact integers")
    for x in xs:
        p, q = x.numerator, x.denominator
        Zs = [Z(J, p, q) for J in range(256)]
        Zall, Zempty = Zs[255], Zs[0]
        bad = 0
        tight = None
        for J in range(256):
            k = pop[J]
            lhs = Zs[J] ** 8
            rhs = Zall ** k * Zempty ** (8 - k)
            if lhs > rhs:
                bad += 1
            if 0 < k < 8:
                r = Fraction(lhs, rhs)
                if tight is None or r > tight[0]:
                    tight = (r, J)
        # one-step reflection inequalities in each direction
        bad1 = 0
        for direction in range(3):
            for J in range(256):
                A, B = halves(J, direction)
                AA = A | reflect_mask(A, direction, None)
                BB = B | reflect_mask(B, direction, None)
                if Zs[J] ** 2 > Zs[AA] * Zs[BB]:
                    bad1 += 1
        print(f"   x = exp(-beta) = {str(x):7s}: chessboard violations {bad}/256, one-step violations {bad1}/768,"
              f" largest ratio lhs/rhs over proper masks = {float(tight[0]):.6f} (mask {tight[1]:08b})")
        # sanity: the mask matters (not every mask of a given size has the same Z)
        if x == Fraction(1, 2):
            by_size = {}
            for J in range(256):
                by_size.setdefault(pop[J], set()).add(Zs[J])
            print("     distinct values of Z_J by |J| at x = 1/2:", {k: len(v) for k, v in sorted(by_size.items())})


if __name__ == "__main__":
    main()
