"""Control 2: my AD-built matched charged integrand against the submission's
Lean-checked exact node values.
Pass criteria (written before the run):
  (a) closed-square sum g_parts(k).sum() equals the numerical second p-derivative
      of f_finite(k,p)/2 at random k to 1e-5 relative;
  (b) g(0) = -331132668517/46132031250 (submission L355) to 1e-8;
  (c) g(0,0,0,pi) = 1685788215200511388769/419839355306791875000 (L439) to 1e-8.
"""
import numpy as np, time
import sys2
t0 = time.time()
S = sys2.System('tree', 'c')
print('built tree/c: n', S.n, 'K entries', S.K.nu, 'V entries', S.V.nu, 'U entries', S.U.nu, 'secs', round(time.time()-t0,1), flush=True)
K0 = S.Kmat(np.zeros(4))
print('K(0) herm err', np.abs(K0-K0.conj().T).max(), 'eig min/max', np.linalg.eigvalsh(K0)[[0,-1]])
rng = np.random.default_rng(7)
for k in [rng.uniform(-np.pi, np.pi, 4), rng.uniform(-np.pi, np.pi, 4)]:
    g = S.g_parts(k)
    h = 1e-3
    fd = (S.f_finite(k, h) + S.f_finite(k, -h) - 2*S.f_finite(k, 0.0))/(2*h*h)
    print('k', np.round(k,3), 'g parts', g, 'sum', g.sum(), 'finite-diff', fd, 'f(k,0)', S.f_finite(k,0.0))
g0 = S.g_parts(np.zeros(4))
print('g(0) parts', g0, 'sum', g0.sum(), 'target', -331132668517/46132031250)
gc = S.g_parts(np.array([0,0,0,np.pi]))
print('g(0,0,0,pi) parts', gc, 'sum', gc.sum(), 'target', 1685788215200511388769/419839355306791875000)
