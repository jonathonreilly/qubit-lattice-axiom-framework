"""Deterministic quadrature of the isotropic one-site wall. Outputs are guides."""

import os

for name in ("OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "OMP_NUM_THREADS",
             "MKL_NUM_THREADS", "BLIS_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[name] = "1"

import numpy as np
from scipy.special import eval_legendre, roots_legendre


def one_site(beta, order):
    # S^3 scalar component, with its normalized semicircle law.
    angles = np.arange(1, order + 1) * np.pi / (order + 1)
    scalar = np.cos(angles)
    radius2 = np.sin(angles) ** 2
    weight = 2 * radius2 * np.exp(2 * beta * (scalar - 1)) / (order + 1)

    # Each pair has kernel exp(-2 beta r_i^2 r_j^2 (1 - z^2)) on S^2.
    # Its eigenvalue for spherical harmonics of degree l is int K P_l dz/2.
    z, wz = roots_legendre(2 * order)
    scale = 2 * beta * np.outer(radius2, radius2)
    kernel = np.exp(-scale[:, :, None] * (1 - z * z))
    marginal = np.zeros(order)
    root = np.sqrt(weight)
    for degree in range(0, order, 2):
        eig = kernel @ (0.5 * wz * eval_legendre(degree, z))
        matrix = root[:, None] * eig * root[None, :]
        marginal += (2 * degree + 1) * np.diag(matrix @ matrix @ matrix)
    marginal /= marginal.sum()
    direct = 2 * beta * (marginal @ scalar)
    variance = 2 * beta ** 2 * (marginal @ radius2) / 3
    return beta - direct + variance


if __name__ == "__main__":
    print("GUIDE only. No intervals. n=1, D = H(a) - H(2a).")
    for coupling in (1, 2, 4, 8):
        print(coupling, *(f"{one_site(coupling, m):.9f}" for m in (20, 32)))
