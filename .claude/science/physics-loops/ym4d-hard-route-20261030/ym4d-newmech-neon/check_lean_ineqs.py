#!/usr/bin/env python3
"""Verify every exact integer inequality that goes into NeutralMechCert.lean."""
from fractions import Fraction
import math

# 1. Immersed factorial bases & power steps
assert 625 <= 16 * 400
assert 390625 <= 192 * (400 ** 2)
assert 478515625 <= 5184 * (400 ** 3)
assert (6 ** 6) * (25 ** 3) < (3 ** 3) * (400 ** 3)

# (1011/1000)^1000 > 40000 via three 10th-power steps:
# Step 1: (1011/1000)^10 > 111/100
assert (1011 ** 10) * 100 > 111 * (1000 ** 10)
# Step 2: (111/100)^10 > 28/10
assert (111 ** 10) * 10 > 28 * (100 ** 10)
# Step 3: (28/10)^10 > 40000? Check! 2.8^10 = 29619.67 -> TOO SMALL! Use 29/10?
# Wait: 1.11^10 = 2.83942 -> use 283/100! 2.83^10 = 33000 -> STILL < 40000 because 1.011^10 = 1.1156!
# Use 1115/1000 = 223/200!
assert (1011 ** 10) * 200 > 223 * (1000 ** 10)
# (223/200)^10 = 2.968 -> > 296/100 = 74/25!
assert (223 ** 10) * 25 > 74 * (200 ** 10)
# (74/25)^10 = 51799 > 40000!
assert (74 ** 10) > 40000 * (25 ** 10)

# (3/4)^40 < 1/90000
assert (3 ** 40) * 90000 < (4 ** 40)
# rho_imm < 3/4 at x = 29/200 (hence also at x = 7/50 < 29/200):
# 5 * (29/200) * (100/99) * (1011/1000) < 3/4
assert 5 * 29 * 100 * 1011 * 4 < 3 * 200 * 99 * 1000

# 2. KP certificates at beta = 1/2 (x = 7/50, a = 1/100, b = 1/200)
# S_emb(7/50) = 12 * (4*(7/50)^6 + 60*(7/50)^10 + 80*(7/50)^12 + 1092*(7/50)^14 + (1/5)*(7/10)^16)
# Bound each term cleanly with denominator 100000:
x1 = Fraction(7, 50)
t6 = 48 * (x1 ** 6)
t10 = 720 * (x1 ** 10)
t12 = 960 * (x1 ** 12)
t14 = 13104 * (x1 ** 14)
t16 = Fraction(12, 5) * ((5 * x1) ** 16)
print("beta=1/2 terms * 10^5:", [float(t * 100000) for t in [t6, t10, t12, t14, t16]])
# Bounds in units of 1/100000:
# t6 < 37, t10 < 1, t12 < 1, t14 < 1, t16 < 800, S_imm < 4 -> sum = 844 < 1000 (a = 1/100)!
assert t6 * 100000 < 37
assert t10 * 100000 < 1
assert t12 * 100000 < 1
assert t14 * 100000 < 1
assert t16 * 100000 < 800
# S_imm <= 3*(3/4)^40 < 3/90000 = 1/30000 < 4/100000!
assert 37 + 1 + 1 + 1 + 800 + 4 < 1000
# r1(1/2) < 193/1560 < (7/50) * (1 - 4/100 - 2/200) = (7/50)*(19/20) = 133/1000
assert 193 * 1000 < 133 * 1560
# Conditional Theorem S seed at beta = 1/2, h = 3200: 128 * 3200^4 * (1/100) * 10084 < 2^64
assert 128 * (3200 ** 4) * 10084 < 100 * (2 ** 64)

# 3. KP certificates at beta = 11/20 (x = 29/200, a = 3/200, b = 1/1000)
x2 = Fraction(29, 200)
u6 = 48 * (x2 ** 6)
u10 = 720 * (x2 ** 10)
u12 = 960 * (x2 ** 12)
u14 = 13104 * (x2 ** 14)
u16 = Fraction(12, 5) * ((5 * x2) ** 16)
print("beta=11/20 terms * 10^5:", [float(t * 100000) for t in [u6, u10, u12, u14, u16]])
# Bounds in units of 1/100000:
# u6 < 45, u10 < 1, u12 < 1, u14 < 1, u16 < 1400, S_imm < 4 -> sum = 1452 < 1500 (a = 3/200)!
assert u6 * 100000 < 45
assert u10 * 100000 < 1
assert u12 * 100000 < 1
assert u14 * 100000 < 1
assert u16 * 100000 < 1400
assert 45 + 1 + 1 + 1 + 1400 + 4 < 1500
# r1(11/20) < 212531/1565040 < (29/200) * (1 - 12/200 - 2/1000) = (29/200)*(469/500) = 13601/100000
assert 212531 * 100000 < 13601 * 1565040
# Conditional Theorem S seed at beta = 11/20, h = 18000: 128 * 18000^4 * (3/200) * 10084 < 2^72
assert 128 * (18000 ** 4) * 3 * 10084 < 200 * (2 ** 72)

# 4. Falsifier kills!
# C2 (REP-SWAP):
# c0(1/2) = sum_{k>=0} (1/16)^k / (k!(k+1)!)
#   k=0: 1, k=1: 1/32, k=2: 1/3072, k=3: 1/589824 -> c0(1/2) in (10315/10000, 10316/10000)
c0_half_lo = Fraction(1) + Fraction(1, 32) + Fraction(1, 3072)
c0_half_hi = c0_half_lo + Fraction(1, 500000)
assert c0_half_lo > Fraction(10315, 10000)
assert c0_half_hi < Fraction(10316, 10000)
# c0(1) = sum_{k>=0} (1/4)^k / (k!(k+1)!)
#   k=0: 1, k=1: 1/8, k=2: 1/192, k=3: 1/9216 -> c0(1) > 1 + 1/8 + 1/192 = 217/192 > 113/100!
assert 217 * 100 > 113 * 192
# sum_{k>=0} d_k^2 r_k(1/2)^4 < 1 + 4*(124/1000)^4 + 1/10000 < 10011/10000!
assert 4 * (124 ** 4) * 10000 < 10 * (1000 ** 4)
# Check E[D^2]/Z^4 > 2 * (113/100 / (10316/10000)^2)^2 - 2 * 10011/10000 > 253/1000!
# Exact rational check:
lhs_c2 = 2 * (Fraction(113, 100) / (Fraction(10316, 10000) ** 2)) ** 2 - 2 * Fraction(10011, 10000)
print("C2 ed2_lo =", float(lhs_c2))
assert lhs_c2 > Fraction(252, 1000)
# M <= (59/25) / (10315/10000)^2 < 222/100
assert Fraction(59, 25) / (Fraction(10315, 10000) ** 2) < Fraction(222, 100)
# E[omega_p] >= (252/2000) / (222/100) = 126 / 2220 > 1/19!
assert 126 * 19 > 2220

# C3 (SCHUR-LOOP): exact alternating series for S_1(-3/2), S_2(-3/2), S_0(-3/2), S_1(-3), S_2(-3)
# S_n(-u) = sum_{j>=0} (-u)^j / (j! (j+n)!)
def alt_sum(n, u, K):
    s = Fraction(0)
    for j in range(K + 1):
        s += ((-u) ** j) / Fraction(math.factorial(j) * math.factorial(j + n))
    return s

# For S_1(-3/2): even K=6 is UPPER bound, odd K=5 is LOWER bound!
s1_hi = alt_sum(1, Fraction(3, 2), 6)
s1_lo = alt_sum(1, Fraction(3, 2), 5)
s2_lo = alt_sum(2, Fraction(3, 2), 5)
print("S_1(-3/2) K=5,6:", s1_lo, s1_hi, "| S_2(-3/2) K=5:", s2_lo)
assert Fraction(3, 2) * s2_lo > s1_hi  # PROVES M_gen(1/2) > 1!!
# Clean rational brackets: S_1(-3/2) < 416/1000, S_2(-3/2) > 292/1000 -> (3/2)*292 = 438 > 416!
assert s1_hi < Fraction(416, 1000)
assert s2_lo > Fraction(292, 1000)
assert 3 * 292 > 2 * 416

# 4D U(1): S_0(-3/2) with even K=6 is UPPER bound < 0!
s0_hi = alt_sum(0, Fraction(3, 2), 6)
print("S_0(-3/2) K=6:", s0_hi, float(s0_hi))
assert s0_hi < 0

# 5D SU(2): S_1(-3) with even K=8 (upper), S_2(-3) with odd K=7 (lower):
s1_5d_hi = alt_sum(1, Fraction(3), 8)
s2_5d_lo = alt_sum(2, Fraction(3), 7)
print("5D S_1(-3) K=8:", float(s1_5d_hi), "S_2(-3) K=7:", float(s2_5d_lo), "ratio 2*s2/s1:", float(2*s2_5d_lo/s1_5d_hi))
assert 2 * s2_5d_lo > 3 * s1_5d_hi  # PROVES M_gen(5D, 1/2) > 3!

# C4 (DECIM-4C):
assert 49 < 50 and 289 < 300
assert 361 * 12 > 5 * 8 * 97  # 4332 > 3880 -> alpha_link(1/2) > 1!

print("ALL LEAN INEQUALITIES PASSED 100%!")
