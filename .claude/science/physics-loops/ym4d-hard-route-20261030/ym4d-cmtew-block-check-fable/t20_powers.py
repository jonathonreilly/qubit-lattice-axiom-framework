"""Control 19: the first two terms of the local-trace series of (U3)
(submission L303-L318): with t = B/9 the affine second variations
   k   = d_t^2 tr_0 K_perp   = -308 + 36 w (p1 + p2),
   k_2 = d_t^2 tr_0 K_perp^2 = -3696 + 2[(-2 + 216 w)(p1 + p2) - 864 u w^2] + 72 w (p1^2 + p2^2),
p1 = u^2 + 18 w^2, p2 = u^2 + 14 w^2, are claimed to be the p^2 coefficients of
the wave response of tr_0 K and tr_0 K^2.  My Taylor layer gives those
coefficients without any affine background:
   d_B^2 tr_0 K   = -< tr U_2 >,
   d_B^2 tr_0 K^2 = -2 < tr K U_2 > - 2 < tr (V_0^* V_2 + V_2^* V_0 - V_1^* V_1) >.
Criterion (before the run): equality with k/81 and k_2/81 to 1e-9 (finite
stencils: the grid average is exact once L exceeds the stencil range)."""
import numpy as np
import sys2, integ
S = sys2.System('tree', 'c')
u, w = 13/25, 2/25
p1, p2 = u*u + 18*w*w, u*u + 14*w*w
k1 = -308 + 36*w*(p1 + p2)
k2 = -3696 + 2*((-2 + 216*w)*(p1 + p2) - 864*u*w*w) + 72*w*(p1*p1 + p2*p2)
def obs(k):
    K = S.Kmat(k); U2 = S.Ucal(2, k)
    V0 = -1j*S.Vcal(0, k); V1 = -1j*S.Vcal(1, k); V2 = -1j*S.Vcal(2, k)
    a = -np.trace(U2).real
    b = -2*np.trace(K @ U2).real - 2*np.trace(V0.conj().T @ V2 + V2.conj().T @ V0 - V1.conj().T @ V1).real
    return np.array([a, b])
for L in (6, 8):
    a, b = integ.average(obs, L)
    print('L', L, 'd_B^2 tr_0 K = %.10f  (k/81 = %.10f)   d_B^2 tr_0 K^2 = %.10f  (k_2/81 = %.10f)' % (a, k1/81, b, k2/81))
print('first two terms of the series: -(1/19) k/81 ... J_{perp,<=2} = %.10f (submission -95544144332/285556640625 = %.10f)' % (
    2*k1/(81*19) - k2/(162*19*19), -95544144332/285556640625))
