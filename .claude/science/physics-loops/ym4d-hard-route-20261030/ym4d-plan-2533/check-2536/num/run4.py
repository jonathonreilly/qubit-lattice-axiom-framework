"""Guide only, never a proof step.  Example C1 of check.md section 11 (ladder with ruler heights), theta = 2^-8.
C(t) = t^-6 S(t), S(t) = sum_n w_n u(t m_n), u(z) = z^3 K3(z)/8.
L_n = 14(1+r(n)), r = exponent of 2 in n; T_n = L_n/m_n; w_{n+1} = w_n u(L_n); m_{n+1} = theta/T_n.
Masses and times are on the grid 2^(i/16), so L_n is replaced by the nearest grid value; the test uses the actual value.

CRITERIA FIXED BEFORE THE RUN (direction: each can only speak against the written proof)
 G1 for all inner n: d(T_n/2) >= L_n/2 + 0.69.  FAIL if violated by more than 1e-6.
 G2 for all grid times with 8 <= t m_n <= L_n/2: d(t) >= t m_n + 0.69.  FAIL as above.
 G3 log y_n - log y_0 >= 4.7 n - 1 for all n, y_n = T_n^4 w_{n+1}.
 G4 window [d*+0.5, 20]: every visit reaches d >= 21 within (2^5+1)(log2(84*256)+1) = 508.0 doublings.
 G5 log c_n <= log c_1 + 20 - 1.9(n-1), c_n = w_n/m_n^2.
"""
import math, os
from spectral import lk, lse, M, LOG2
assert os.environ.get("OMP_NUM_THREADS") == "1"
NA = 140
def r(n):
    k = 0
    while n % 2 == 0: n //= 2; k += 1
    return k
def lu(i):  # log u(2^(i/M)) = 3 log z + log K3 - log 8 ; lk = log(K3/z^3)
    z = i / M * LOG2
    return lk(i) + 6 * z - math.log(8.0)
jm = [None, 0]; lw = [None, 0.0]; iT = [None]; L = [None]
for n in range(1, NA + 1):
    iL = round(M * math.log2(14 * (1 + r(n))))
    L.append(2.0 ** (iL / M)); iT.append(iL - jm[n])
    lw.append(lw[n] + lu(iL)); jm.append(-8 * M - iT[n])
atoms = [(jm[n], lw[n]) for n in range(1, NA + 1)]
def S(i):   # only atoms that can matter: |i+j| window
    return lse([w + (lu(i + j) if i + j > -40 * M else 0.0) for j, w in atoms if i + j < 14 * M])
cache = {}
def d(i):
    for k in (i, i + M):
        if k not in cache: cache[k] = S(k)
    return 6 * LOG2 + cache[i] - cache[i + M]
last = NA - 4
g1 = min(d(iT[n] - M) - L[n] / 2 for n in range(2, last))
print("G1 min of d(T_n/2) - L_n/2 = %.4f  need >= 0.69: %s" % (g1, "ok" if g1 >= 0.69 - 1e-6 else "FAIL"))
g2 = min(d(i) - 2.0 ** ((i + jm[n]) / M) for n in range(2, last)
         for i in range(3 * M - jm[n], iT[n] - M + 1))
print("G2 min of d - z on [8, L_n/2]  = %.4f  need >= 0.69: %s" % (g2, "ok" if g2 >= 0.69 - 1e-6 else "FAIL"))
ly = [None] + [4 * iT[n] / M * LOG2 + lw[n + 1] for n in range(1, NA + 1)]
ly0 = 4 * (-8 * M - jm[1]) / M * LOG2 + lw[1]
g3 = min(ly[n] - ly0 - 4.7 * n for n in range(1, NA + 1))
print("G3 min of log y_n - log y_0 - 4.7 n = %.3f  need >= -1: %s ; mean growth per step %.3f" % (g3, "ok" if g3 >= -1 else "FAIL", (ly[NA] - ly0) / NA))
dstar = 10 * LOG2
lo, hi = iT[1], iT[last - 40]
worst = 0; visits = 0
for i in range(lo, hi):
    x = d(i)
    if dstar + 0.5 <= x <= 20:
        visits += 1; n = 1
        while d(i + n * M) < 21: n += 1
        worst = max(worst, n)
bound = 33 * (math.log2(84 * 256) + 1)
print("G4 visits %d, worst wait %d doublings, bound %.1f: %s ; doublings covered %.0f" % (visits, worst, bound, "ok" if worst <= bound else "FAIL", (hi - lo) / M))
lc = [None] + [lw[n] - 2 * jm[n] / M * LOG2 for n in range(1, NA + 1)]
g5 = max(lc[n] - lc[1] - 20 + 1.9 * (n - 1) for n in range(1, NA + 1))
print("G5 max of log c_n - bound = %.3f need <= 0: %s ; mean decrease per step %.3f ; largest log c_n - log c_1 = %.2f" % (g5, "ok" if g5 <= 0 else "FAIL", (lc[1] - lc[NA]) / (NA - 1), max(lc[n] - lc[1] for n in range(1, NA + 1))))
