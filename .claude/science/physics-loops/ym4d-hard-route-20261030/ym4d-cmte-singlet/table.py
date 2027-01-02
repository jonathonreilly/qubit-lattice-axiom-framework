"""Row 2209 summary table from chain.py intervals (exact rational, outward rounded)."""
import sys, io
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from fractions import Fraction as F
from chain import run, I
def fmt(x): return "[%.10e, %.10e] (width %.1e)" % (float(x.lo), float(x.hi), float(x.hi - x.lo))
for s in [F(1,5), F(2,5), F(3,5), F(4,5), F(6,5), F(2), F(12,5)]:
    a, res = run(s, out=io.StringIO())
    t = a[1]; t4 = t*t*t*t
    th1 = res[2]/res[1]; th2 = res[3]/res[2]
    approx = t4*(1+3*a[2]) - 4*t4*t*t
    print("s=%s" % s)
    print("  c1 =", fmt(res[1])); print("  c2 =", fmt(res[2])); print("  c3 =", fmt(res[3]))
    print("  theta1 =", fmt(th1)); print("  theta2 =", fmt(th2))
    print("  theta1/t^4 =", fmt(th1/t4), " theta2/theta1 - 1 =", fmt(th2/th1 - 1))
    print("  2nd-order t^4(1+3a_1)-4t^6 =", fmt(approx))
