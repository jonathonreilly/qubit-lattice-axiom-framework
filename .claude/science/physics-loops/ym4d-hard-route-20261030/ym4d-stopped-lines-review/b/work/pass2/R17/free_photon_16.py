"""Free photon slab: response of the mean curvature of the middle slice to one pinned link (the channel (16) of row 2055).
Row sum (one link, all middle plaquettes), column sum (one plaquette, all pin links), largest entry times 4 b^3.
Middle response factor 1/(2 cosh(b w)), cosh w = 1 + sum_i (1 - cos k_i)."""
import numpy as np
N = 48
k = 2 * np.pi * np.fft.fftfreq(N)
k1, k2, k3 = np.meshgrid(k, k, k, indexing="ij")
ks = [k1, k2, k3]
w = np.arccosh(1 + sum(1 - np.cos(q) for q in ks))
d = [np.exp(1j * q) - 1 for q in ks]
planes = [(0, 1), (0, 2), (1, 2)]
for b in (1, 2, 3, 4, 5, 6, 8, 12):
    r = 1 / (2 * np.cosh(b * w))
    row = col = ent = 0.0
    # kernel[plane][link direction]
    ker = {}
    for m, n in planes:
        for l in range(3):
            F = np.zeros((N, N, N), complex)
            if l == n:
                F = F + d[m] * r
            if l == m:
                F = F - d[n] * r
            ker[(m, n, l)] = np.fft.ifftn(F).real
    row = max(sum(np.abs(ker[(m, n, l)]).sum() for m, n in planes) for l in range(3))
    col = max(sum(np.abs(ker[(m, n, l)]).sum() for l in range(3)) for m, n in planes)
    ent = max(np.abs(v).max() for v in ker.values())
    print(f"b={b:2d}  row={row:.3f}  col={col:.3f}  entry*4b^3={ent*4*b**3:.3f}  zero-mode response={r.max():.3f}")
