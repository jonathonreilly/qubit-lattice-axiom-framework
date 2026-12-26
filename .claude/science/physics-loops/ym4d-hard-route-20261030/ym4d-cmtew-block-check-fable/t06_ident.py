"""Control 6 (light):
  (a) fibrewise determinant identity at zero background:
      log det K_tree(k) = log det K'(k) - 2 log det (G^*G)(k), every real k;
  (b) integrated Ward identity: zone average of tr{C U - C V^dag C V} at p = 0
      tends to zero (tree and full systems);
  (c) smallest eigenvalue of K'(k) on the 12^4 reflection half-grid and 3000
      random k: must stay above 1/14.
Criteria written before the run: (a) to 1e-9; (b) decreasing with L; (c) > 1/14.
"""
import numpy as np, time
import sys2, integ
T = sys2.System('tree', 'c'); F = sys2.System('full', 'c'); G = sys2.System('ghost', 'c')
rng = np.random.default_rng(5)
for k in [rng.uniform(-np.pi, np.pi, 4) for _ in range(4)] + [np.zeros(4)]:
    lt = np.linalg.slogdet(T.Kmat(k))[1]; lf = np.linalg.slogdet(F.Kmat(k))[1]; lg = np.linalg.slogdet(G.Kmat(k))[1]
    print('k', np.round(k,3), 'logdet tree', lt, "K'", lf, 'ghost', lg, 'tree - (full - 2 ghost) =', lt - (lf - 2*lg))
for L in (2, 4, 6, 8):
    wt = integ.average(lambda k: T.f_finite(k, 0.0), L)
    wf = integ.average(lambda k: F.f_finite(k, 0.0), L)
    wg = integ.average(lambda k: G.f_finite(k, 0.0), L)
    print('L', L, 'Ward: <f(k,0)> tree', float(wt), 'full', float(wf), 'ghost', float(wg), flush=True)
t0 = time.time(); mn = 9.0; arg = None
for k, w in integ.half_grid(12):
    e = np.linalg.eigvalsh(F.Kmat(k))[0]
    if e < mn: mn, arg = e, k
for _ in range(3000):
    k = rng.uniform(-np.pi, np.pi, 4)
    e = np.linalg.eigvalsh(F.Kmat(k))[0]
    if e < mn: mn, arg = e, k
print("min eig K' over 12^4 half-grid + 3000 random:", mn, 'at k =', arg, ' 1/14 =', 1/14, 'secs', round(time.time()-t0,1))
# near zero momentum
for eps in (0.3, 0.1, 0.03):
    vals = [np.linalg.eigvalsh(F.Kmat(eps*rng.normal(size=4)))[0] for _ in range(50)]
    print('near 0, scale', eps, 'min eig', min(vals))
