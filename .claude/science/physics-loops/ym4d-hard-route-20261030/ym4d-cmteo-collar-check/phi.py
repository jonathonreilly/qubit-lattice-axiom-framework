import numpy as np
from budget import mode_list
def lcoth(x):   # log coth(x/2) stably
    e = np.exp(-x); return np.log1p(e) - np.log1p(-e)
def phi_lat(D, mr):
    tot = 0
    for j in range(4):
        om, mu = mode_list(D, j, mr / D, 60.0 / D)
        tot += 2 ** (3 - j) * np.sum(mu * lcoth(D * om))
    return tot
def phi_cont(mr, nmax=60):
    n = np.arange(-nmax, nmax + 1); tot = 0
    for j in range(4):
        ell = [2.0] * j + [1.0] * (3 - j)
        P2 = sum((2 * np.pi * g / l) ** 2 for g, l in zip(np.meshgrid(n, n, n, indexing='ij'), ell))
        tot += 2 ** (3 - j) * np.sum(lcoth(np.sqrt(mr * mr + P2)))
    return tot
for mr in [4, 8, 16, 20, 24, 28, 32, 40, 48, 768]:
    print(mr, "Phi(D=512)=%.6e" % phi_lat(512, mr) if mr < 768 else "", "Phi(D=2048)=%.6e" % phi_lat(2048, mr), "Phi_cont=%.6e" % phi_cont(mr), "15*2*exp(-mr)=%.3e" % (30 * np.exp(-mr)))
