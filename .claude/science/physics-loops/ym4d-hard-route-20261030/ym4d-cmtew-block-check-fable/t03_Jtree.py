"""Control 3: integral of the matched closed-square integrand g over the zone
(tree slice, two charged colours) against the finite-p exact-lift value.
Criteria (before the run): reflection symmetry of g to 1e-9; the L-sequence
must converge; the limit must agree with the Richardson value of oneloop.py
(about -1.31) to the accuracy of both."""
import sys, time, numpy as np
import sys2, integ
S = sys2.System('tree', 'c')
rng = np.random.default_rng(3)
k = rng.uniform(-np.pi, np.pi, 4)
g = S.g_parts(k).sum()
for ax in range(4):
    k2 = k.copy(); k2[ax] = -k2[ax]
    print('reflect axis', ax, 'diff', S.g_parts(k2).sum() - g)
for L in [int(a) for a in sys.argv[1:]]:
    t0 = time.time()
    parts = integ.average(S.g_parts, L)
    print('L', L, 'parts', parts, 'J_perp(matched, tree) =', parts.sum(), 'secs', round(time.time()-t0,1), flush=True)
