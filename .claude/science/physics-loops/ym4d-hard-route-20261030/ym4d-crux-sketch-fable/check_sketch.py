#!/usr/bin/env python3
"""Arithmetic checks for library/gap-crux-sketch-fable.md (FINISH row 2043).

Standard library only. Parts A and B are exact (fractions). Part C is a
floating-point GUIDE for a classical identity (Schur orthogonality); it is
not a proof step. Run:  python3 -I check_sketch.py
"""
from fractions import Fraction as Fr
import math

ok = True

def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and bool(cond)

# --- Part A. Exponent condition of the two-leaf reduction (Section 4.4) ---
# Error of the carry: (ell*/a_T)^d * L^(-2 (K_ref - k_T)), with
# ell* = L^(K_ref (r - 1)) (r = kappa/kappa_1).  Exponent of L per unit K_ref:
#   d (r - 1) - 2 < 0   <=>   r < (d + 2)/d.
for d in (2, 3, 4, 5):
    thr = Fr(d + 2, d)
    # the exponent vanishes exactly at the threshold
    check(f"A1 d={d}: exponent d(r-1)-2 is 0 at r=(d+2)/d={thr}", d * (thr - 1) - 2 == 0)
    # efficiency form: a gain fraction f gives r = 1/f, so f > d/(d+2)
    check(f"A2 d={d}: needed fraction of the one-loop gain f > {Fr(d, d + 2)}", 1 / thr == Fr(d, d + 2))
# Theorem T (row 1332) writes the bound as c < (log L)/kappa + log(1/q)/(4 kappa).
# With q = L^(-2) this is (1 + 2/4) (log L)/kappa = (3/2) (log L)/kappa.
check("A3 row-1332 form at q=L^-2, d=4 equals 3/2", Fr(1) + Fr(2, 4) == Fr(3, 2) == Fr(4 + 2, 4))

# --- Part B. Trajectory slope for a general simple group (Section 5) ---
# Wilson weight exp(-beta (1 - Re chi_rho(U_p)/d_rho)); beta = d_rho/(T_rho g^2);
# one loop: 1/g^2 = 2 b0 log(1/(a Lambda)), b0 = 11 C2(G)/(48 pi^2).
# So beta/log(1/a) -> c_G / pi^2 with c_G = 11 C2 d_rho / (24 T_rho).
def slope_coeff(C2, d_rho, T_rho):
    return Fr(11) * C2 * d_rho / (24 * T_rho)
check("B1 SU(2) fundamental: c_G = 11/3 (release: 11/(3 pi^2))", slope_coeff(2, 2, Fr(1, 2)) == Fr(11, 3))
check("B2 SU(3) fundamental: c_G = 33/4", slope_coeff(3, 3, Fr(1, 2)) == Fr(33, 4))
for N in (2, 3, 4, 5, 6):
    check(f"B3 SU({N}): c_G = 11 N^2/12", slope_coeff(N, N, Fr(1, 2)) == Fr(11 * N * N, 12))
# kappa_1 (size exponent): L^K = exp(kappa_1 beta_K), kappa_1 = pi^2 / c_G.
check("B4 SU(2): kappa_1 = 3 pi^2/11, lossy threshold (3/2) kappa_1 = 9 pi^2/22",
      Fr(3, 2) * Fr(3, 11) == Fr(9, 22))

# --- Part C (GUIDE, floats). Class twist = convolution with an orbital measure ---
# For SU(2): if U has class angle al and h has class angle th, then for Haar g
# cos(class angle of U g h g^-1) is uniform on [cos(al+th), cos(al-th)].
# Claim: average of chi_j over that law = chi_j(al) chi_j(th)/(2j+1).
def chi(j2, a):  # character of spin j = j2/2 at class angle a
    n = j2 + 1
    s = math.sin(a)
    return math.sin(n * a) / s

def avg(fun, al, th, m=20000):
    c0, c1 = math.cos(al) * math.cos(th), math.sin(al) * math.sin(th)
    tot = 0.0
    for i in range(m):  # midpoint rule in t on [-1, 1]
        t = -1 + (2 * i + 1) / m
        tot += fun(math.acos(max(-1.0, min(1.0, c0 + t * c1))))
    return tot / m

worst = 0.0
for j2 in range(0, 7):
    for al in (0.3, 0.9, 1.7, 2.6):
        for th in (0.2, 1.1, 2.0, 3.0):
            lhs = avg(lambda a: chi(j2, a), al, th)
            rhs = chi(j2, al) * chi(j2, th) / (j2 + 1)
            worst = max(worst, abs(lhs - rhs))
check(f"C1 orbital convolution multiplier chi_j(th)/d_j (max abs error {worst:.2e})", worst < 1e-5)

# Wilson weight exp(beta cos a): closed form of the class-twisted weight.
worst = 0.0
for beta in (0.5, 2.3, 8.0):
    for al in (0.3, 1.7, 2.6):
        for th in (0.2, 1.1, 3.0):
            lhs = avg(lambda a: math.exp(beta * math.cos(a)), al, th)
            x = beta * math.sin(al) * math.sin(th)
            rhs = math.exp(beta * math.cos(al) * math.cos(th)) * (math.sinh(x) / x)
            worst = max(worst, abs(lhs - rhs) / rhs)
check(f"C2 class-twisted Wilson weight closed form (max rel error {worst:.2e})", worst < 1e-6)

# theta = pi is the centre flip: multiplier (-1)^(2j); small theta: 1 - (2/3) j (j+1) theta^2.
worst = 0.0
for j2 in range(0, 9):
    n = j2 + 1
    th = math.pi - 1e-7
    worst = max(worst, abs(math.sin(n * th) / (n * math.sin(th)) - (-1) ** j2))
check(f"C3 multiplier at theta=pi is (-1)^(2j) (max abs error {worst:.2e})", worst < 1e-5)
worst = 0.0
for j2 in range(0, 9):
    n = j2 + 1
    j = j2 / 2
    th = 1e-3
    worst = max(worst, abs((1 - math.sin(n * th) / (n * math.sin(th))) / th ** 2 - (2 / 3) * j * (j + 1)))
check(f"C4 small-angle generator (2/3) j (j+1) (max abs error {worst:.2e})", worst < 1e-4)

print("ALL PASS" if ok else "SOME FAIL")
raise SystemExit(0 if ok else 1)
