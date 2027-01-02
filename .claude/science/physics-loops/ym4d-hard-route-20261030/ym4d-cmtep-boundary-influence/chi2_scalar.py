# GUIDE only (floating point). Massive free scalar, row 2326 geometry (boundary layers at -w and w+1,
# delta = 2w+1, w = floor(D/8)).  Exact chi-square divergence chi_j^2 = chi2(nu_x || nu_=) of the law of
# the four collar-boundary slices (two sheets) under the time-doubled torus B_{j+1} (nu_x) relative to
# two independent tori B_j (nu_=).  Per transverse mode only the sheet-odd field differs:
#   periodic ring D  : c(0)+-c(delta)        (nu_=)
#   antiperiodic ring: c^-(0)-+c^-(delta)    (nu_x)
# 1+chi^2 = prod_modes prod_{+-} (1-eps_{+-}^2)^(-1/2), eps = variance ratio - 1 (closed forms below).
import numpy as np, sys, itertools
def run(mr, D, cut=42.0):
    w = D//8; delta = 2*w+1; ma = mr/D
    out = {}
    for j in range(4):
        Ls = [2*D]*j + [D]*(3-j)
        om_min = 2*np.arcsinh(ma/2)
        om_cut = om_min + cut/delta
        Mcut = (2*np.sinh(om_cut/2))**2 - ma**2
        axes = []
        for L in Ls:
            k = np.arange(L); s = 4*np.sin(np.pi*k/L)**2
            axes.append(s[s <= Mcut])
        M = ma**2 + axes[0][:,None,None] + axes[1][None,:,None] + axes[2][None,None,:]
        M = M[M <= Mcut + ma**2].ravel()
        om = 2*np.arcsinh(np.sqrt(M)/2)
        x = om*D/2; y = om*delta
        E = np.exp(-2*x); G = np.exp(-y)
        ep = -2*(2*E+G+E*E/G)/((1+E+G+E/G)*(1+E))
        em =  2*(G+E*E/G-2*E)/((1+E-G-E/G)*(1+E))
        if np.any(np.abs(em) >= 1) or np.any(np.abs(ep) >= 1):
            out[j] = (np.inf, None, None, len(om)); continue
        logchi = -0.5*(np.log1p(-ep**2).sum() + np.log1p(-em**2).sum())
        A = -np.log(np.tanh(x)).sum()              # A_j = sum log coth(D omega/2)
        theta = np.expm1(-np.log1p(-np.exp(-2*y)).sum())  # Fock trace at time 2*delta, minus 1
        out[j] = (np.expm1(logchi), A, theta, len(om))
    return out
if __name__ == "__main__":
    print("mr D | X=(1/2)sum 2^(3-j) chi_j^2 | Phi=sum 2^(3-j) A_j | chi_3^2 | 2A_3 | chi_3^2/(4 theta_3) | chi_j^2 j=0..3")
    for mr in [6,8,12,16,20,24,28,32,40,48]:
        for D in [64,128,256]:
            o = run(mr, D)
            if any(not np.isfinite(o[j][0]) for j in range(4)):
                print(mr, D, "chi^2 infinite (some mode has 3 e^{-omega delta} >= 1)"); continue
            X = 0.5*sum(2**(3-j)*o[j][0] for j in range(4))
            Phi = sum(2**(3-j)*o[j][1] for j in range(4))
            print(f"{mr} {D} | {X:.4e} | {Phi:.4e} | {o[3][0]:.4e} | {2*o[3][1]:.4e} | {o[3][0]/(4*o[3][2]):.3f} | "
                  + " ".join(f"{o[j][0]:.3e}" for j in range(4)), flush=True)
