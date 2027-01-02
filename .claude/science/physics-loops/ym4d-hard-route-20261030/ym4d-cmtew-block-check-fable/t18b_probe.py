import sys, numpy as np, scipy.sparse as sp
import t18_flux as fx
for b in [int(a) for a in sys.argv[1:]]:
    nc = b//6; t = 2*np.pi/b
    out = []
    for s in ('tree', 'full', 'ghost'):
        N, R, C, D, V = fx.build(s, t, nc)
        mins = []
        for k in (np.zeros(4), np.array([0.3, 1.1, -0.7, 2.0])):
            M = sp.coo_matrix((V*np.exp(1j*(D @ k)), (R, C)), shape=(N, N)).toarray()
            ev = np.linalg.eigvalsh((M + M.conj().T)/2)
            mins.append((ev[0], int((ev < 0).sum()), np.abs(M - M.conj().T).max()))
        out.append((s, N, mins))
    print('b', b, 't %.4f' % t, out, flush=True)
