"""Control 4: the elliptic Hessian K' = H + G G^* (324 links per cell) and the
ghost G^* G (80 nonroot sites), matched smooth family, charged colours.
Criteria (before the run):
  (a) K'(k) Hermitian; smallest eigenvalue on a scan >= 1/14 (submission L751);
  (b) closed-square g' equals numerical second p-derivative at a random k;
  (c) zone averages: <g_tree> = <g_full> - 2 <g_ghost> in the limit of fine grids
      (determinant identity, submission L718-L725);
  (d) <g_ghost> >= 77/41472 (so J_ghost <= -77/20736) and J_ghost >= -gamma > -7.
"""
import sys, time, numpy as np
import sys2, integ
t0 = time.time()
F = sys2.System('full', 'c')
G = sys2.System('ghost', 'c')
print('built full n', F.n, 'ghost n', G.n, 'secs', round(time.time()-t0,1), flush=True)
rng = np.random.default_rng(11)
mins = []
for k in [np.zeros(4), np.array([np.pi,0,0,0]), np.array([0,0,0,np.pi]), np.full(4,np.pi)] + [rng.uniform(-np.pi,np.pi,4) for _ in range(40)]:
    K = F.Kmat(k)
    ev = np.linalg.eigvalsh((K+K.conj().T)/2)
    mins.append(ev[0])
    if len(mins) <= 4:
        print('k', np.round(k,3), "K' herm err", np.abs(K-K.conj().T).max(), 'eig min/max', ev[0], ev[-1])
print("min eig of K' over 44 sampled k:", min(mins), ' 1/14 =', 1/14)
gm = []
for k in [np.zeros(4)] + [rng.uniform(-np.pi,np.pi,4) for _ in range(20)]:
    gm.append(np.linalg.eigvalsh(G.Kmat(k))[0])
print('min eig of G^*G over samples:', min(gm), ' 1/320 =', 1/320)
k = rng.uniform(-np.pi, np.pi, 4)
for S, nm in ((F,'full'), (G,'ghost')):
    g = S.g_parts(k); h = 1e-3
    fd = (S.f_finite(k, h) + S.f_finite(k, -h) - 2*S.f_finite(k, 0.0))/(2*h*h)
    print(nm, 'g parts', g, 'sum', g.sum(), 'finite-diff', fd)
for L in [int(a) for a in sys.argv[1:]]:
    t0 = time.time()
    pf = integ.average(F.g_parts, L)
    pg = integ.average(G.g_parts, L)
    print('L', L, 'J_ell =', pf.sum(), 'parts', pf, '| <g_ghost> =', pg.sum(), 'J_ghost =', -2*pg.sum(),
          '| J_ell + J_ghost =', pf.sum() - 2*pg.sum(), 'secs', round(time.time()-t0,1), flush=True)
