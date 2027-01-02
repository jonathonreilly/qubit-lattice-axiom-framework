# GUIDE-1 (not a proof step). Free 4D (and 5D) lattice gauge field, Feynman gauge, infinite volume.
# G(x) = int_0^inf prod_mu ive(|x_mu|, 2t) dt  (diagonal 2d of -Delta). Only differences enter closed loops.
import numpy as np
from functools import lru_cache
from scipy.special import ive
from scipy.integrate import quad

def make_G(d):
    @lru_cache(maxsize=None)
    def Gdiff(x):  # G(x) - G(0), convergent
        x = tuple(sorted(abs(v) for v in x))
        f = lambda t: np.prod([ive(v, 2*t) for v in x]) - ive(0, 2*t)**d
        s = 0.0
        edges = [0, 1, 4, 16, 64, 256, 1024, 4096, 16384, 65536]
        for a, b in zip(edges[:-1], edges[1:]):
            s += quad(f, a, b, limit=400, epsabs=1e-14, epsrel=1e-12)[0]
        return s
    return Gdiff

def square_edges(corner, l, d, mu=0, nu=1):
    # oriented boundary of the l x l square in the (mu,nu) plane: list of (base point, direction, sign)
    c = np.array(corner); E = []
    e_mu = np.eye(d, dtype=int)[mu]; e_nu = np.eye(d, dtype=int)[nu]
    for k in range(l):
        E.append((tuple(c + k*e_mu), mu, +1))             # bottom, +mu
        E.append((tuple(c + l*e_mu + k*e_nu), nu, +1))    # right, +nu
        E.append((tuple(c + k*e_mu + l*e_nu), mu, -1))    # top, -mu
        E.append((tuple(c + k*e_nu), nu, -1))             # left, -nu
    return E

def cov(E1, E2, Gdiff):
    s = 0.0
    for (x, m, a) in E1:
        for (y, n, b) in E2:
            if m == n:
                s += a*b*Gdiff(tuple(np.subtract(x, y)))
    return s

for d in (4, 5):
    Gd = make_G(d)
    z = (0,)*d
    print(f"d={d}: G(0)-G(e1) = {-Gd(tuple([1]+[0]*(d-1))):.12f}  (exact 1/(2d) = {1/(2*d):.12f})")
    V = {}
    for l in (1, 2, 4, 8):
        E = square_edges(z, l, d); V[l] = cov(E, E, Gd)
    print(f"  V(l) = " + ", ".join(f"V({l})={V[l]:.6f}" for l in V))
    for l in (1, 2, 4):
        small = square_edges(z, l, d); big = square_edges(z, 2*l, d)
        c = cov(small, big, Gd)
        kap = c/np.sqrt(V[l]*V[2*l])
        print(f"  l={l}: Cov(small,big)={c:.6f}  V(2l)/4={V[2*l]/4:.6f}  kappa_l={kap:.6f}"
              f"  (1/4)sqrt(V(2l)/V(l))={0.25*np.sqrt(V[2*l]/V[l]):.6f}")
    print(f"  proof lower bound kappa >= sqrt(d/(64(d-1))) = {np.sqrt(d/(64*(d-1))):.6f}")
