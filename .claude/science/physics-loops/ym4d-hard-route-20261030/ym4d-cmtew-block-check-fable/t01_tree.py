"""Control 1: geometry, pin linearization, tree-slice K and C.
Pass criteria (written before the run):
  (a) 244 free types, K(k) Hermitian positive definite at sampled real k;
  (b) H_tree(pi) = 1 - (Q^*b)^dag C Q^*b equals 17500/23491 to 1e-10
      (submission L62, an exact value with two derivations);
  (c) H_tree(p)/w(p) -> 1 as p -> 0, and H_tree(0) = 0;
  (d) neutral local Hessian equals the parameter Hessian P2 (abelian check).
"""
import numpy as np, time
import bloch, blk
t0 = time.time()
Kst = bloch.build_K()
print('K stencil entries', len(Kst.vals), 'max |d|', np.abs(Kst.d).max(), 'build s', round(time.time()-t0,1))
# (d)
print('plaq H2 neutral vs P2', np.abs(bloch.PL_H2[:,0,:,0]-bloch.PL_P2).max())
print('pin  H2 neutral vs P2', np.abs(bloch.PIN_H2[:,0,:,0]-bloch.PIN_P2[:33,:33]).max())
rng = np.random.default_rng(1)
for k in [np.zeros(4), np.array([np.pi,0,0,0]), rng.uniform(-np.pi,np.pi,4), rng.uniform(-np.pi,np.pi,4)]:
    K = Kst.at(k)
    ev = np.linalg.eigvalsh((K+K.conj().T)/2)
    print('k', np.round(k,3), 'herm err', np.abs(K-K.conj().T).max(), 'eig min/max', ev[0], ev[-1])
def Htree(p):
    K = Kst.at(np.array([p,0,0,0.0]))
    q = bloch.Qstar(p)
    a = np.linalg.solve(K, q)
    return 1 - np.vdot(q, a).real, a, q
H, a, q = Htree(np.pi)
print('H_tree(pi) =', H, ' target 17500/23491 =', 17500/23491, ' diff', H-17500/23491)
for p in [0.0, 0.4, 0.2, 0.1, 0.05]:
    H, a, q = Htree(p)
    w = 4*np.sin(p/2)**2
    print('p', p, 'H_tree', H, 'H/w', H/w if w>0 else None)
H0, a0, q0 = Htree(0.0)
# flat lift at p=0: crossing links of axis 1 should carry 1, internal 0 in tree gauge?  print summary
vals = {}
for i,(r,mu) in enumerate(blk.FREE_TYPES):
    key = (mu, r[mu]==1)
    vals.setdefault(key, set()).add(round(a0[i].real,6))
print('p=0 lift values by (axis, crossing):', vals)
print('||a(0)||^2 =', np.vdot(a0,a0).real, '(submission L75: 27)')
