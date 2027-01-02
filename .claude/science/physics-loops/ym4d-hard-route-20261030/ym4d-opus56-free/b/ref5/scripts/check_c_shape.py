#!/usr/bin/env python3
"""Referee 5, check C.  Scalar shape functions.

1. (2369): Phi_D = (1/2) log v - log det' Delta_0 + v I_Delta tends to P(t,y) of (2368).
2. Phi^mag of section 655 stays bounded at fixed multipliers (no zero mode), and the exact finite
   combination 2 Phi(R)-Phi(2R) agrees with (2396).
3. (2351)/(2338): sums of a function with h - h(0) = O(|q|) on shifted grids against v * integral.
4. (2348): log divergence of the su(2) four-matrix integral with cutoff R, in singular values.
"""
import itertools
import numpy as np
from scipy import integrate, special

def spec1(l, th=0.0):
    return 2 - 2 * np.cos((2 * np.pi * np.arange(l) + th) / l)

def I_Delta():
    f = lambda t: (np.exp(-t) - special.ive(0, 2 * t) ** 4) / t
    a = integrate.quad(f, 0, 1, epsabs=1e-13)[0] + integrate.quad(f, 1, 50, epsabs=1e-13, limit=400)[0]
    b = integrate.quad(f, 50, np.inf, epsabs=1e-14, limit=400)[0]
    return a + b

def logdet(T, sides, th=(0, 0, 0), zero=False):
    e = (spec1(sides[0], th[0])[:, None, None] + spec1(sides[1], th[1])[None, :, None] + spec1(sides[2], th[2])[None, None, :]).ravel()
    if zero:
        e = np.sort(e)[1:]
    E = 2 * np.arcsinh(np.sqrt(e) / 2)
    s = (T * E + 2 * np.log1p(-np.exp(-T * E))).sum()
    return s + (2 * np.log(T) if zero else 0.0)

def epstein4(y):
    """sum over n != 0 of |y n|^-4 by theta splitting"""
    y = np.asarray(y, float); V = y.prod(); a = V ** (2 / 3)
    r = range(-8, 9); tot = 0.0
    # Gamma(2) sum |x|^-4 = int_0^inf t (sum e^{-t x^2}) dt ; split at t = pi/a
    t0 = np.pi / a
    for n in itertools.product(r, r, r):
        if n == (0, 0, 0): continue
        x2 = float(((y * np.array(n)) ** 2).sum()); k2 = float(((np.pi * np.array(n) / y) ** 2).sum())
        tot += np.exp(-t0 * x2) * (t0 / x2 + 1 / x2 ** 2)
        # dual: pi^{3/2}/V int_0^{t0} t^{-1/2} e^{-k2/t} dt
        if k2 / t0 < 60:
            tot += np.pi ** 1.5 / V * integrate.quad(lambda t: t ** -0.5 * np.exp(-k2 / t), 0, t0, epsabs=1e-14)[0]
    tot += np.pi ** 1.5 / V * 2 * np.sqrt(t0) - t0 ** 2 / 2
    return tot

def P(t, y):
    y = np.asarray(y, float); V = y.prod(); s = 0.0
    r = range(-8, 9)
    for n in itertools.product(r, r, r):
        if n == (0, 0, 0): continue
        s -= np.log1p(-np.exp(-2 * np.pi * t * np.sqrt(((np.array(n) / y) ** 2).sum())))
    return 0.5 * np.log(V / t ** 3) + 2 * s + t * V / np.pi ** 2 * epstein4(y)

if __name__ == "__main__":
    I = I_Delta(); print(f"I_Delta = {I:.10f};  sum' |n|^-4 on Z^3 = {epstein4([1,1,1]):.6f}")
    for shape in [(1, 1, 1, 1), (2, 1, 1, 1), (1, 2, 2, 1), (1, 1, 2, 3)]:
        row = []
        for s in (4, 8, 16, 32):
            t, y = shape[0] * s, tuple(a * s for a in shape[1:])
            v = t * np.prod([float(a) for a in y])
            row.append(0.5 * np.log(v) - logdet(t, y, zero=True) + v * I)
        print(f"(2369) shape {shape}: Phi_D at s=4..32: " + " ".join(f"{x:.5f}" for x in row) + f"   P = {P(shape[0], shape[1:]):.5f}")
    for perm in [(2, 1, 1, 3), (3, 1, 1, 2), (1, 3, 2, 1)]:
        print(f"   symmetry of P: P{perm} = {P(perm[0], perm[1:]):.8f}")
    for n in (2, 3):
        row = []
        for s in (4, 8, 16, 32):
            sides = (2 * s, 2 * s, 2 * s); T = 2 * s; v = float(T * np.prod([float(a) for a in sides])); tot = 0
            for a in range(n):
                for b in range(n):
                    if (a, b) != (0, 0):
                        tot += v * I - logdet(T, sides, (2 * np.pi * a / n, 2 * np.pi * b / n, 0))
            row.append(tot)
        print(f"Phi^mag, n={n}, box (2s)^4, s=4..32: " + " ".join(f"{x:.5f}" for x in row))
    # 3. a symbol with h - h(0) = O(|q|): h = sqrt(Delta/(1+Delta))
    g = np.linspace(-np.pi, np.pi, 97)[:-1]
    h = lambda D: np.sqrt(D / (1 + D))
    ref = None
    row = []
    rng = np.random.default_rng(0)
    for s in (8, 16, 32):
        vals = []
        for _ in range(6):
            th = rng.uniform(-np.pi, np.pi, 4)
            e = [spec1(s, x) for x in th]
            D = e[0][:, None, None, None] + e[1][None, :, None, None] + e[2][None, None, :, None] + e[3][None, None, None, :]
            vals.append(h(D).sum())
        row.append(np.ptp(vals))
    print("(2351) spread over shifts of the grid sum of a function with a |q| singularity, s=8,16,32: " + " ".join(f"{x:.4f}" for x in row))
    # 4. su(2): 3x4 real matrices, F^2 = e2(sigma^2); measure prod sigma_i prod |sigma_i^2-sigma_j^2|
    def J(R):
        f = lambda c, b, a: (a * b * c * abs((a*a-b*b) * (a*a-c*c) * (b*b-c*c))
                             * np.exp(-0.5 * (a*a*b*b + a*a*c*c + b*b*c*c)))
        n = 400
        # log grid in a, adapted grids in b,c ~ min(a, 12/a)
        A = np.exp(np.linspace(np.log(1e-3), np.log(R), 1200)); tot = np.zeros(len(A))
        x, w = np.polynomial.legendre.leggauss(80)
        for i, a in enumerate(A):
            top = min(a, 12 / a if a > 1e-9 else a)
            b = 0.5 * top * (x + 1); wb = 0.5 * top * w
            B, C = np.meshgrid(b, b, indexing='ij'); m = f(C, B, a)
            tot[i] = 0.5 * (wb[:, None] * wb[None, :] * m).sum() * a
        L = np.log(A)
        return np.concatenate([[0], np.cumsum(0.5 * (tot[1:] + tot[:-1]) * np.diff(L))]), L
    c, L = J(400.0)
    pick = [np.searchsorted(L, np.log(r)) - 1 for r in (5, 10, 20, 40, 80, 160, 320)]
    sl = [(c[pick[i+1]] - c[pick[i]]) / (L[pick[i+1]] - L[pick[i]]) for i in range(len(pick) - 1)]
    print("(2348) su(2): slope of J(R) in log R over R = 5,10,..,320: " + " ".join(f"{x:.5f}" for x in sl))
