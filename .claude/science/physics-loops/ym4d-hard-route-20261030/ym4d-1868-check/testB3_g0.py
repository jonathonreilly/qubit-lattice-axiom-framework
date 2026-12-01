"""Row 2030 test B3: the constant-lift value g(0) = int F(k,0) dk/(2pi)^4 should vanish (row 1868 L183:
gauge shift of the charged momenta). Tensor midpoint grids N = 4, 6, 8; the integrand is analytic and
periodic, so the grid mean should tend to zero quickly. Float corroboration only."""
import sys, itertools as it
sys.path.insert(0, '/Users/jonreilly/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-1868-check')
sys.path.append('/Users/jonreilly/Library/Python/3.13/lib/python/site-packages')
import numpy as np
import blochB as bb
built = bb.build(0.0)
for N in (4, 6, 8):
    nodes = (np.arange(N) + 0.5) * 2*np.pi/N
    vals = []; absv = []
    for k in it.product(nodes, repeat=4):
        ch, ne, _, L = bb.F(k, 0.0, built)
        vals.append(ch + ne); absv.append(abs(ch))
    print(f"N={N}: grid mean of F(k,0) = {np.mean(vals):.3e}; mean |F_ch(k,0)| = {np.mean(absv):.3f}; L(0) = {L:.1e}", flush=True)
