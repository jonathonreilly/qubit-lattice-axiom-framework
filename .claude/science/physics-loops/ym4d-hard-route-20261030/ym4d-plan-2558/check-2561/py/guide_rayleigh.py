#!/usr/bin/env python3
"""
Guide 2b of check Ic (FINISH row 2561).  A GUIDE, never a proof step.

Object: the trial-function bound of N7.  For the one-link law mu_kappa ~ exp(kappa e.x) dHaar on S^3
and a unit v perp e, the Rayleigh quotient of v.x is  E|grad(v.x)|^2 / Var(v.x) = (1 - sigma^2)/sigma^2,
sigma^2 = I_2(kappa) / (kappa I_1(kappa)).  It is an upper bound for the smallest nonzero eigenvalue.

DECLARED BEFORE THE FIRST RUN:
  the bound is  kappa + 1/2 + O(1/kappa)  (my expansion: kappa + 1/2 + 1.875/kappa), and at kappa = 0+ it is 3;
  it must not lie below the eigenvalue lambda_1 computed in guide 2 by more than that guide's
  discretization error (the size of its computed zero mode).
  ADVERSE to N7 (or to guide 2) if for some kappa in {1, 4, 16, 64, 256, 1024}
      bound < lambda_1(guide 2) - 1e-3,
  or if |bound - (kappa + 1/2)| > 3/kappa for some kappa >= 16.
  (kappa = 4096 is printed but not judged: guide 2's zero mode is off by 8e-3 there.)
"""
from scipy.special import ive

# lambda_1 from guide_poincare.log (copied by hand from that log)
GUIDE2 = {1.0: 3.1323, 4.0: 4.8782, 16.0: 16.5449, 64.0: 64.5101, 256.0: 256.5024,
          1024.0: 1024.5000, 4096.0: 4096.4899}

if __name__ == "__main__":
    print("guide_rayleigh.py: Rayleigh quotient of v.x, 1/sigma^2 - 1 = kappa I_1/I_2 - 1")
    bad = False
    for kappa in (1e-3, 1.0, 4.0, 16.0, 64.0, 256.0, 1024.0, 4096.0):
        bound = kappa * ive(1, kappa) / ive(2, kappa) - 1.0
        line = f"kappa={kappa:9.3f}  bound={bound:.4f}  bound-(kappa+1/2)={bound - kappa - 0.5:+.5f}"
        if kappa in GUIDE2:
            line += f"  guide2 lambda_1={GUIDE2[kappa]:.4f}  bound-lambda_1={bound - GUIDE2[kappa]:+.4f}"
            if kappa <= 1024.0 and bound < GUIDE2[kappa] - 1e-3:
                bad = True
        if 16.0 <= kappa and abs(bound - kappa - 0.5) > 3.0 / kappa:
            bad = True
        print(line)
    print("criterion (adverse to N7 or to guide 2 if True):", bad)
