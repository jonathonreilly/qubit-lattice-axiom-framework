#!/usr/bin/env python3
"""Guide G6 (check 2548): the block version of (V3) on two links with CORRELATED tilts.

Law on S^3 x S^3, zonal in each factor about a fixed axis:
    p = sum_k alpha_k  mu_{tau_1^k} (x) mu_{tau_2^k},   tau_i^k = beta*H + eta_i^k,  |eta_i^k| <= 2 beta,
mu_tau(d theta) proportional to sin^2(theta) exp(tau cos theta) d theta.
The source's proof allows any joint law alpha of the tilts.  For each case the script compares

    C_zonal = 1 / (smallest nonzero eigenvalue of the Dirichlet form of p on functions of (theta_1, theta_2)),
              plain round metric  (this is <= the true Poincare constant, so the test is one-sided:
              it can expose a violation, it cannot prove the bound),
    B6      = pi^2 * sup_t ( 1 + sum_s alpha_s |s-t|^2 int_0^1 (1-u) exp(J(u;t,s)) du )   -- (V6), plain metric,
    B3      = 8 pi^2 (1 + 2 beta^2) exp(beta * Phi),  Phi = 2 * min(2, 2/H)              -- (V3), plain metric.

Claim under test: C_zonal <= B6 <= B3.  A floating-point guide, never a proof step.
"""
import math
import sys
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from scipy.special import ive
from scipy.integrate import quad


def F(tau):
    """log int exp(tau x_0) dHaar on S^3 = log(2 I_1(|tau|)/|tau|)."""
    m = abs(tau)
    if m < 1e-8:
        return m * m / 8.0
    return math.log(2.0 * ive(1, m) / m) + m


def czonal(beta, H, etas, alpha, n=72):
    th = (np.arange(n) + 0.5) * math.pi / n
    h = math.pi / n
    c = np.cos(th)
    base = np.sin(th) ** 2
    # log density on the grid, relative to d theta_1 d theta_2
    logs = []
    for (e1, e2), a in zip(etas, alpha):
        t1 = beta * H + e1
        t2 = beta * H + e2
        logs.append(math.log(a) + (t1 * c - F(t1))[:, None] + (t2 * c - F(t2))[None, :])
    logs = np.array(logs)
    mx = logs.max(axis=0)
    logp = mx + np.log(np.exp(logs - mx).sum(axis=0))
    logw = logp + np.log(base)[:, None] + np.log(base)[None, :]
    logw -= logw.max()
    w = np.exp(logw)                       # weight at grid points
    N = n * n
    idx = np.arange(N).reshape(n, n)
    rows, cols, vals = [], [], []
    diag = np.zeros(N)
    # edges in direction 1 and 2, weight = geometric mean of the end weights (keeps symmetry and positivity)
    for (ia, ib) in ((idx[:-1, :], idx[1:, :]), (idx[:, :-1], idx[:, 1:])):
        a_ = ia.ravel()
        b_ = ib.ravel()
        we = np.exp(0.5 * (logw.ravel()[a_] + logw.ravel()[b_])) / (h * h)
        rows += [a_, b_]
        cols += [b_, a_]
        vals += [-we, -we]
        np.add.at(diag, a_, we)
        np.add.at(diag, b_, we)
    rows.append(np.arange(N))
    cols.append(np.arange(N))
    vals.append(diag)
    K = sp.csc_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(N, N))
    m = w.ravel()
    keep = m > 1e-280
    K = K[keep][:, keep]
    m = m[keep]
    s = 1.0 / np.sqrt(m)
    A = sp.diags(s) @ K @ sp.diags(s)
    A = (A + A.T) * 0.5
    ev = spla.eigsh(A.tocsc(), k=3, sigma=-1e-3, which='LM', return_eigenvectors=False)
    ev = np.sort(ev)
    return 1.0 / ev[1], ev[0]


def b6(beta, H, etas, alpha):
    ts = [(beta * H + e1, beta * H + e2) for (e1, e2) in etas]
    best = 0.0
    for t in ts:
        tot = 1.0
        for s_, a in zip(ts, alpha):
            d2 = (s_[0] - t[0]) ** 2 + (s_[1] - t[1]) ** 2
            if d2 == 0.0:
                continue

            def integrand(u):
                J = 0.0
                for i in range(2):
                    J += (1 - u) * F(t[i]) + u * F(s_[i]) - F((1 - u) * t[i] + u * s_[i])
                return (1 - u) * math.exp(J)
            val, _ = quad(integrand, 0.0, 1.0, limit=200)
            tot += a * d2 * val
        best = max(best, tot)
    return math.pi ** 2 * best


def main():
    print("(V3) block version, two links, correlated tilts; plain metric; claim C_zonal <= B6 <= B3")
    ok_all = True
    worst = 0.0
    for beta in (1.0, 2.0, 3.0, 4.0, 5.0):
        for H in (0.0, 1.0, 2.5, 4.0):
            cases = {
                "same-sign wells": ([(2 * beta, 2 * beta), (-2 * beta, -2 * beta)], [0.5, 0.5]),
                "opposite wells ": ([(2 * beta, -2 * beta), (-2 * beta, 2 * beta)], [0.5, 0.5]),
                "four wells     ": ([(2 * beta, 2 * beta), (2 * beta, -2 * beta), (-2 * beta, 2 * beta),
                                     (-2 * beta, -2 * beta)], [0.25, 0.25, 0.25, 0.25]),
                "skew three     ": ([(2 * beta, -beta), (-2 * beta, 0.5 * beta), (0.0, 2 * beta)], [0.6, 0.3, 0.1]),
            }
            for name, (etas, alpha) in cases.items():
                C, ev0 = czonal(beta, H, etas, alpha)
                B6 = b6(beta, H, etas, alpha)
                Phi = 2 * min(2.0, 2.0 / H if H > 0 else 2.0)
                B3 = 8 * math.pi ** 2 * (1 + 2 * beta ** 2) * math.exp(beta * Phi)
                ok = (C <= B6 * (1 + 1e-9)) and (B6 <= B3 * (1 + 1e-9))
                ok_all &= ok
                worst = max(worst, C / B6)
                print("   beta=%4.1f H=%3.1f %s: C_zonal=%11.5g  B6=%11.5g  B3=%11.5g  log(C_zonal)/beta=%+6.3f  "
                      "lowest ev=%+.1e  %s" % (beta, H, name, C, B6, B3, math.log(C) / beta, ev0,
                                               "ok" if ok else "VIOLATION"))
    print("   largest C_zonal/B6 = %.4g;  %s" % (worst, "all cases consistent with the claim" if ok_all
                                                 else "SOME CASE VIOLATES THE CLAIM"))


if __name__ == "__main__":
    main()
