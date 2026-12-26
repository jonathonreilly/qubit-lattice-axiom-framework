"""F5: Haar integration by parts with X = (1/2) sum sin(rho) d/drho, div X = (3/2) sum cos(rho),
and the full identity (8) in a chain with two free links where a = dS/dalpha is not zero. GUIDE only.
Quaternion units T_a = i sigma_a: T_a T_b = -delta_ab - eps_abc T_c."""
import math
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import ive

def qmul(p, q):  # arrays (...,4)
    p0, pv = p[..., 0], p[..., 1:]
    q0, qv = q[..., 0], q[..., 1:]
    s = p0 * q0 - np.sum(pv * qv, -1)
    v = p0[..., None] * qv + q0[..., None] * pv - np.cross(pv, qv)
    return np.concatenate([s[..., None], v], -1)

def conj(q):
    return q * np.array([1, -1, -1, -1])

def grid(nr, nt, nphi):
    xr, wr = leggauss(nr); rho = (xr + 1) * math.pi / 2; wr = wr * math.pi / 2 * np.sin(rho) ** 2 * 2 / math.pi
    xt, wt = leggauss(nt); th = np.arccos(xt); wt = wt / 2
    ph = 2 * math.pi * np.arange(nphi) / nphi; wp = np.full(nphi, 1 / nphi)
    R, Th, Ph = np.meshgrid(rho, th, ph, indexing='ij')
    W = (wr[:, None, None] * wt[None, :, None] * wp[None, None, :]).ravel()
    n = np.stack([np.sin(Th) * np.cos(Ph), np.sin(Th) * np.sin(Ph), np.cos(Th)], -1).reshape(-1, 3)
    r = R.ravel()
    q = np.concatenate([np.cos(r)[:, None], np.sin(r)[:, None] * n], 1)
    v = np.concatenate([-np.sin(r)[:, None], np.cos(r)[:, None] * n], 1)  # d q / d rho
    return q, v, r, W

# ---------- (a) one link, non-class S and f ----------
q, v, r, W = grid(40, 24, 48)
print("sum of Haar weights", W.sum())
def S1(q):  # smooth, non-class; polynomial in quaternion components
    return 1 - q[:, 0] + 0.3 * q[:, 1] * q[:, 2] + 0.2 * q[:, 3] + 0.1 * q[:, 0] * q[:, 1] ** 2
def f1(q):
    return q[:, 1] + q[:, 2] * q[:, 3] + q[:, 0] ** 2 + 0.5 * q[:, 1] * q[:, 0]
def Xg(g, q, v, r, h=1e-6):  # (1/2) sin(rho) * directional derivative along v (central difference on the polynomial extension)
    return 0.5 * np.sin(r) * (g(q + h * v) - g(q - h * v)) / (2 * h)
for b in (0.5, 2.0, 5.0):
    w = W * np.exp(-b * S1(q)); w /= w.sum()
    E = lambda g: w @ g
    cov = lambda x, y: E(x * y) - E(x) * E(y)
    S, f = S1(q), f1(q)
    Wb = b * (S - Xg(S1, q, v, r)) + 1.5 * np.cos(r) - 1.5
    lhs = b * cov(f, S)
    rhs = E(Xg(f1, q, v, r)) + cov(f, Wb)
    print(f"F5a b={b}: b Cov(f,S)={lhs:.12f}  <Xf>+Cov(f,W)={rhs:.12f}  diff={lhs-rhs:.2e}")

# ---------- (b) chain with two free links, lift exp(t alpha T/3) ----------
e3 = np.array([0, 0, 0, 1.0])
def parts(Y1, Y2):
    """S0, a, c as multilinear expressions; also the linear parts to differentiate."""
    P0 = lambda A: qmul(A, e3)[..., 0]   # Re tr(A T)/2 ... used for a
    a = -(qmul(Y1, e3)[..., 0] + qmul(qmul(Y2, e3), conj(Y1))[..., 0] + qmul(e3, conj(Y2))[..., 0]) / 3
    c = (Y1[..., 0] + qmul(Y2, conj(Y1))[..., 0] + Y2[..., 0]) / 9 * 0.5 * 2 / 2 * 2
    S = 3 - (Y1[..., 0] + qmul(Y2, conj(Y1))[..., 0] + Y2[..., 0])
    return S, a, c
# c: d^2/dalpha^2 of -(Re tr(...)/2) with exp(alpha T/3) gives +(1/9) Re tr(...)/2 = (1/9) * scalar part
def parts_exact(Y1, Y2):
    s1 = Y1[..., 0]; s12 = qmul(Y2, conj(Y1))[..., 0]; s2 = Y2[..., 0]
    S = 3 - (s1 + s12 + s2)
    a = -(qmul(Y1, e3)[..., 0] + qmul(qmul(Y2, e3), conj(Y1))[..., 0] + qmul(e3, conj(Y2))[..., 0]) / 3
    c = (s1 + s12 + s2) / 9
    return S, a, c

qg, vg, rg, Wg = grid(16, 10, 20)
N = len(Wg)
print("chain grid points per link", N)
def chain_rhs(b):
    acc = {}
    keys = ["w", "c", "Xc", "aXa", "a2", "A", "Wb", "AWb", "a"]
    tot = {k: 0.0 for k in keys}
    h = 1e-6
    for i in range(N):
        Y1 = np.broadcast_to(qg[i], (N, 4)); V1 = np.broadcast_to(vg[i], (N, 4)); r1 = rg[i]
        Y2, V2, r2 = qg, vg, rg
        S, a, c = parts_exact(Y1, Y2)
        # X = X1 + X2 by central differences along each link's rho-direction (exact up to h^2 for these multilinear forms)
        def X(fun_idx):
            out = 0.0
            for (dY1, dY2, rr) in ((V1, 0 * V2, r1), (0 * V1, V2, r2)):
                fp = parts_exact(Y1 + h * dY1, Y2 + h * dY2)[fun_idx]
                fm = parts_exact(Y1 - h * dY1, Y2 - h * dY2)[fun_idx]
                out = out + 0.5 * np.sin(rr) * (fp - fm) / (2 * h)
            return out
        XS, Xa, Xc = X(0), X(1), X(2)
        divX = 1.5 * (np.cos(r1) + np.cos(r2)) - 3.0
        Wb = b * (S - XS) + divX
        w = Wg[i] * Wg * np.exp(-b * S)
        A = b * a ** 2 - c
        for k, val in (("w", 1.0), ("c", c), ("Xc", Xc), ("aXa", a * Xa), ("a2", a ** 2), ("A", A),
                       ("Wb", Wb), ("AWb", A * Wb), ("a", a)):
            tot[k] += np.sum(w * val)
    Z = tot["w"]
    m = {k: tot[k] / Z for k in keys}
    cflat = 1 / 3
    rhs = m["c"] - cflat - m["Xc"] + 2 * b * (m["aXa"] - m["a2"]) + (m["AWb"] - m["A"] * m["Wb"])
    H = b * m["c"] - b ** 2 * (m["a2"] - m["a"] ** 2)
    return rhs, H, m["a"]

def H_exact(b, nmax=200):
    n = np.arange(nmax)
    fh = 2 * (n + 1) * ive(n + 1, b) / b  # times e^{b} e^{-b}: common factor drops
    cn = fh ** 3 / (n + 1) ** 2
    return np.sum(cn * (n + 1) * n * (n + 2) / 3) / np.sum(cn * (n + 1))

for b in (0.7, 1.5, 3.0):
    hb = 1e-3
    dH = (H_exact(b - 2 * hb) - 8 * H_exact(b - hb) + 8 * H_exact(b + hb) - H_exact(b + 2 * hb)) / (12 * hb)
    rhs, Hq, amean = chain_rhs(b)
    print(f"F5b b={b}: H exact={H_exact(b):.10f} H quad={Hq:.10f} <a>={amean:.1e}; "
          f"dH/db - c_flat exact={dH-1/3:.10f}  RHS(8) quad={rhs:.10f}  rel diff={abs(rhs-(dH-1/3))/abs(dH-1/3):.2e}", flush=True)

# ---------- (c) two-step chain from Bessel functions, large b ----------
from mpmath import mp, besseli, mpf, diff
mp.dps = 40
for b in (1e3, 1e4, 1e5):
    Hf = lambda bb: bb * besseli(2, 2 * bb) / (2 * besseli(1, 2 * bb))
    val = (diff(Hf, mpf(b)) - mpf(1) / 2) * mpf(b) ** 2
    print(f"F5c b={b:g}: b^2 (H'_b - 1/2) = {float(val):.8f}   (-3/64 = {-3/64:.8f})")
