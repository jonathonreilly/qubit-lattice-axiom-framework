#!/usr/bin/env python3
"""Exact integer check of the counting step (39) of A section 4.3 in four
dimensions (row 2557 check; exact finite test, not a proof step).

For the actual length rule l(n) = ceil(n/2)+ceil(sqrt n), n > 64, every
shape of a round (j0 of the four sides already split, the next one being
split), and both layers lambda_L, lambda_R, it computes EXACTLY

   N_r = sum over the 2^{4(k-r)} positions q of a potential descendant of
         side 2^r - 1 of  P_offset( q is refined ),

where "refined" means "not stopped" under A's rule (inside D minus the layer,
or wholly beyond the one-cell buffer of D in some coordinate), and the
offset of D in the top cube of side 2^k - 1 is uniform on each axis.
A claims  N_r <= 2^{4(k-r)} * 9 * 2^r / n   and then  <= 36 * 2^{4(k-r)} 2^{r-k}.

The sum is separable over the axes, so it is exact and cheap:
  #nonstopped = prod_i NB_i - (prod_{i != i0} IN_i) * INL_{i0}.
Criterion fixed before the run: zero violations of the first inequality for
all n in 65..NMAX.  Reported also: the largest ratio N_r / claim (how much
slack the union bound over nine planes leaves), and a control with five
planes in place of nine, which must be violated somewhere.
"""
import sys, math
from fractions import Fraction as Fr

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 300


def lrule(n):
    return (n + 1) // 2 + math.isqrt(n - 1) + 1


viol = 0
cases = 0
worst = Fr(0)
ctrl = 0
for n in range(65, NMAX + 1):
    l = lrule(n)
    g = n - l
    k = 1
    while (1 << k) < 2 * n:
        k += 1
    assert (1 << k) < 4 * n
    side = (1 << k) - 1
    for j0 in range(4):                       # sides: l for i < j0, n for i >= j0; split axis j0
        t = [l] * j0 + [n] * (4 - j0)
        noff = [(1 << k) - ti for ti in t]
        assert min(noff) >= n
        for lam_pos in (g - 1, l):            # lambda_L, lambda_R inside the parent interval of length n
            for r in range(1, k + 1):
                a = (1 << r) - 1
                starts = range(0, 1 << k, 1 << r)
                NB = []
                IN = []
                INL = None
                for i in range(4):
                    nb = inn = inl = 0
                    for q in starts:
                        for o in range(noff[i]):
                            beyond = (q + a - 1 <= o - 2) or (q >= o + t[i] + 1)
                            inside = (o <= q) and (q + a - 1 <= o + t[i] - 1)
                            if not beyond:
                                nb += 1
                            if inside:
                                inn += 1
                                if i == j0 and not (q <= o + lam_pos <= q + a - 1):
                                    inl += 1
                    NB.append(nb)
                    IN.append(inn)
                    if i == j0:
                        INL = inl
                prod_nb = 1
                for x in NB:
                    prod_nb *= x
                prod_in = INL
                for i in range(4):
                    if i != j0:
                        prod_in *= IN[i]
                tot_off = 1
                for x in noff:
                    tot_off *= x
                Nr = Fr(prod_nb - prod_in, tot_off)
                claim = Fr((1 << (4 * (k - r))) * 9 * (1 << r), n)
                cases += 1
                if Nr > claim:
                    viol += 1
                    print("VIOLATION n=%d j0=%d r=%d" % (n, j0, r))
                worst = max(worst, Nr / claim)
                if Nr > claim * Fr(5, 9):
                    ctrl += 1
                assert claim <= 36 * (1 << (4 * (k - r))) * Fr(1 << r, 1 << k)
print("cases", cases, "violations", viol, "largest N_r/claim %.6f" % float(worst),
      "control (five planes) violated", ctrl, "times")
