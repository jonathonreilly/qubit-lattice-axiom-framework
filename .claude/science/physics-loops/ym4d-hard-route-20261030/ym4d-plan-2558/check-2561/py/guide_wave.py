#!/usr/bin/env python3
"""
Guide 3 of check Ic (FINISH row 2561).  A GUIDE, never a proof step.
A control OUTSIDE the Wilson class: the free Gaussian lattice wave of section 7.1 of I.

Object: independent components with precision the positive nearest-neighbour Laplacian on Z^4
(diagonal c_D = 8), a centred spatial curl of two components at time distance l from the row.
For the spatial mode k:  2 cosh(omega) - 2 = sum_alpha 2 (1 - cos k_alpha),
  d(k) = (sin^2(m k_1) + sin^2(m k_2)) / r^2,   m = r/a.
Per row, with weight d(k) exp(-2 l omega):
  S        = int d e^{-2 l omega} / (2 sinh omega)        squared norm of the prediction
  I_row    = int d e^{-2 l omega} / c_D                    sum of the one-site linear responses
  V_row    = int d e^{-2 l omega} / (2 cosh omega)         variance given all the other rows
  Loss_row = int d e^{-2 l omega} e^{-omega}               S(l) - S(l+1)
Section 7.1 of I states: I_row/(a S) = (2/(a c_D)) * <...>, which tends to (2/c_D) * mean|p| and
then to 0 as the physical time s = l a grows.

DECLARED BEFORE THE FIRST RUN:
  (i)  lattice ratio I_row/(a S) -> continuum value (2/c_D) mean|p|; mean|p| ~ 2/s for s >> r.
  (ii) the occupation ratio V_row/(a S) -> mean|p| as well (4 times the response ratio), and
       V_row/Loss_row -> 1/2.  So in this control the occupation clause of (62) fails at late times
       exactly as (I) does, while V <= (c_D/2) I_row holds mode by mode.
  ADVERSE to section 7.1 if ratio(s=8)/ratio(s=1) > 0.5; adverse to my reading (ii) if
  V_row/(a S) at s = 8 exceeds 0.5 times its value at s = 1, or if V_row/Loss_row leaves [0.45, 1].
"""
import numpy as np

CD = 8.0


def continuum_mean_p(s, r, n=400000, pmax=None):
    """mean |p| under density ~ D(rho) exp(-2 s rho) rho d rho, D = angular average of d(p)."""
    pmax = pmax or 60.0 / s
    rho = (np.arange(n) + 0.5) * pmax / n
    x = 2 * r * rho
    D = (1.0 - np.sin(x) / x) / r ** 2          # angular average of sin^2(r p_1) + sin^2(r p_2)
    w = D * np.exp(-2 * s * rho)
    return (w * rho ** 2).sum() / (w * rho).sum()


def lattice(a, s, r, n=160):
    # infinite lattice: integral over the Brillouin cube; the integrand is even in each k_alpha, so
    # integrate over [0, pi]^3 with the map k = pi u^3 (midpoint rule in u), which puts points near k = 0
    u = (np.arange(n) + 0.5) / n
    k = np.pi * u ** 3
    jac = 3.0 * np.pi * u ** 2 / n
    k1, k2, k3 = np.meshgrid(k, k, k, indexing='ij')
    j1, j2, j3 = np.meshgrid(jac, jac, jac, indexing='ij')
    ch = 1.0 + (3.0 - np.cos(k1) - np.cos(k2) - np.cos(k3))
    om = np.arccosh(ch)
    m = int(round(r / a)); l = int(round(s / a))
    d = (np.sin(m * k1) ** 2 + np.sin(m * k2) ** 2) / r ** 2
    w = d * np.exp(-2 * l * om) * j1 * j2 * j3
    S = (w / (2 * np.sinh(om))).sum()
    I = (w / CD).sum()
    V = (w / (2 * np.cosh(om))).sum()
    Loss = (w * np.exp(-om)).sum()
    return I / (a * S), V / (a * S), V / Loss


if __name__ == "__main__":
    r = 0.5
    print("guide_wave.py: free Gaussian wave control, r = 0.5, c_D = 8")
    cont = {}
    for s in (1.0, 2.0, 4.0, 8.0, 16.0):
        mp = continuum_mean_p(s, r)
        cont[s] = mp
        print(f"continuum  s={s:5.1f}  mean|p|={mp:.5f}  s*mean|p|={s*mp:.4f}  (2/c_D)mean|p|={2*mp/CD:.5f}")
    res = {}
    for a in (0.25, 0.125):
        for s in (1.0, 2.0, 4.0, 8.0):
            ri, rv, vl = lattice(a, s, r)
            res[(a, s)] = (ri, rv, vl)
            print(f"lattice a={a:6.3f} s={s:4.1f}  I_row/(aS)={ri:.5f}  [continuum {2*cont[s]/CD:.5f}]"
                  f"  V_row/(aS)={rv:.5f}  [continuum {cont[s]:.5f}]  V_row/Loss={vl:.4f}")
    a = 0.125
    bad71 = res[(a, 8.0)][0] / res[(a, 1.0)][0] > 0.5
    badii = (res[(a, 8.0)][1] / res[(a, 1.0)][1] > 0.5) or any(not (0.45 <= v[2] <= 1.0) for v in res.values())
    print("criterion (adverse to section 7.1 if True):", bad71)
    print("criterion (adverse to my reading (ii) if True):", badii)
