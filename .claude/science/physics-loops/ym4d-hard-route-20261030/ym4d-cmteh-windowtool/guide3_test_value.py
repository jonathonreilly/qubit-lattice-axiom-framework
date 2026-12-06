# GUIDE-3 (not a proof step): Monte Carlo check of E[phi.psi] = 3k(4-k^2)^(-5/2) for standardized
# R^3 Gaussians with per-component correlation k, phi(x) = x exp(-|x|^2/2), psi(y) = y exp(-|y|^2/2).
import numpy as np
rng = np.random.default_rng(2256)
for k in (0.413720, 0.385830, 0.370619, 1/(4*np.sqrt(3))):
    n = 2_000_000
    x = rng.standard_normal((n, 3)); z = rng.standard_normal((n, 3)); y = k*x + np.sqrt(1-k*k)*z
    v = np.sum(x*y, 1)*np.exp(-0.5*np.sum(x*x, 1) - 0.5*np.sum(y*y, 1))
    print(f"k={k:.6f}  MC={v.mean():.5f} +- {v.std()/np.sqrt(n):.5f}  formula={3*k*(4-k*k)**-2.5:.5f}"
          f"  bound 3k/32={3*k/32:.5f}")
