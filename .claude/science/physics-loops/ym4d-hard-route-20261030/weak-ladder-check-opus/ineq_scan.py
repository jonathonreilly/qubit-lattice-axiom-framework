"""Float scan of (5) prefix inequalities and (6) monotonicity (guide only)."""
import numpy as np
bad5 = 0; bad6 = 0
for th in np.linspace(0, 2*np.pi/3, 2001):
    u = th + 2*np.pi*np.arange(3)/3
    x = np.sort(2-2*np.cos(u)); w = 1-x/3
    for k in (1, 2, 3):
        a, b, c = w[:k].sum(), (w[:k]**2).sum(), (w[:k]**4).sum()
        bad5 += not (b <= a + 1e-12 and a <= 1.5*b + 1e-12 and c >= b/3 - 1e-12)
def f(b, e, t):
    # roots of w^3 - w^2 + b/27 = 0
    r = np.roots([1, -1, 0, b/27]).real
    return np.sum(r**e*np.exp(-t*3*(1-r)))
for e in (2, 4):
    for t in (0, 0.1, 0.5, 1, 3, 10):
        vals = [f(b, e, t) for b in np.linspace(1e-6, 4-1e-6, 400)]
        bad6 += np.any(np.diff(vals) > 1e-12)
print("violations (5):", bad5, " (6):", bad6)
