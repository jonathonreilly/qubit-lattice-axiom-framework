#!/usr/bin/env python3
"""
Guide 2 of check Ic (FINISH row 2561).  A GUIDE, never a proof step.

Object: the one-link law mu_kappa(dx) ~ exp(kappa e.x) dHaar(x) on S^3 and its Dirichlet form
||grad g||^2.  (53) of I claims ||D g||^2 <= (C/kappa) ||grad g||^2 for large kappa, i.e. the
smallest nonzero eigenvalue lambda_1(kappa) of the generator is at least kappa/C.

Method (different from the compactness argument of I): separate g = G(phi) Y_l(omega); the
substitution psi = G * sqrt(weight), weight = exp(kappa cos phi) sin^2 phi, turns the generator into
    - psi'' + V_l psi,   V_l = (kappa^2/4) sin^2 phi - (3 kappa/2) cos phi - 1 + l(l+1)/sin^2 phi
on (0, pi) with Dirichlet ends.  Second-order finite differences, lowest eigenvalues by bisection.

DECLARED BEFORE THE FIRST RUN:
  l = 0: lowest eigenvalue 0 (constants), next one -> 2 kappa;  l = 1: lowest -> kappa;  l = 2: -> 2 kappa
  (Ornstein-Uhlenbeck limit).  At kappa = 0 the values are those of the round sphere:
  l = 0: 0 then 3;  l = 1: 3;  l = 2: 8.  A state at the antipode would sit near 3 kappa.
  ADVERSE to (53) if for some kappa >= 64 the smallest nonzero eigenvalue over l = 0,1,2 is below
  0.2 kappa, or if lambda_1/kappa decreases by more than a factor 2 between kappa = 64 and 4096.
"""
import numpy as np
from scipy.linalg import eigh_tridiagonal


def lowest(kappa, l, n=40000, k=3):
    h = np.pi / (n + 1)
    phi = h * np.arange(1, n + 1)
    V = 0.25 * kappa ** 2 * np.sin(phi) ** 2 - 1.5 * kappa * np.cos(phi) - 1.0 + l * (l + 1) / np.sin(phi) ** 2
    d = 2.0 / h ** 2 + V
    e = -np.ones(n - 1) / h ** 2
    return eigh_tridiagonal(d, e, select='i', select_range=(0, k - 1), eigvals_only=True)


if __name__ == "__main__":
    print("guide_poincare.py: lowest eigenvalues of the one-link generator, by angular momentum l")
    worst = {}
    for kappa in (0.0, 1.0, 4.0, 16.0, 64.0, 256.0, 1024.0, 4096.0):
        row = []
        lam1 = np.inf
        for l in (0, 1, 2):
            ev = lowest(kappa, l)
            row.append(ev)
            cand = ev[1] if l == 0 else ev[0]
            lam1 = min(lam1, cand)
        worst[kappa] = lam1
        ratio = lam1 / kappa if kappa > 0 else float('nan')
        print(f"kappa={kappa:7.1f}  l=0: {row[0][0]: .4e}, {row[0][1]:.4f}   l=1: {row[1][0]:.4f}   l=2: {row[2][0]:.4f}"
              f"   lambda_1={lam1:.4f}   lambda_1/kappa={ratio:.4f}")
    bad = any(worst[k] < 0.2 * k for k in worst if k >= 64) or (worst[4096.0] / 4096.0 < 0.5 * worst[64.0] / 64.0)
    print("criterion (adverse to (53) if True):", bad)
