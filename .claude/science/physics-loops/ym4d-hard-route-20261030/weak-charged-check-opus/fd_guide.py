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

S = load(sys.argv[1])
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

t0 = time.time()
mx = 0
for _ in range(12):
    k = rng.uniform(0, 2*math.pi, 4)
    a, b = f_fd(k), f_series(k)
    mx = max(mx, abs(a[0]-b[0]), abs(a[1]-b[1]))
    print(f"k={np.round(k,3)} fd=({a[0]:.9f},{a[1]:.9f}) series=({b[0]:.9f},{b[1]:.9f})")
print("max |fd - series| over 12 points:", mx)
# reflection symmetry k_i -> -k_i
ms = 0
for _ in range(8):
    k = rng.uniform(0, 2*math.pi, 4)
    base = f_series(k)
    for i in range(4):
        kk = k.copy(); kk[i] = -kk[i]
        r = f_series(kk)
        ms = max(ms, abs(r[0]-base[0]), abs(r[1]-base[1]))
print("max asymmetry |f(R_i k) - f(k)| over 8 points x 4 axes:", ms)
# Ward identity at p = 0 for A along the link axis (code axis 1)
for _ in range(3):
    k = rng.uniform(0, 2*math.pi, 4)
    m = mats(S, k, ("S", "A"))
    sh = S["shifts"][:, 1]
    ph = np.exp(1j*(S["shifts"] @ k.astype(complex)))
    dS = np.zeros((n, n), complex)
    np.add.at(dS, (S["rows"], S["cols"]), S["vals"][0]*ph*(1j*sh))
    dS /= S["DEN"]
    # unknowns: alpha and Lambda_d; model alpha dS + Lambda S - S Lambda
    Sm = m["S"]
    cols = [dS.ravel()]
    for d in range(n):
        Md = np.zeros((n, n), complex)
        Md[d, :] += Sm[d, :]; Md[:, d] -= Sm[:, d]
        cols.append(Md.ravel())
    Mt = np.array(cols).T
    sol, *_ = np.linalg.lstsq(Mt, m["A"].ravel(), rcond=None)
    res = np.linalg.norm(Mt @ sol - m["A"].ravel())/np.linalg.norm(m["A"])
    lam = sol[1:]
    print(f"Ward fit at k={np.round(k,3)}: alpha={sol[0]:.6f}, rel residual {res:.2e}, "
          f"Lambda distinct values (rounded) {np.unique(np.round(lam.imag - lam.imag.mean(), 6))[:12]}")
print(f"seconds {time.time()-t0:.1f}")
