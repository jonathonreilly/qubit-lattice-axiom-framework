#!/usr/bin/env python3
"""GUIDE (floating point, not a proof step): spectral gap of the Dirichlet form of the one-link law
exp(c x_1) on S^3 (von Mises-Fisher), by a Galerkin method in the polar angle.
Weight on [0, pi]: rho(t) = sin(t)^2 exp(c cos t). Sector l (angular momentum on the S^2 cross-section):
  Rayleigh quotient  int (g'^2 + l(l+1) g^2 / sin^2 t) rho dt / int g^2 rho dt   (l = 0: g orthogonal to 1).
Basis: g = sin(t)^l * (polynomial in cos t of degree < n). Gauss-Legendre quadrature in x = cos t.
At c = 0 the eigenvalues are k(k+2): 3 (l = 0 and l = 1), 8, ...
"""
import numpy as np
from numpy.polynomial import legendre

def gap(c, l, n=40, nq=400):
    x, wq = legendre.leggauss(nq)
    s = np.sqrt(1 - x * x)
    rho = s * np.exp(c * (x - 1.0))          # dt = dx / s, so rho dt = s^2 e^{cx} dx / s
    B = np.array([legendre.legval(x, np.eye(n)[k]) for k in range(n)])          # P_k(x)
    dB = np.array([legendre.legval(x, legendre.legder(np.eye(n)[k])) for k in range(n)])
    g = (s ** l) * B
    # dg/dt = d/dt [ s^l P(x) ] = l s^(l-1) x P - s^(l+1) P'
    dg = (l * s ** (l - 1) * x if l > 0 else 0.0) * B - (s ** (l + 1)) * dB
    Mm = (g * rho * wq) @ g.T
    A = (dg * rho * wq) @ dg.T + l * (l + 1) * ((g / s) * rho * wq) @ (g / s).T
    ev = np.linalg.eigvals(np.linalg.solve(Mm + 1e-14 * np.eye(n), A)).real
    ev.sort()
    return ev[1] if l == 0 else ev[0]

if __name__ == "__main__":
    print("c   gap(l=0)  gap(l=1)  gap(l=2)   min")
    for c in [0, 0.25, 0.5, 1.0, 1.5, 2.0, 2.04, 3.0, 4.0, 6.0, 8.0]:
        gs = [gap(c, l) for l in (0, 1, 2)]
        print(f"{c:5.2f} {gs[0]:8.4f} {gs[1]:8.4f} {gs[2]:8.4f} {min(gs):8.4f}")
