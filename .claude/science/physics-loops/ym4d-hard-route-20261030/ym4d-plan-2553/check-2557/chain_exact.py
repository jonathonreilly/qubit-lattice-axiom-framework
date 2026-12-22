#!/usr/bin/env python3
"""Exact test (Fractions) of the ASSEMBLED tree estimate of A section 4.3-4.4
in dimension one, row 2557 check.  Exact finite test, never a proof step.

Ring of N sites, nearest-neighbour positive law, not translation invariant.
D = interval of t sites, lam = one of its sites, T = interval of side
2^k - 1 with 2^k >= 2t.  Dimension-one form of (37)+(38)+(39), summed over
ALL origins of D and averaged over the offsets of D in T:

   sum_D d_D(lam)  <=  sum_r  N_r * SA_r  +  2 * SG_{k+1},

 SA_r = sum over all origins of A(Q), Q of side 2^r - 1,
 SG_r = sum over all origins of G(Q) = ||R_{Q-} R_{Q+} h||^2,
 N_r  = sum over the 2^{k-r} positions of a descendant of side 2^r - 1 of the
        exact probability (uniform offset) that it is refined.
This checks the bookkeeping "for a fixed offset the descendant runs through
every origin once" and the stride normalisation, with exact N_r.
Also checked exactly: A's count bound N_r <= 2^{k-r} * 3 * 2^r / (2^k - t)
(three planes in dimension one).
Criterion fixed before the run: the inequality holds in every instance.
Control: the same inequality without the mixed term 2*SG must fail somewhere.
"""
import random, sys
from fractions import Fraction as Fr
sys.argv = [sys.argv[0], "none"] + sys.argv[1:]
src = open('spin_exact.py').read()
exec(compile(src[:src.index("if MODE in (\"all\", \"28\"):")], 'spin_exact_head', 'exec'))
random.seed(4041)


def refined_positions(k, t, off, lam_pos):
    """positions (start, kk) of refined nodes, coordinates relative to T."""
    out = []
    stack = [(0, k)]
    while stack:
        s, kk = stack.pop()
        sd = (1 << kk) - 1
        lo, hi = s - off, s - off + sd - 1
        if 0 <= lo and hi < t and not (s <= off + lam_pos <= s + sd - 1):
            continue
        if hi <= -2 or lo >= t + 1:
            continue
        out.append((s, kk))
        stack.extend(kids(s, kk))
    return out


def run(N, t, k, trials):
    side = (1 << k) - 1
    big = (1 << (k + 1)) - 1
    assert (1 << k) >= 2 * t and N >= big + 2
    noff = side - t + 1
    fails = checks = ctrl = 0
    worst = 0.0
    for tr in range(trials):
        law = ring_law(N)
        h = rand_fn(law, random.sample(range(N), random.randint(2, 5)), ncomp=1)
        Vc = {}

        def V(sites):
            m = mask(sites)
            if m not in Vc:
                Vc[m] = law.V(m, h) if m else Fr(0)
            return Vc[m]
        SA = {}
        for r in range(1, k + 1):
            tot = Fr(0)
            for x in range(N):
                UQ = [q for (cs, ck) in kids(x, r) for q in cube(cs, ck, N)]
                tot += V(cube(x, r, N)) - V(UQ)
            SA[r] = tot
        SG = Fr(0)
        for x in range(N):
            (s1, k1), (s2, k2) = kids(x, k + 1)
            SG += law.nrm2(law.R(mask(cube(s1, k1, N)), law.R(mask(cube(s2, k2, N)), h)))
        for lam_pos in range(t):
            lhs = Fr(0)
            for x in range(N):
                Dm = mask(interval(x, t, N))
                PD = law.P(Dm, h)
                lhs += law.nrm2(law.sub(law.P(Dm & ~(1 << ((x + lam_pos) % N)), h), PD))
            Nr = {r: Fr(0) for r in range(1, k + 1)}
            for off in range(noff):
                for (s, kk) in refined_positions(k, t, off, lam_pos):
                    Nr[kk] += Fr(1, noff)
            for r in range(1, k + 1):
                assert Nr[r] <= Fr((1 << (k - r)) * 3 * (1 << r), noff), "count bound"
            first = sum(Nr[r] * SA[r] for r in range(1, k + 1))
            rhs = first + 2 * SG
            checks += 1
            if not lhs <= rhs:
                fails += 1
                print("ASSEMBLED inequality FAILS", N, t, k, lam_pos, float(lhs), float(rhs))
            if rhs > 0:
                worst = max(worst, float(lhs / rhs))
            if lhs > first:
                ctrl += 1
    return checks, fails, worst, ctrl


for (N, t, k, trials) in ((10, 2, 2, 4), (9, 2, 2, 4)):
    r = run(N, t, k, trials)
    print("assembled (37)-(39), ring N=%d, t=%d, k=%d: checks %d, failures %d, largest lhs/rhs %.4f, control without mixed term violated %d times"
          % (N, t, k, r[0], r[1], r[2], r[3]), flush=True)
