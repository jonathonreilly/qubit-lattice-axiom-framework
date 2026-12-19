"""F1 and F7 (and an F2 cross-check) on the full real-space slab with rooting w_o = 1. GUIDE only."""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import scipy.sparse as sp
from wall import Slab, assemble

def dense_H(slab):
    S, g, r, c, v = assemble(slab)
    n = 3 * slab.nlinks
    H = sp.coo_matrix((v, (r, c)), shape=(n, n)).toarray()
    return S, g, H

for s in (3, 4):
    t0 = time.time()
    for alpha in (0.3, 1.0):
        slab = Slab(s, s, alpha, root=True)
        S, g, H = dense_H(slab)
        keep = np.where(np.abs(H).sum(1) > 0)[0]
        print(f"F1 s={s} alpha={alpha}: max|grad|={np.abs(g).max():.3e}, "
              f"S={S:.15f}, s^4(1-cos(alpha/s^2))={s**4*(1-np.cos(alpha/s**2)):.15f}, "
              f"min eig (rooted)={np.linalg.eigvalsh(H[np.ix_(keep,keep)]).min():.4e}")
    # F(s) in real space by 5-point stencil, rooted
    eps = 0.05 * s**2 / 16
    Hs = []
    for a in (-2*eps, -eps, 0, eps, 2*eps):
        slab = Slab(s, s, a, root=True)
        Hs.append(dense_H(slab)[2])
    keep = np.where(np.abs(Hs[2]).sum(1) > 0)[0]
    Hs = [h[np.ix_(keep, keep)] for h in Hs]
    A1 = (Hs[0] - 8*Hs[1] + 8*Hs[3] - Hs[4]) / (12*eps)
    A2 = (-Hs[0] + 16*Hs[1] - 30*Hs[2] + 16*Hs[3] - Hs[4]) / (12*eps**2)
    G = np.linalg.inv(Hs[2])
    GA1 = G @ A1
    F = 0.5*(np.trace(G @ A2) - np.einsum('ij,ji->', GA1, GA1))
    print(f"F2-realspace s={s}: F={F:.10f}  dof={len(keep)}  Tr(GA'')/2={0.5*np.trace(G@A2):.6f}")
    # F7: rooted far-wall colour-3 variance at site o+e1 (b = 1)
    slab = Slab(s, s, 0.0, root=True)
    lid = slab.nint + slab.site((1, 0, 0))
    full_index = 3*lid + 2
    pos = np.where(keep == full_index)[0][0]
    var = G[pos, pos]
    print(f"F7 s={s}: Var(phi^(3)_(o+e1))={var:.12f}  (s/3)(1-s^-3)={s/3*(1-s**-3):.12f}  "
          f"rel diff={abs(var/(s/3*(1-s**-3))-1):.2e}  [{time.time()-t0:.1f}s]")
