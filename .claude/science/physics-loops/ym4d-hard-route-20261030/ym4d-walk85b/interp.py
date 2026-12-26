# Row 2180. Exact rationals for the Lean statements; floats only in the GUIDE block.
from fractions import Fraction as F
import math
r_lo = F(2040, 9889)            # r(17/20) >= r_lo (rows 2173/2176)
z = F(23, 100)                  # corner-growth fugacity (row 2178, unchecked)
x0 = F(1999, 10000)             # walk-table fugacity below the walk pole
print("exact checks")
print(" holderExp  2090^25 <= 1999^17 * 2300^8 :", 2090**25 <= 1999**17 * 2300**8)
print(" holderExp7 2083^10 <= 1999^7 * 2300^3  :", 2083**10 <= 1999**7 * 2300**3)
print(" cubeRoom   :", 48*17**6*(10000+600+36)*1000 < 5*80**6*10000)
# pole of the walk side: x0 < 1/5 needs no kernel; w must exceed r_lo
print(" r_lo > 2062/10^4 :", r_lo > F(2062, 10000), " r_lo < z:", r_lo < z)
# density obstruction for the piece encoding: (4*t0/delta^2)^(1/6) * x vs u0
# with delta <= 1/24 forced by 24 attachment links on a cube piece (delta*e*24 <= 1 is necessary: delta < 1/65)
print(" pieceDensity 4*65^2 * 2063^6 * 1000^6 > 228^6 * 10^24 :", 4*65**2 * 2063**6 * 1000**6 > 228**6 * 10**24)
print("GUIDE (floating point)")
r = float(r_lo); zf = float(z); xf = float(x0)
for mu0 in (7.4e-5, 1.5e-4, 2e-4, 3e-4, 5e-4, 1.64e-3):
    c = 0.0; ok = False
    for it in range(400):
        w = r*math.exp(1.7*c)
        if w >= zf: break
        th = math.log(zf/w)/math.log(zf/xf)
        tail = mu0**th * (6*zf)**(1-th) if th <= 1 else mu0*(w/xf)**10
        cn = 48*w**6*1.0003 + tail
        if abs(cn-c) < 1e-12: ok = True; break
        c = cn
    print(" walk-side non-cube mass %.2e at x0: %s c=%.5f w=%.5f" % (mu0, "PASS" if ok else "FAIL", c, r*math.exp(1.7*c)))
