# GUIDE G4: 2D SU(2) Wilson, exact character sums. Not a proof step.
import numpy as np
from mpmath import mp, besseli, mpf
mp.dps = 50
def u(j, beta):  # normalized character coefficient u_j = I_{2j+1}/I_1
    return besseli(int(2*j+1), beta)/besseli(1, beta)
def run(beta, P, J=200):
    A = P*P
    js = [k/2 for k in range(J)]
    w = [u(j, beta)**A for j in js]
    num_t = sum(w[k] for k in range(J) if k % 2 == 1); den_t = sum(w)
    num_s = sum((k+1)**2*w[k] for k in range(J) if k % 2 == 1); den_s = sum((k+1)**2*w[k] for k in range(J))
    return 2*num_t/den_t, 2*num_s/den_s, w
fails = 0
for beta in [0.1, 0.5, 1, 2, 4, 8, 16, 32]:
    for P in [2, 4, 8, 16, 32]:
        Dt, Ds, w = run(mpf(beta), P)
        ok = Dt <= Ds
        fails += (not ok)
        print(f"beta={beta:5} P={P:3} D_tor={mp.nstr(Dt,6):>14} D_half={mp.nstr(Ds,6):>14} ratio={mp.nstr(Dt/Ds,6):>10} {'OK' if ok else 'FAIL'}")
print("fails", fails)
# pointwise pinned ratio rho(phi), and K-path monotonicity, at a few points
import math
def chi(k, phi):  # k = 2j
    s = math.sin(phi)
    return (k+1) if abs(s) < 1e-14 else math.sin((k+1)*phi)/s
for beta, P in [(2,4),(8,4),(8,8),(32,8)]:
    Dt, Ds, w = run(mpf(beta), P)
    w = [float(x/w[0]) for x in w]
    phis = np.linspace(0, math.pi/2, 301)
    def rho(phi):
        a = [w[k]*chi(k,phi)**2 for k in range(len(w))]
        return sum(((-1)**k)*a[k] for k in range(len(a)))/sum(a)
    r = [rho(p) for p in phis]
    print(f"beta={beta} P={P}: rho(0)={r[0]:.6g} min rho over [0,pi/2]={min(r):.6g} at phi={phis[int(np.argmin(r))]:.4f}")
    # K path: weight exp(K chi_1(h)) * Haar(sin^2 phi)
    phisF = np.linspace(1e-6, math.pi-1e-6, 4001)
    vals = []
    for K in [0, 0.5, 1, 2, 4, 8, 16, 32, 64]:
        num = den = 0.0
        for p in phisF:
            a = [w[k]*chi(k,p)**2 for k in range(len(w))]
            m = math.exp(K*(chi(2,p)-3))*math.sin(p)**2
            num += m*sum(((-1)**k)*a[k] for k in range(len(a))); den += m*sum(a)
        vals.append(num/den)
    print("   rho_K:", " ".join(f"{v:.6g}" for v in vals), " monotone non-increasing:", all(vals[i+1] <= vals[i]+1e-12 for i in range(len(vals)-1)))
