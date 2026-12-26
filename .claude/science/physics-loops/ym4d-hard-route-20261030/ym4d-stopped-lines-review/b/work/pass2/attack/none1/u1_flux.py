# Free massless transverse field between two pinned slices at distance b on each side of the middle slice.
# Mode k of the varied pin reaches the middle slice with factor sinh(b w)/sinh(2 b w) = 1/(2 cosh(b w)), cosh w = 1 + sum(1-cos k_i).
# Schur's test: max(row sum, column sum) of any array h with |flux| <= h Q is at least the norm of the response, so at least the factor below.
import math
for b in (1, 4, 64, 1024):
    n = 2**16 * b                      # side used in (F), row 2055
    k = 2*math.pi/n                    # smallest nonzero momentum, transverse polarization
    w = math.acosh(1 + (1 - math.cos(k)))
    r1 = 1/(2*math.cosh(b*w)); r2 = 1/(2*math.cosh(2*b*w))
    print(f"b={b:5d}  response at thickness b: {r1:.9f}   at 2b: {r2:.9f}   allowed: {1/16}")
print("mass times b needed for 1/(2 cosh(m b)) <= 1/16:", math.acosh(8))
