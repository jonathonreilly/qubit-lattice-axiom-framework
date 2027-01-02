"""Control 13: the two Schur row-sum bounds of the lower endpoint
(submission L903): absolute Laurent row sums of 405000 D_0 and 45000 K'_{,12}
are at most 204336 and 7004 on all 324 link types.  From my own stencils."""
import numpy as np
import sys2
S = sys2.System('full', 'c')
def rowsums(pairs):
    acc = {}
    for (E, vals) in pairs:
        for i, j, d, v in zip(E.uI, E.uJ, np.rint(6*E.ud).astype(int), vals):
            key = (int(i), int(j), tuple(d))
            acc[key] = acc.get(key, 0.0) + v
    out = np.zeros(S.n)
    for (i, j, d), v in acc.items():
        out[i] += abs(v)
    return out
K = S.K; V = S.V
k12 = -S.Kv*K.ud[:, 0]*K.ud[:, 1]
rD = rowsums([(V, -1j*S.Vt(1)), (K, k12)])
rE = rowsums([(K, k12)])
print('max row sum of |405000 D_0| =', 405000*rD.max(), ' (certified bound 204336)')
print('max row sum of |45000 K_{,12}| =', 45000*rE.max(), ' (certified bound 7004)')
