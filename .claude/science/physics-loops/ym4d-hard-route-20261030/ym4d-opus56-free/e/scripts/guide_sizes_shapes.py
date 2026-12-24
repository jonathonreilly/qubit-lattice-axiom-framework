# GUIDE: largest side (units 1/sqrt(sigma)) needed for S(t;(r t)^3) <= threshold, in the gas model of guide_sizes.py, for several aspects r.
# thresholds: (r, threshold that 4.4 proves or the continuous optimum of growth_optimum.py, ceiling from F*/16)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from guide_sizes import S
rows = [(1.25, 0.0028, 0.0137), (4 / 3, 0.0046, 0.0183), (1.5, 0.0086, 0.0300), (1.5, 0.0092, 0.0300), (5 / 3, 0.0148, 0.0454), (2.0, 0.0275, 0.0890), (2.5, 0.0579, 0.195), (3.0, 0.0910, 0.371), (4.0, 0.165, 1.0)]
for r, now, best in rows:
    out = []
    for c in (now, best):
        lo, hi = 1.5, 9.0
        for _ in range(60):
            L = (lo + hi) / 2
            if S(L / r, L) > c:
                lo = L
            else:
                hi = L
        out.append(hi)
    print('aspect %.3f: side now %.2f (time %.2f), best possible %.2f' % (r, out[0], out[0] / r, out[1]))
