"""Row 2176, section 4 (M2). Row 2169's bound G_b(w) for minimal binary cycles, evaluated at 17/20.
Formulas copied from ym4d-sheet/cycle_bound.py (row 2169, Codex gpt-6.2-astra): short counts N_F (F <= 32),
lifted tail z (w/z)^A (43/50)^2 (12/19) from area A, z = 6/25. Exact rationals (Python Fractions), no Lean.
Test (a sufficient test of row 2169's style): is there c with 12*G_b(r e^{17c/10}) < c ?
Lower bounds used for the left side: r >= r_lo = 2040/9889, e^u >= 1+u, spin factor >= 4, winding term dropped."""
from fractions import Fraction as F
from math import comb

def projection_bound(span, allowance):
    positions = 3 * span**2 * (span + 1)
    total = 0
    for area in range(0, allowance+1, 2):
        if area in (2, 4, 8):
            continue
        cells = span**3
        max_volume = max(v for v in range(cells+1) if 216*v*v <= area**3)
        solids = sum(comb(cells, v) for v in range(1, max_volume+1)) if area else 1
        repeats = sum(comb(positions, j) * (2**span-1)**j for j in range((allowance-area)//2+1))
        total += solids * (span+1)**area * repeats
    return total

def short_counts():
    counts = {6: 4, 8: 0, 10: 60}
    for area in range(12, 33, 2):
        cut = 4*area*counts.get(area-4, 0)
        cut += 2*area*sum(n * counts.get(area-2-i, 0) for i, n in counts.items())
        boxes = 128 + 4*sum(projection_bound(span, area-6*span) for span in range(2, (area-4)//6+1))
        counts[area] = cut + (area*boxes+5)//6
    return counts

N = short_counts()
z = F(6,25); TAILC = z*F(43,50)**2*F(12,19)
def Gb(w):
    """best value of row 2169's bound over the cut area A (short counts below A, corner-growth tail from A)"""
    best = None
    for A in range(12, 35, 2):
        v = sum(n*w**a for a,n in N.items() if a < A) + TAILC*(w/z)**A
        if best is None or v < best[0]: best = (v, A)
    return best

r_lo = F(2040,9889)
v0, A0 = Gb(r_lo)
print("w = r_lo(17/20) = %.6f : best cut area %d, G_b = %.6e, cube part %.6e, 12 G_b = %.5f" % (float(r_lo), A0, float(v0), float(4*r_lo**6), float(12*v0)))
for A in (18, 24, 30, 34):
    print("   tail from area %d at w = r_lo: %.3e" % (A, float(TAILC*(r_lo/z)**A)))
# grid test: g(c_i) > c_{i+1} for all c in [0, c*], c* = first grid c with w(c) >= z (bound infinite beyond)
step = F(1,2000); c = F(0); ok = True; n = 0
while True:
    w = r_lo*(1+F(17,10)*c)
    if w >= z: break
    g = 12*Gb(w)[0]
    if not g > c+step: ok = False; print("FIXED POINT POSSIBLE near c =", float(c), float(g)); break
    c += step; n += 1
print("grid points checked:", n, " last c = %.4f"%float(c), " no c with 12 G_b(r e^{17c/10}) <= c :", ok)
print("cube-only rooted price: 48 r_lo^6 = %.6f" % float(48*r_lo**6))
# area at which the corner-growth tail drops below 1e-5 at w = 0.2087
w = F(2087,10000); A = 12
while TAILC*(w/z)**A > F(1,10**5): A += 2
print("corner-growth tail < 1e-5 at w = 0.2087 needs cut area >= %d ; N_F w^F at F = 26..32: %s" % (A, ["%.1e"%float(N[a]*w**a) for a in (26,28,30,32)]))
