"""Control 8: the submission's integer full-link stencils against my operators.

Their data path: archive modules words.py and feynman.py (integer word table,
cell basis) and the conversion formulas of fey_patch.geos / fey_support.matrices
(copied below so that no other archive code runs).  My data path: sys2.py
(automatic differentiation of quaternion words).  Compared as Bloch matrices
in the midpoint basis at random real k:
  K', G_1 = K'_{,1}/i, G_2, F = K'_{,11}+K'_{,22}, E = K'_{,12}, D_0,
  U_s = -U_2, L_s = 4 i d_2 V_2 + K'_{,1122}, and the affine source A.
Pass criterion (before the run): every difference below 1e-9 in max norm,
possibly after one global convention change (complex conjugation) applied to
all nine operators at once.
usage: python3 -I t08_stencils.py <lane folder> <archive folder>
"""
import sys
lane, arch = sys.argv[1], sys.argv[2]
sys.path.insert(0, lane)
sys.path.append(arch)
import numpy as np
from scipy import sparse as sp
import sys2
import feynman                       # archive: integer word table, full links
assert feynman.types == [(r, mu) for r in sys2.blk.RES for mu in range(4)]

# ---- their stencils (formulas of fey_patch.geos)
it = feynman.table()
ix = np.array([r[0] for r in it]); off = np.array([r[1] for r in it]); temp = np.array([r[2] for r in it], dtype=object)
i, j = np.divmod(ix, 324)
h = np.array([[2*x[d] + int(mu == d) for d in (0, 1)] for x, mu in feynman.types])
X, Y = (6*off[:, :2] + h[j] - h[i]).T
c = temp[:, 0]; hi = h[i, 0]; v0, v1, v2 = temp[:, 3], temp[:, 4], temp[:, 5]
gg = [c, X*c, Y*c, -(X*X + Y*Y)*c, -X*Y*c, 6*v1 - hi*v0 - 9*X*Y*c,
      -temp[:, 6], -2*Y*(72*v2 - 12*hi*v1 + hi*hi*v0) + 9*X**2*Y**2*c]
dn = [1250, 7500, 7500, 45000, 45000, 405000, 625**2*54**2, 14580000]
mid = np.array([sys2.link_pos(r, mu) for (r, mu) in feynman.types])        # [324,4]
delta = off + mid[j] - mid[i]                                               # midpoint displacement
def theirs(a, k):
    vals = np.array([float(v) for v in gg[a]]) / dn[a]
    ph = np.exp(1j*(delta @ k))
    return sp.coo_matrix((vals*ph, (i, j)), shape=(324, 324)).toarray()

# ---- mine
F = sys2.System('full', 'c')
lam = 3/128
def mine(k):
    K = F.Kmat(k); K1 = F.Kmat(k, (0,)); K2 = F.Kmat(k, (1,))
    K11 = F.Kmat(k, (0, 0)); K22 = F.Kmat(k, (1, 1)); K12 = F.Kmat(k, (0, 1)); K1122 = F.Kmat(k, (0, 0, 1, 1))
    V1 = -1j*F.Vcal(1, k); U2 = F.Ucal(2, k); dV2 = F.Vcal(2, k, (1,))
    D0 = V1 + K12
    return dict(K=K, G1=K1/1j, G2=K2/1j, F=K11 + K22, E=K12, D0=D0, Us=-U2, Ls=4*dV2 + K1122)
def A_of(d):
    A0 = d['Us'] + d['Ls']
    Ah = (A0 + A0.conj().T)/2
    return Ah - 2*lam*(d['G2'] @ d['D0'] @ d['G1'] - d['G1'] @ d['D0'] @ d['G2'])
rng = np.random.default_rng(2428)
names = ['K', 'G1', 'G2', 'F', 'E', 'D0', 'Us', 'Ls']
worst = {}
for trial in range(3):
    k = rng.uniform(-np.pi, np.pi, 4)
    m = mine(k)
    t = {n: theirs(a, k) for a, n in enumerate(names)}
    tc = {n: theirs(a, -k).conj() for a, n in enumerate(names)}      # global conjugate convention
    for n in names:
        d1 = np.abs(m[n] - t[n]).max(); d2 = np.abs(m[n] - tc[n]).max()
        worst.setdefault(n, []).append((d1, d2, np.abs(m[n]).max()))
    Am, At, Atc = A_of(m), A_of(t), A_of(tc)
    worst.setdefault('A', []).append((np.abs(Am - At).max(), np.abs(Am - Atc).max(), np.abs(Am).max()))
print('operator  max|mine-theirs|  max|mine-conj(theirs)|  max|mine|   (three random k)')
for n in names + ['A']:
    for (d1, d2, s) in worst[n]:
        print('%-4s  %.3e  %.3e  %.4f' % (n, d1, d2, s))
# Hermiticity structure of their Ls and Us (Herm is taken in A)
print('entries in their table:', len(it))
