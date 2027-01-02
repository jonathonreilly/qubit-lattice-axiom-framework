#!/usr/bin/env python3
"""Referee 5, check D.  Global count in (2389) tested on an actual group integral.

One-site SU(2) lattice (v = 1, four links) with the twist z = -1 in the plane (1,2) and w' = +-1 in (0,3):
   Z(z,w') = int dU_0..dU_3 exp( -beta sum_p (1 - Re tr(z_p U_p)/2) ),   product probability Haar.
In quaternions U = (a, u):  tr(U V U^+ V^+)/2 = 1 - 2 |u x v|^2.
Prediction of Lemma 1125 (W = 1): n c_G^3 (2 pi/beta)^{9/2} / U_*,  n = 2, c_G = 1/(2 pi^2),
   U_* = prod_theta Delta_theta = 4*4*8 = 128,   with relative error O(1/beta);
   and Z(z,-1)/Z(z,1) exponentially small.
The estimator is unbiased for the whole group (10 percent of the proposal is Haar), so a missing or double
counted flat orbit or stabiliser would show up as a factor 2.
"""
import numpy as np

rng = np.random.default_rng(12)

def haar(N):
    q = rng.normal(size=(N, 4)); q /= np.linalg.norm(q, axis=1)[:, None]
    return q[:, 0], q[:, 1:]

def cross2(u, v):
    return (np.cross(u, v) ** 2).sum(1)

def Z12(beta, n=220):
    x, w = np.polynomial.legendre.leggauss(n)
    th = 0.5 * np.pi * (x + 1); wt = 0.5 * np.pi * w * (2 / np.pi) * np.sin(th) ** 2
    r2 = np.sin(th) ** 2
    c = 0.5 * (x + 1); wc = 0.5 * w            # |cos gamma| uniform on [0,1]
    A = r2[:, None] * r2[None, :]; W = wt[:, None] * wt[None, :]
    return sum(wc[k] * (W * np.exp(-2 * beta * (1 - A * (1 - c[k] ** 2)))).sum() for k in range(n))

def pair12(beta, N):
    """rejection sampling of exp(-2 beta (1-|u1 x u2|^2)) dHaar^2"""
    out1, out2, got = [], [], 0
    while got < N:
        _, a = haar(1 << 20); _, b = haar(1 << 20)
        keep = rng.random(1 << 20) < np.exp(-2 * beta * (1 - cross2(a, b)))
        out1.append(a[keep]); out2.append(b[keep]); got += keep.sum()
    return np.concatenate(out1)[:N], np.concatenate(out2)[:N]

def proposal(N, sig):
    """U with u near 0 (both signs of a) or Haar; returns u and dHaar/dq"""
    k = rng.random(N) < 0.9
    u = rng.normal(size=(N, 3)) * sig
    bad = (u ** 2).sum(1) >= 1
    while bad.any():
        u[bad] = rng.normal(size=(bad.sum(), 3)) * sig; bad = (u ** 2).sum(1) >= 1
    _, h = haar(N); u = np.where(k[:, None], u, h)
    r2 = np.minimum((u ** 2).sum(1), 1 - 1e-15)
    from scipy.special import gammainc
    gauss = np.exp(-r2 / (2 * sig ** 2)) / (2 * np.pi * sig ** 2) ** 1.5 / gammainc(1.5, 1 / (2 * sig ** 2))
    hd = 1 / (2 * np.pi ** 2 * np.sqrt(1 - r2))       # Haar density in u for each sign of a
    return u, hd / (0.9 * 0.5 * gauss + 0.1 * hd)

def run(beta, N=1500000):
    u1, u2 = pair12(beta, N); sig = 0.75 / np.sqrt(beta)
    u0, w0 = proposal(N, sig); u3, w3 = proposal(N, sig)
    S = cross2(u0, u1) + cross2(u0, u2) + cross2(u3, u1) + cross2(u3, u2); c = cross2(u0, u3)
    f1 = w0 * w3 * np.exp(-2 * beta * (S + c)); f2 = w0 * w3 * np.exp(-2 * beta * (S + 1 - c))
    z = Z12(beta); pred = 2 * (2 * np.pi ** 2) ** -3 * (2 * np.pi / beta) ** 4.5 / 128
    return z * f1.mean() / pred, z * f1.std() / np.sqrt(N) / pred, f2.mean() / f1.mean()

if __name__ == "__main__":
    for beta in (5, 10, 20, 40, 80):
        r, e, q = run(beta)
        print(f"beta={beta:3d}: Z(z,1)/prediction = {r:.4f} +- {e:.4f}   beta*(ratio-1) = {beta*(r-1):+.2f}   Z(z,-1)/Z(z,1) = {q:.2e}", flush=True)
