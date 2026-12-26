"""Control 11: the alias-basis formula behind the uniform bound K' > 1/14
(submission L736-L756):  K' ~ diag_m(D_m I_4) + Q^* Q - r r^*,  r_m = i v_m/9,
Q_m = L_m [(1 - w D_m) I + w v_m v_m^T],  (L_m)_ii = (-1)^{m_i}(1 + 2 cos theta_mi)/9.
Criterion (before the run): sorted eigenvalues equal those of my K'(k) (sys2,
full system) to 1e-10 at random real k."""
import itertools, numpy as np
import sys2
F = sys2.System('full', 'c')
w = 2/25
def alias(k):
    ms = list(itertools.product((-1, 0, 1), repeat=4))
    K = np.zeros((324, 324), dtype=complex); Q = np.zeros((4, 324), dtype=complex); r = np.zeros(324, dtype=complex)
    for a, m in enumerate(ms):
        th = (k + 2*np.pi*np.array(m))/3
        v = 2*np.sin(th/2); D = v @ v
        L = np.diag([(-1)**abs(mi)*(1 + 2*np.cos(t))/9 for mi, t in zip(m, th)])
        K[4*a:4*a+4, 4*a:4*a+4] = D*np.eye(4)
        Q[:, 4*a:4*a+4] = L @ ((1 - w*D)*np.eye(4) + w*np.outer(v, v))
        r[4*a:4*a+4] = 1j*v/9
    return K + Q.conj().T @ Q - np.outer(r, r.conj())
rng = np.random.default_rng(14)
for k in [rng.uniform(-np.pi, np.pi, 4) for _ in range(3)] + [np.zeros(4)]:
    e1 = np.linalg.eigvalsh(alias(k)); e2 = np.linalg.eigvalsh(F.Kmat(k))
    print('k', np.round(k, 3), 'max eigenvalue difference', np.abs(e1 - e2).max(), ' min eig', e2[0])
