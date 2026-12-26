"""GUIDE: a second numerical route to the integrand f of rows 1880/1883.

Route here: solve S at the actually shifted momentum k + p e_0 (no Taylor
series for X, no R/T/U/V algebra), form
  g(p) = Re tr[X(k+p e0) B(p) X(k) B(p)^*],  B(p) = A + p D + p^2 E,
and take the p^2 coefficient by a five-point finite difference. Then
  f = [p^2] g - Re tr(X C) - 8/27,   f_n = -Re tr(X N)/2 - 4/27.
Compare with the analytic formula coded independently here from the trace
terms listed in row 1880 (also with guide.py's integrand). Also test the
reflection symmetry used for folding, and the p=0 Ward identity
A = alpha dS/dk_1 + [Lambda, S] (Lambda diagonal) for the gauge argument.
Floats only.
"""
import math, sys, time
import numpy as np
from common_float import load, mats

S = load(sys.argv[1])  # code folder
n = S["n"]
L = S["length"]
rng = np.random.default_rng(7)

def f_fd(k, h=0.02):
    m = mats(S, k)
    X = np.linalg.inv(m["S"])
    def g(p):
        Xp = np.linalg.inv(mats(S, k + np.array([p, 0, 0, 0]), ("S",))["S"])
        B = m["A"] + p*m["D"] + p*p*m["E"]
        return np.trace(Xp @ B @ X @ B.conj().T).real
    gs = {p: g(p) for p in (-2*h, -h, 0.0, h, 2*h)}
    c2 = (-gs[2*h] + 16*gs[h] - 30*gs[0.0] + 16*gs[-h] - gs[-2*h])/(24*h*h)  # = g2/2, the p^2 coefficient
    ch = c2 - np.trace(X @ m["C"]).real - 2*L
    ne = -np.trace(X @ m["N"]).real/2 - L
    return ch, ne

def f_series(k):
    """Analytic p^2 coefficient with the Taylor jets of X (float)."""
    m = mats(S, k)
    sh = S["shifts"][:, 0]
    ph = np.exp(1j*(S["shifts"] @ np.asarray(k, complex)))
    S1 = np.zeros((n, n), complex); S2 = np.zeros((n, n), complex)
    np.add.at(S1, (S["rows"], S["cols"]), S["vals"][0]*ph*(1j*sh))
    np.add.at(S2, (S["rows"], S["cols"]), S["vals"][0]*ph*(-sh**2/2))
    S1 /= S["DEN"]; S2 /= S["DEN"]
    X0 = np.linalg.inv(m["S"]); X1 = -X0 @ S1 @ X0; X2 = -X0 @ (S1 @ X1 + S2 @ X0)
    A, D, E = m["A"], m["D"], m["E"]
    H = lambda M: M.conj().T
    tr = lambda M: np.trace(M).real
    sq = (tr(X2 @ A @ X0 @ H(A)) + tr(X0 @ E @ X0 @ H(A)) + tr(X0 @ A @ X0 @ H(E))
          + tr(X1 @ D @ X0 @ H(A)) + tr(X1 @ A @ X0 @ H(D)) + tr(X0 @ D @ X0 @ H(D)))
    return sq - tr(X0 @ m["C"]) - 2*L, -tr(X0 @ m["N"])/2 - L

