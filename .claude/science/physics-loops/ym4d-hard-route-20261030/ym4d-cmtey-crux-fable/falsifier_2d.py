#!/usr/bin/env python3
"""Falsifier (C1), (C2) of cmtey-crux-fable.md section 2.  GUIDE ONLY (floating point, mpmath 40 digits).

Exact two-dimensional SU(2) Wilson model on an L x L torus with A = L^2 plaquettes, weight exp(beta * u_p),
u_p = (1/2) tr U_p:
    Z   = a_0^A * sum_j c_j^A,              c_j = I_{2j+1}(beta) / I_1(beta),  j = 0, 1/2, 1, ...
    Z^v = a_0^A * sum_j (-1)^{2j} c_j^A     (one negative plaquette = centre twist of the torus)
    xbar = (1/A) d/dbeta log Z = I_2/I_1 + sum_j c_j^{A-1} c_j' / sum_j c_j^A
Prints F_v = -log(Z^v/Z), the thin-sheet exponent 2 beta xbar, the explicit-map exponent (4 - 2 sqrt 2) beta xbar,
the proved lower bound of the class beta xbar, and the ratio beta xbar / F_v.
"""
import mpmath as mp

mp.mp.dps = 40


def cj(n, beta):
    # n = 2j, c_j = I_{n+1}/I_1
    return mp.besseli(n + 1, beta) / mp.besseli(1, beta)


def dcj(n, beta):
    # derivative of I_{n+1}/I_1 in beta; I_m' = (I_{m-1} + I_{m+1})/2
    i1 = mp.besseli(1, beta)
    im = mp.besseli(n + 1, beta)
    dim = (mp.besseli(n, beta) + mp.besseli(n + 2, beta)) / 2
    di1 = (mp.besseli(0, beta) + mp.besseli(2, beta)) / 2
    return (dim * i1 - im * di1) / i1 ** 2


def exact(A, beta, nmax=None):
    beta = mp.mpf(beta)
    if nmax is None:
        nmax = int(40 + 12 * mp.sqrt(beta) + 4 * beta / max(1, A))
    s = mp.mpf(0)
    sv = mp.mpf(0)
    ds = mp.mpf(0)
    for n in range(0, nmax + 1):
        c = cj(n, beta)
        t = c ** A
        s += t
        sv += (-1) ** n * t
        ds += c ** (A - 1) * dcj(n, beta)
    zv = sv / s
    xbar = mp.besseli(2, beta) / mp.besseli(1, beta) + ds / s
    return zv, xbar


def main():
    k = 4 - 2 * mp.sqrt(2)
    print("A  beta   z_v            F_v=-log z_v   xbar       beta*xbar   (4-2sqrt2)*beta*xbar  2*beta*xbar  C1:F_v<=expl  ratio beta*xbar/F_v")
    worst = None
    for A in (4, 9, 16, 36):
        for beta in (0.5, 1, 2, 4, 8, 16, 32, 64):
            zv, xbar = exact(A, beta)
            fv = -mp.log(zv)
            b = mp.mpf(beta) * xbar
            ok = fv <= k * b
            ratio = b / fv
            print(f"{A:2d} {beta:5.1f}  {mp.nstr(zv, 10):>13s}  {mp.nstr(fv, 10):>13s}  {mp.nstr(xbar, 8):>9s}  "
                  f"{mp.nstr(b, 8):>9s}   {mp.nstr(k * b, 8):>9s}            {mp.nstr(2 * b, 8):>9s}    {str(bool(ok)):5s}       {mp.nstr(ratio, 6)}")
            if worst is None or (k * b - fv) < worst[0]:
                worst = (k * b - fv, A, beta)
    print("smallest slack (explicit-map exponent minus exact F_v):", mp.nstr(worst[0], 8), "at A, beta =", worst[1], worst[2])
    # the theta-function estimate quoted in section 2 (expected outcome), for comparison only
    print("\ncomparison with (1/2) log(pi beta / (2 A)) at large beta/A:")
    for A, beta in ((4, 64), (16, 64), (16, 256), (36, 1024)):
        zv, xbar = exact(A, beta)
        print(f"A={A} beta={beta}: F_v = {mp.nstr(-mp.log(zv), 8)},  (1/2) log(pi beta/(2A)) = {mp.nstr(mp.log(mp.pi * beta / (2 * A)) / 2, 8)}")


if __name__ == "__main__":
    main()
