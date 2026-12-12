# GUIDE only (floating point, GUESSED spectral data).  Dilute glueball + torelon gas for
# theta_j(x) = Tr' exp(-(r/2) H) on the spatial torus with j sides 2r and 3-j sides r, x = r sqrt(sigma).
# Collar response model:  int ||m_0|| ||m_1|| ds dt ~ c * theta_j,  c in [7.2, 16]  (7.2 = scalar calibration, row 2326 table
# against chi2_scalar.out; 16 = two monotone wiring changes, each of L2 size 2 sqrt(theta));  chi_j^2 ~ 4 theta_j.
import numpy as np
# SU(2) glueball masses in units of sqrt(sigma) (recalled lattice values, GUESSED here), multiplicity 2J+1
species = [("0+",3.74,1),("2+",5.62,5),("0+*",6.0,1),("0-",6.5,1),("2-",7.7,5),("1+",10.0,3)]
def boson_sum(mr, Ls, beta):          # sum over momenta of -log(1-exp(-beta*E)), lengths in units of r
    n = 40
    ks = [2*np.pi*np.fft.fftfreq(2*n+1, 1/(2*n+1))/L for L in Ls]
    E = np.sqrt(mr**2 + ks[0][:,None,None]**2 + ks[1][None,:,None]**2 + ks[2][None,None,:]**2)
    return -np.log1p(-np.exp(-beta*E)).sum()
def torelon(x, Ls, beta):             # flux in one direction; Luscher energy; transverse momenta (2 dirs)
    tot = 0.0
    for i,L in enumerate(Ls):
        E0 = x*x*L - np.pi/(3*L)
        if E0 <= 0: return np.inf
        tr = [Ls[k] for k in range(3) if k != i]; n = 30
        ks = [2*np.pi*np.fft.fftfreq(2*n+1, 1/(2*n+1))/Lk for Lk in tr]
        E = np.sqrt(E0**2 + ks[0][:,None]**2 + ks[1][None,:]**2)
        tot += np.exp(-beta*E).sum()
    return tot
print("x=r*sqrt(sigma) | j | theta_glue | theta_flux | chi_j^2~4theta | I_j~7.2theta | I_j~16theta | stress(10x multiplicity, c=16)")
for x in [3.2,4,6,8,9,10,12]:
    for j in [0,3]:
        Ls = [2.0]*j + [1.0]*(3-j)
        lg = sum(g*boson_sum(mu*x, Ls, 0.5) for _,mu,g in species)
        fl = torelon(x, Ls, 0.5)
        th = np.expm1(lg) + fl
        print(f"{x:5.1f} | {j} | {np.expm1(lg):.3e} | {fl:.3e} | {4*th:.3e} | {7.2*th:.3e} | {16*th:.3e} | {16*(np.expm1(10*lg)+10*fl):.3e}")
