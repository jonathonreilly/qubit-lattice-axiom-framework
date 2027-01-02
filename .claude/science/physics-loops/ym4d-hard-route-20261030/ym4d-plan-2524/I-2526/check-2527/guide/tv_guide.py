# Floating-point GUIDE only (never a proof step).  Check 2527, section on INPUT 5.6.
# Total variation distance between the two single-link conditional laws on SU(2):
#   p1 ~ exp(6 beta a0)            (all six staples equal to the identity)
#   p2 ~ exp(beta (5 a0 + a3))     (one staple changed to diag(i,-i))
# Haar measure on SU(2) = S^3 projects to the uniform measure on the unit disk in (a0, a3).
import math
def tv(beta, n=700):
    # midpoint rule in polar coordinates on the unit disk
    z1 = z2 = 0.0
    cells = []
    for i in range(n):
        r = (i + 0.5) / n
        for j in range(n):
            t = 2 * math.pi * (j + 0.5) / n
            x, y = r * math.cos(t), r * math.sin(t)
            wgt = r  # area weight up to a constant
            e1 = math.exp(6 * beta * (x - 1.0))                         # shifted by the maximum
            e2 = math.exp(beta * (5 * x + y - math.sqrt(26.0)))
            z1 += wgt * e1; z2 += wgt * e2
            cells.append((wgt, e1, e2))
    return 0.5 * sum(w * abs(e1 / z1 - e2 / z2) for (w, e1, e2) in cells)
print("beta    TV      6*TV   (guide; midpoint rule 700x700)")
for beta in (0.05, 0.1, 0.17, 0.2, 0.5, 1.0, 2.0, 4.0, 8.0, 16.0, 32.0, 64.0):
    v = tv(beta)
    print(f"{beta:6.2f}  {v:.4f}  {6*v:.3f}")
