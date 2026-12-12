"""Section 4 record: Fourier (three slices) against the real-space link Hessian."""
import slabk, realspace
from fractions import Fraction
for D, n in ((1, 1), (2, 1), (1, 2), (2, 2), (1, 4), (2, 4), (3, 4), (4, 4)):
    row = []
    for kind in ("uniform", "last", "first"):
        try:
            row.append("%.12f" % slabk.H1(D, n, kind=kind))
        except Exception as e:
            row.append("err:" + type(e).__name__)
    try:
        h, d, v = realspace.H1_real(D, n)
        rs = "%.12f" % h
        fr = Fraction(h).limit_denominator(20000)
    except Exception as e:
        rs, fr = "err:" + type(e).__name__, None
    print("D=%d n=%d  Fourier uniform/last/first: %s | real-space: %s | nearest small fraction %s" % (D, n, " ".join(row), rs, fr), flush=True)
