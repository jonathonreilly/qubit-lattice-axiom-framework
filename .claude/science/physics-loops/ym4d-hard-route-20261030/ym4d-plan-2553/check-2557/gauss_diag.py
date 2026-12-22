#!/usr/bin/env python3
"""Diagnosis of the 5 preset-criterion hits of gauss_guide.py (seed 12,
mass 0.005, rep 6, test (35)).  Replays the same random stream up to the
(35) loop, then repeats that loop verbatim and prints, for every instance
that meets the preset failure criterion, Gamma as computed there (a
difference of large numbers) and Gamma computed as a sum of manifestly
nonnegative pieces, sum over joint components T of (|T|-1) ||h_T||^2."""
import sys, itertools, io, contextlib
import numpy as np
sys.argv = ['gauss_guide.py', '12', '0.005', '6']
src = open('gauss_guide.py').read()
cut = src.index('ch = fl = neg = 0\nworst = 0.0\nfor k in (2, 3):')
ns = {}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(src[:cut], 'gauss_guide_head', 'exec'), ns)
g = ns['g']; A0 = ns['A0']; kids = ns['kids']; cube = ns['cube']; Gi = ns['Gi']; rng = ns['rng']; REP = ns['REP']; TOL = ns['TOL']
print("condition number of the covariance: %.3e" % np.linalg.cond(g.S))
hits = 0
for k in (2, 3):
    for _ in range(12 * REP):
        ox, oy = int(rng.integers(18)), int(rng.integers(18))
        cs = kids(ox, oy, k)
        cubes = [cube(*c) for c in cs]
        UQ = frozenset().union(*cubes)
        vs = [g.V(c, A0) for c in cubes]
        vu = g.V(UQ, A0)
        Gam = sum(vs) - vu
        Gs = sum(Gi(ox, oy, k, i, A0) for i in (0, 1))
        lowhit = Gam < -1e-9 * max(1.0, abs(Gam))
        uphit = Gam > 16 * Gs * (1 + TOL) + 1e-12
        if lowhit or uphit:
            hits += 1
            tot = 0.0
            for T in itertools.product((0, 1), repeat=4):
                if sum(T) < 2:
                    continue
                X = A0
                for bit, c in zip(T, cubes):
                    X = g.R(c, X) if bit else g.P(c, X)
                tot += (sum(T) - 1) * g.n2(X)
            print("k=%d %s: Gamma(diff)=% .3e  Gamma(nonneg form)=% .3e  sum V_C=%.6e  V_UQ=%.6e  16*sumG=%.3e  |Gamma(diff)|/sumV=%.1e"
                  % (k, "lower" if lowhit else "upper", Gam, tot, sum(vs), vu, 16 * Gs, abs(Gam) / max(sum(vs), 1e-300)))
print("preset hits reproduced:", hits)
