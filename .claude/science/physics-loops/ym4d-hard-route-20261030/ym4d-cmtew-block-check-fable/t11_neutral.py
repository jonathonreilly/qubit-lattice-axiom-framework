"""Control 10: the submission's closed formula for the neutral colour,
  J_par = -20/81 + < sum_mu [ u w (3u - w v_mu^2)/54 - 1/972 ] H_mumu >,
with H = I - Q C Q^* on coarse links (submission L110-L116), evaluated with my
own tree-slice C and pin linearization, against (i) the Lean box intervals
for T0' = <tr H>, T1' = <sum d_mu H_mumu> (L249) and (ii) my direct finite-p
value of J_par (-0.246744, section 4.6).
Criteria (before the run): T0', T1' inside the certified boxes; formula value
equal to the direct value to 1e-5."""
import numpy as np
import bloch, integ
from blk import NF
Kst = bloch.build_K()
u, w = 13/25, 2/25
def qvec(k, axis):
    t = bloch.TERMS[486 + axis]
    out = np.zeros(NF, dtype=complex)
    for s in bloch.free_pairs(t):
        out[t.free[s]] += -bloch.PIN_P2[s, 33]*np.exp(-1j*(t.cell[s] @ k))
    return out
def Hmat(k):
    C = np.linalg.inv(Kst.at(k))
    Qm = np.stack([qvec(k, a) for a in range(4)], axis=1)     # [NF,4]
    return np.eye(4) - Qm.conj().T @ C @ Qm
def obs(k):
    H = Hmat(k)
    d = 2 - 2*np.cos(k)
    hd = np.real(np.diag(H))
    return np.array([hd.sum(), (d*hd).sum(), np.abs(H - H.conj().T).max()])
for L in (4, 8, 12, 16):
    T0, T1, herr = integ.average(obs, L)
    J = -20/81 + (3*u*u*w/54 - 1/972)*T0 - (u*w*w/54)*T1
    vQ = 1 - T0/4
    print('L', L, "T0' = %.8f  T1' = %.8f  J_par(formula) = %.8f   J_perp,length = 4w/9 v_Q = %.8f" % (T0, T1, J, 4*w/9*vQ), flush=True)
print("certified boxes: T0' in [%.6f, %.6f], T1' in [%.6f, %.6f]" % (608659813/268435456, 687526468/268435456, 874271840/268435456, 1490703480/268435456))
print('certified J_par in [-0.246864, -0.246671]; direct finite-p value -0.246744')
