"""Row 2030 test B2: stencil columns S, A, D, E, C, N of row 1880 (ym4d-weak-charged/stencil.py,
read through guide.Symbols) against my finite-p Bloch construction (blochB.py), and the
row-1880 integrand f(k) (guide.integrand) against [p^2] F(k,p) from blochB.
Taylor coefficients in p are extracted by an exact-degree-4 fit on p in {0, +-h, +-2h}.
Float corroboration only."""
import sys
HERE = '/Users/jonreilly/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-1868-check'
AUTH = '/Users/jonreilly/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-weak-charged'
sys.path.insert(0, HERE); sys.path.insert(1, AUTH)
sys.path.append('/Users/jonreilly/Library/Python/3.13/lib/python/site-packages')
import numpy as np
import blochB as bb
import stencil
from guide import Symbols

# index alignment: identical keys and order?
fl = stencil.free_links()
assert fl == bb.LIDX, "link ordering differs"
print("link index maps identical (same tree, same order):", True)

sym = Symbols()

def taylor(fun, h):
    ps = np.array([-2*h, -h, 0.0, h, 2*h])
    vals = [fun(p) for p in ps]
    V = np.vander(ps, 5, increasing=True)
    coef = np.linalg.solve(V, np.stack([np.asarray(v).ravel() for v in vals]))
    shape = np.asarray(vals[0]).shape
    return [c.reshape(shape) for c in coef]

rng = np.random.default_rng(20301868)
pts = [rng.uniform(-np.pi, np.pi, 4) for _ in range(6)] + [np.array([0.3, 2.9, -1.1, 0.7])]
built = {}
def B_at(p):
    if p not in built: built[p] = bb.build(p)
    return built[p]
worst = {}
for k in pts:
    s, a, d, e, c, n, s1, s2 = sym.symbol(k)
    for h in (0.02, 0.01):
        Bc = taylor(lambda p: B_at(p)[1].symbol(k), h)
        Cc = taylor(lambda p: B_at(p)[2].symbol(k), h)
        Nc = taylor(lambda p: B_at(p)[3].symbol(k), h)
        Sm = B_at(0.0)[0].symbol(k)
        errs = {
          'S': np.abs(Sm - s).max(),
          'A=B[p^0]': np.abs(Bc[0] - a).max(),
          'D=B[p^1]': np.abs(Bc[1] - d).max(),
          'E=B[p^2]': np.abs(Bc[2] - e).max(),
          'C=C[p^2]': np.abs(Cc[2] - c).max(),
          'N=N[p^2]': np.abs(Nc[2] - n).max(),
        }
        if h == 0.01:
            for kk, v in errs.items():
                worst[kk] = max(worst.get(kk, 0), v)
    fch, fne = sym.integrand(k)
    Fc = taylor(lambda p: np.array(bb.F(k, p, B_at(p))[:2]), 0.01)
    print("k =", np.round(k, 4), "stencil f_ch, f_n =", f"{fch:.10f} {fne:.10f}",
          " [p^2]F_ch, F_n =", f"{Fc[2][0]:.10f} {Fc[2][1]:.10f}",
          " [p^0]F =", f"{Fc[0][0]:.3e} {Fc[0][1]:.3e}", flush=True)
print("max entrywise |difference| over the points at h = 0.01:")
for kk, v in worst.items():
    print(f"  {kk}: {v:.3e}")
