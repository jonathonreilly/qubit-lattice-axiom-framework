#!/usr/bin/env python3
"""twin_numbers.py -- exact checks (C1)-(C12) for Theorem TWIN of library/gap-middle-fable.md.

Only integers and fractions.Fraction are used.  Powers with rational exponents are handled through
upper bounds of base-10 logarithms that are themselves proved by integer comparisons
(for example 43^1000 <= 10^1634).  Run:  python3 -I twin_numbers.py
"""
from fractions import Fraction as F
from math import comb, factorial

ok = True
def check(name, cond, info=""):
    global ok
    ok = ok and bool(cond)
    print(("PASS " if cond else "FAIL ") + name + ((" : " + info) if info else ""))

# ---- parameters of the theorem -------------------------------------------------------------
N10   = 280                      # q0 = 10^N10
Q_LOG = F(3 * N10, 2)            # log10 of q0^(3/2); an integer because N10 is even
L0    = 4096                     # smallest torus side used
theta = F(1, 400)                # 1 - phi on the tight set
etab  = F(1, 4000)               # upper bound for eta = phi(1 - eps)
capI  = F(7, 50)                 # upper bound for phi on label I
floorT= F(1, 8)                  # lower bound for phi on label T
Gamma = 6 * (1 - theta)
delta0= F(1, 2560000)            # target for the chessboard norm of the bad event
u0    = 6400 * delta0            # = 1/400

# ---- rational enclosures of e and pi ---------------------------------------------------------
e_lo = sum(F(1, factorial(n)) for n in range(0, 13))             # e > e_lo
e_hi = e_lo + F(1, factorial(13)) * 2                            # e < e_lo + 2/13!
pi_lo, pi_hi = F(223, 71), F(22, 7)                              # Archimedes

def exp_upper(x, N=30):
    """rational upper bound for exp(x), 0 <= x < N+2"""
    s = sum(x**n / factorial(n) for n in range(N + 1))
    return s + x**(N + 1) / factorial(N + 1) / (1 - x / (N + 2))

# (C1) eta <= exp(-17/2) < 1/4000
check("C1 exp(17/2) > 4000", e_lo**17 > 4000**2)
# (C2) phi on I: (1-2/q)^q <= exp(-2) < 7/50
check("C2 exp(2) > 50/7", e_lo**2 > F(50, 7))
# (C3) phi on T: (1-2/q)^q >= exp(-2-4/q) >= exp(-2.04) >= 1/8 for q >= 100
check("C3 exp(2.04) <= 8", exp_upper(F(204, 100)) <= 8)
# (C4) 4 sqrt2/(3 pi) <= 601/1000   <=>  32 * 10^6 <= 601^2 * 9 * pi^2
check("C4 v-constant", 32 * 10**6 <= 601**2 * 9 * pi_lo**2)
# (C5) 17^(3/2) <= 70.1 and (601/1000)*70.1 <= 43
check("C5 17^(3/2)", F(701, 10)**2 >= 17**3 and F(601, 1000) * F(701, 10) <= 43)
# (C6) b(r) >= r^3/5 for r <= 1/40 :  (2/(3 pi)) (1 - r^2/5) >= 1/5, and r^3/5 = q^(-3/2)/320000
check("C6 b-constant", F(2, 3) / pi_hi * (1 - F(1, 1600 * 5)) >= F(1, 5) and 5 * 40**3 == 320000)
# (C7) exponent factor
xi = (1 + F(1, 3 * L0**4)) * (1 + 23 * etab) / (1 - theta)
check("C7 (1+L0^-4/3)(1+23 eta)/(1-theta) <= 93/92", xi <= F(93, 92), "value-1 = %.6f" % float(xi - 1))
# (C8) (1-2/L)^4 >= 1-8/L >= 511/512 for L >= L0
check("C8 bulk factor", 1 - F(8, L0) >= F(511, 512))
# A < Gamma in both families
check("C8b A_k < Gamma, A'_j < Gamma", F(23, 4) + etab * F(1, 4) < Gamma and 6 - (1 - capI) * F(1, 4) < Gamma)

# ---- (C9) the sum over patterns ------------------------------------------------------------
check("lg 43 <= 1.634", 43**1000 <= 10**1634)
check("lg 320000 <= 5.506", 32**1000 <= 10**1506)
lg43, lg32e4 = F(1634, 1000), F(5506, 1000)
lgv = lg43 - Q_LOG            # log10 of the bound 43 q^(-3/2) for v(eps)        (negative)
lgB = lg32e4 + Q_LOG          # log10 of the bound 320000 q^(3/2) for 1/b(r)     (positive)
check("v-bound below 1", lgv < 0)
xs, slopes = [], []
for k in range(1, 24):                                   # coarse mixed patterns with k ordered classes
    e1 = F(k + 1, 8) * F(511, 512)                       # lower bound for the peel density m_sigma/L^4
    e2 = F(93 * k, 736)                                  # upper bound for (3+L^-4) A_k/Gamma
    xs.append(e1 * lgv + e2 * lgB); slopes.append(e2 - e1)
for j in range(1, 25):                                   # all classes ordered, j of them intermediate
    e1 = 3 * F(511, 512)
    e2 = (3 + F(1, L0**4)) * (6 - (1 - capI) * F(j, 4)) / Gamma
    xs.append(e1 * lgv + e2 * lgB); slopes.append(e2 - e1)
check("C9a every term decreases in q", max(slopes) < 0, "max slope %.5f" % float(max(slopes)))
check("C9b max log10 term <= -15", max(xs) <= -15, "max = %.3f" % float(max(xs)))
nterms = sum(comb(24, k) for k in range(1, 24)) + sum(comb(24, j) for j in range(1, 25))
check("C9c number of terms <= 10^8 and delta0 >= 10^-7", nterms <= 10**8 and delta0 >= F(1, 10**7), "terms = %d" % nterms)
# hence  sum <= 10^8 * 10^-15 = 10^-7 <= delta0

# ---- (C10) Peierls bound --------------------------------------------------------------------
pi_bound = 4 * u0 + 32 * u0**2 + F(1, 10**100)
check("C10a 8 L u^(L/2) <= 10^-100 at L = L0 and decreasing", 8 * L0 * u0**(L0 // 2) <= F(1, 10**100) and (L0 + 2) * u0 <= L0)
check("C10b pi <= 0.0103", pi_bound <= F(103, 10000), "pi <= %.6f" % float(pi_bound))

# ---- (C11) the forbidden window [1/32, 1/16] for f'/6 ---------------------------------------
kap = F(1, 1000)
rT_hi = (F(1, 16) + kap) / floorT
rT_lo = F(1, 32) - kap - etab - F(1, 1000)
rN_lo = 1 - rT_hi - F(1, 1000)
low = rT_lo * rN_lo * (1 - 1000 * delta0)
check("C11 window", rT_lo > 0 and rN_lo > 0 and low > pi_bound, "E[rho_T rho_N] >= %.6f > %.6f" % (float(low), float(pi_bound)))

# ---- (C12) small coupling: f'(J) <= 12 eta + 12 e v(eps) < 3/16 for J <= 1/48 -----------------
check("C12 small J", 12 * etab + 12 * e_hi * 43 * F(1, 10**int(Q_LOG)) < F(3, 16))

# ---- information only: the smallest even exponent that passes C9b -----------------------------
for n10 in range(2, 400, 2):
    ql = F(3 * n10, 2); lv = lg43 - ql; lb = lg32e4 + ql
    m = max([F(k + 1, 8) * F(511, 512) * lv + F(93 * k, 736) * lb for k in range(1, 24)] +
            [3 * F(511, 512) * lv + (3 + F(1, L0**4)) * (6 - (1 - capI) * F(j, 4)) / Gamma * lb for j in range(1, 25)])
    if m <= -15:
        print("info: C9b first passes at q = 10^%d (the theorem uses 10^%d)" % (n10, N10)); break

print("RESULT: TWIN-NUMBERS-OK" if ok else "RESULT: TWIN-NUMBERS-FAIL")
raise SystemExit(0 if ok else 1)
