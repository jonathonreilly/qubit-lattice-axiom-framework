# Guide only (floating point; not a proof step). Exact 2D SU(2) Wilson twin:
# weight exp[-beta(1 - Re tr U/2)] per plaquette, Haar probability, torus with P plaquettes:
#   Z(P; beta) = sum_{d>=1} c_d(beta)^P,  c_d = e^{-beta} (2/beta) I_d(beta)   (c_1 -> 1, c_{d>1} -> 0 as beta -> 0)
# 2D analog of the defect: Phi(n) = 4 log Z(n^2) - log Z((2n)^2).
# Checks: (F1) Phi = 0 at beta = 0; (F2) Z -> c Z on both tori changes normalized plaquette
# expectation not at all and Phi by 3 log c (2D weight 4-1); per-site factor cancels;
# (I) interpolation with volume factors: Phi(n) = 4 n^2 * int_0^beta (e_{2n} - e_n) dt.
import mpmath as mp
mp.mp.dps = 40
def c(d, b):
    if b == 0: return mp.mpf(1) if d == 1 else mp.mpf(0)
    return mp.e**(-b) * 2 / b * mp.besseli(d, b)
def Z(P, b, dmax=200):
    return mp.fsum(c(d, b)**P for d in range(1, dmax))
def e(P, b):  # mean plaquette energy <1 - Re tr/2> on a torus with P plaquettes
    return -mp.diff(lambda t: mp.log(Z(P, t)), b) / P
def Phi(n, b): return 4*mp.log(Z(n*n, b)) - mp.log(Z(4*n*n, b))
print("F1: Phi(n=3, beta=0) =", mp.nstr(Phi(3, 0), 5))
for n, b in [(3, 1.0), (4, 3.0), (6, 8.0)]:
    cst = mp.mpf(7.5)
    phi = Phi(n, b)
    phi_c = 4*mp.log(cst*Z(n*n, b)) - mp.log(cst*Z(4*n*n, b))
    s = mp.mpf(1.3)  # per-site factor s^{#sites}
    phi_s = 4*mp.log(s**(n*n)*Z(n*n, b)) - mp.log(s**(4*n*n)*Z(4*n*n, b))
    integ = 4*n*n*mp.quad(lambda t: e(4*n*n, t) - e(n*n, t), [0, b])
    print(f"n={n} beta={b}: Phi={mp.nstr(phi,12)}  F2 shift={mp.nstr(phi_c-phi,12)} (3 log c={mp.nstr(3*mp.log(cst),12)})"
          f"  per-site shift={mp.nstr(phi_s-phi,5)}  interpolation={mp.nstr(integ,12)}")
