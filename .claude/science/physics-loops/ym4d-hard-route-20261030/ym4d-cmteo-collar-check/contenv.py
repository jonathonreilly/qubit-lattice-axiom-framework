"""Continuum limit of the envelope sums and of Phi (guides)."""
import numpy as np
def sums(mr, j, nmax=120):
    n = np.arange(-nmax, nmax + 1)
    ell = [2.0] * j + [1.0] * (3 - j)     # in units of r
    P2 = sum((2 * np.pi * g / l) ** 2 for g, l in zip(np.meshgrid(n, n, n, indexing='ij'), ell))
    rE = np.sqrt(mr * mr + P2)
    env = np.sum(1 / np.tanh(rE / 2) / np.sinh(np.minimum(rE / 4, 700)))
    fold = np.sum(np.log(1 / np.tanh(rE / 2)))
    return env, fold
print("mr  E0(4x)  E3(4x)  Ubound(4x)  Ubound(2sqrt2)  Phi_cont")
for mr in [8, 16, 24, 32, 40, 48, 56, 64, 72, 80, 96, 110, 128, 768]:
    ub4 = 0; ubs = 0; phi = 0; E = []
    for j in range(4):
        env, fold = sums(mr, j)
        ub4 += 0.5 * 2 ** (3 - j) * (4 * env) ** 2
        ubs += 0.5 * 2 ** (3 - j) * (2 * np.sqrt(2) * env) ** 2
        phi += 2 ** (3 - j) * fold; E.append(4 * env)
    print(f"{mr:4d} {E[0]:.3e} {E[3]:.3e} {ub4:.3e} {ubs:.3e} {phi:.3e}")
