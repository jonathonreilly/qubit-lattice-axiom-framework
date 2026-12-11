"""Brillouin-zone averages on uniform L^4 grids using the four axis
reflections k_j -> -k_j (checked numerically before use)."""
import itertools, numpy as np

def half_grid(L):
    """points n=0..L/2 per axis with multiplicity 1 (n=0, L/2) or 2."""
    assert L % 2 == 0
    pts = [(2*np.pi*n/L, 1 if n in (0, L//2) else 2) for n in range(L//2+1)]
    for combo in itertools.product(pts, repeat=4):
        k = np.array([c[0] for c in combo])
        w = np.prod([c[1] for c in combo])
        yield k, w

def average(fn, L):
    tot = None; wsum = 0
    for k, w in half_grid(L):
        v = np.asarray(fn(k), dtype=float)
        tot = v*w if tot is None else tot + v*w
        wsum += w
    assert wsum == L**4
    return tot / wsum
