"""Control 17b: lowest eigenvalue of the charged Hessians in uniform flux
t = 2 pi / b (tree and elliptic systems), on the magnetic supercell, at a few
Bloch momenta with k_2 = k_3 = 0, and the determinant identity at nonzero flux.
Questions (written before the run):
  - is the operator positive for small flux (the submission's bulk passage of
    (U4) needs positivity 'for all sufficiently small fluxes')?
  - at which flux does the first negative mode appear (unstable charged mode
    of a uniform non-abelian field)?
  - does  log|det K_tree| = log|det K_full| - 2 log det K_ghost  hold fibre by
    fibre at nonzero flux, with equal signs of the two determinants?
"""
import sys, time, numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import eigsh, splu
import t18_flux as fx
def mat(ent, k):
    N, R, C, D, V = ent
    M = sp.coo_matrix((V*np.exp(1j*(D @ k)), (R, C)), shape=(N, N)).tocsc()
    return (M + M.conj().T)/2
def logabsdet(M):
    lu = splu(M)
    d = lu.U.diagonal()
    return np.log(np.abs(d)).sum()
for b in [int(a) for a in sys.argv[1:]]:
    nc = b//6; t = 2*np.pi/b; t0 = time.time()
    ents = {s: fx.build(s, t, nc) for s in ('tree', 'full', 'ghost')}
    for k in (np.zeros(4), np.array([0.0, 1.0, 0.0, 0.0]), np.array([0.0, 2.5, 0.0, 0.0]), np.array([0.01, 0.7, 0.9, -1.3])):
        res = {}
        for s in ('tree', 'full'):
            M = mat(ents[s], k)
            ev = eigsh(M, k=6, sigma=-0.3, which='LM', return_eigenvectors=False)
            res[s] = np.sort(ev)[:4]
        ld = {s: logabsdet(mat(ents[s], k)) for s in ents}
        nneg = {s: int((res[s] < 0).sum()) for s in res}
        print('b %d t %.5f k %s  lowest tree %s  lowest full %s  negative count %s  identity defect %.2e' % (
            b, t, np.round(k, 2), np.round(res['tree'], 5), np.round(res['full'], 5), nneg, ld['tree'] - (ld['full'] - 2*ld['ghost'])), flush=True)
    print('   secs', round(time.time()-t0, 1), flush=True)
