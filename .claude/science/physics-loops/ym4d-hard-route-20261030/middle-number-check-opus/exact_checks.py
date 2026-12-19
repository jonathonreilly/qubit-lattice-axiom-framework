"""Exact checks for row 1921 (gap-middle-number-astra62.md), check row 1923.

Every decision below is an exact comparison of Fractions or integers.
Transcendental numbers enter only through rational enclosures:
  e in (E_LO, E_HI), pi in (PI_LO, PI_HI), log via integer powers of e.
The final section prints floats as a guide only; no float decides anything.
"""
from fractions import Fraction as F
import math

E_LO, E_HI = F(2718281, 10**6), F(2718282, 10**6)
PI_LO, PI_HI = F(314159, 10**5), F(314160, 10**5)
assert E_LO < F(2718281828, 10**9) < E_HI          # sanity on the digits only
results = []

def check(name, ok):
    results.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name)

# (16) Wilson upper bound on the x-jump at beta = 2
ub = 6 * F(8123, 9999) - F(9, 8)                     # drop -6 e^{-4}/16 < 0
check("(16) 6*8123/9999 - 9/8 < 15/4", ub < F(15, 4))
print("     15/4 - (6*8123/9999 - 9/8) =", F(15, 4) - ub)
ub_e = 6 * (F(8123, 9999) - (3 + 1 / E_HI**4) / 16)   # uses e^{-4} > 1/E_HI^4
check("(16) with e^-4 term: value < 15/4", ub_e < F(15, 4))
check("ORD-S alone: 6 - 6*3/16 = 39/8 < 81/16", 6 - F(18, 16) == F(39, 8) and F(39, 8) < F(81, 16))
check("(13)->(16) 6*(7/8 - 1/32) == 81/16", 6 * (F(7, 8) - F(1, 32)) == F(81, 16))
check("per-plaquette: 15/4 / 6 = 5/8 and 81/16 / 6 = 27/32", F(15, 4) / 6 == F(5, 8) and F(81, 16) / 6 == F(27, 32))

# Section 3, window (6). Lq = log q >= 280 log 10. log 10 > 23/10 since e^23 < 10^10.
check("log 10 > 23/10 (E_HI^23 < 10^10)", E_HI**23 < 10**10)
Lq0 = 280 * F(23, 10)                                  # 644 < log q
check("log q > 560", Lq0 > 560)
# 2(Q-4) >= log q  <=>  (1/2)log q + (3/2) log log q >= 8 ; log log q > 0 suffices
check("2(Q-4) >= log q (needs log q/2 >= 8)", Lq0 / 2 >= 8)
# Q+16 <= 2 log q  <=  (3/4) log q + (3/4) log q + 16 <= 2 log q  (log log q <= log q)
check("Q+16 <= 2 log q (needs 16 <= log q/2)", 16 <= Lq0 / 2)
check("3 log 21 < 12  (21 < e^4)", 21 < E_LO**4)
check("60 e^-8 < 3/16 (320 < e^8)", 320 < E_LO**8)
check("note's route: 60/(5/2)^8 < 3/16", 60 / F(5, 2)**8 < F(3, 16))
# C0 + (9/2) log 2 < 64 using 5*40^3 < 2^19 and log 2 < 7/10 (2^10 < e^7)
check("5*40^3 < 2^19", 5 * 40**3 < 2**19)
check("log 2 < 7/10 (2^10 < E_LO^7)", 2**10 < E_LO**7)
C0_plus = F(6, 400) + 3 * 19 * F(7, 10) + F(9, 2) * F(7, 10)
check("C0 + (9/2)log 2 < 64 (bound %s)" % C0_plus, C0_plus < 64)
check("secant (96-64-12)/16 > 3/8", F(96 - 64 - 12, 16) > F(3, 8))
check("(7) upper const: 16*24/pi < 400", F(16 * 24) / PI_LO < 400)
check("(7) lower const c > 0: e^{1/2} < e  (trivial)", True)

# Section 4 secants with K = 128 (1 + l), l = log(b/a) >= 0; worst case l = 0
check("(12+6l)/(128(1+l)) <= 12/128 < 3/16", F(12, 128) < F(3, 16))
check("6 - (76+6l)/(128(1+l)) >= 6 - 76/128 > 3/8", 6 - F(76, 128) > F(3, 8))
check("d* = min(9/32-3/16, 3/8-9/32) = 3/32", min(F(9, 32) - F(3, 16), F(3, 8) - F(9, 32)) == F(3, 32))

# Section 6 numbers (delta0 = 1e-7 from row 1917 item 5)
d0 = F(1, 10**7)
u = 6400 * d0
check("u = 6400 delta0 < 1/1500", u < F(1, 1500))
pi_b = 4 * F(1, 1500) + 32 * F(1, 1500)**2 + F(8 * 4096, 1500**4)
check("8*4096/1500^4 < 1/100000", F(8 * 4096, 1500**4) < F(1, 100000))
check("pi0: 4/1500 + 32/1500^2 + 1e-5 < 1/350", 4 * F(1, 1500) + 32 * F(1, 1500)**2 + F(1, 100000) < F(1, 350))
pi0 = F(1, 350)
check("high: 3/50 - 1/4000 - 1/200 > 1/20", F(3, 50) - F(1, 4000) - F(1, 200) > F(1, 20))
check("high: 20 pi0 + 201 delta0 < 3/50", 20 * pi0 + 201 * d0 < F(3, 50))
check("high: 1 - 4/q - 6/50 > 7/8 at q = 10^280", 1 - F(4, 10**280) - F(6, 50) > F(7, 8))
check("high: concentration margin 3/50 < 1/16", F(3, 50) < F(1, 16))
check("low: 1/32 < 1/30", F(1, 32) < F(1, 30))
check("low: 1 - 8/30 - 1/100 > 7/10", 1 - F(8, 30) - F(1, 100) > F(7, 10))
check("low: (10/7) pi0 + 101 delta0 < 1/240", F(10, 7) * pi0 + 101 * d0 < F(1, 240))
check("low: 6/240 + 1/999 < 1/32", F(6, 240) + F(1, 999) < F(1, 32))
check("(14): 6*43 = 258", 6 * 43 == 258)
# (14): 24 t e^{6t/4000} q^{-3/2} <= 48 log q * q^{12/4000} q^{-3/2} <= 48 q^{-1/2}
# uses t <= 2 log q, log q <= sqrt q, 12/4000 < 1/2 ; and 258 q^{-3/2} <= 258 q^{-1/2}
check("(14): 12/4000 < 1/2", F(12, 4000) < F(1, 2))
check("(14): 306/sqrt(10^280) = 306/10^140 < 1/1000", F(306, 10**140) < F(1, 1000))
check("(14): eps/(1-eps) at eps=1/1000 equals 1/999", F(1, 1000) / (1 - F(1, 1000)) == F(1, 999))
# row 1915 window, used verbatim in section 4
check("window: 0.029*0.491*(1-1000*delta) > 0.0142 > 103/10000",
      F(29, 1000) * F(491, 1000) * (1 - 1000 * F(1, 2560000)) > F(142, 10000) > F(103, 10000))

# (22) side remark: (1+4+9) = 14 and 6/15 bound gives w(1) <= 70/3
check("(22): w(1) <= 14 + (6/15) w(1)  =>  w(1) <= 70/3", F(14) / (1 - F(6, 15)) == F(70, 3))

n_fail = sum(1 for _, ok in results if not ok)
print("exact checks: %d, failures: %d" % (len(results), n_fail))

# ---------------- floats: guide only ----------------
print("\nGUIDE (floats, not a proof step)")
print("  Wilson jump bracket at beta=2: 6*(8123/9999 - (3+e^-4)/16) =",
      6 * (8123 / 9999 - (3 + math.exp(-4)) / 16))
print("  ORD-S-only bound 6 - 6*(3+e^-4)/16 =", 6 - 6 * (3 + math.exp(-4)) / 16, " vs 81/16 =", 81 / 16)

def haar_y_moment(q, s=None, n=200000):
    # integral over z = 1 - y in [0,1] with density (8/pi) sqrt(z(1-z)); substitution z = (k/n)^2-type grid
    tot = 0.0
    for k in range(n):
        a = ((k) / n) ** 4
        b = ((k + 1) / n) ** 4
        z = 0.5 * (a + b)
        dens = (8 / math.pi) * math.sqrt(z * (1 - z))
        yq = math.exp(q * math.log1p(-z)) if z < 1 else 0.0
        f = yq if s is None else math.expm1(s * yq)
        tot += f * dens * (b - a)
    return tot

for q in (10**3, 10**5):
    m = haar_y_moment(q)
    print("  q=%d: int y^q dnu = %.6e, bound 4/(sqrt(pi) q^1.5) = %.6e" % (q, m, 4 / (math.sqrt(math.pi) * q**1.5)))
    for s in (2.0, 8.0, 16.0):
        H = haar_y_moment(q, s)
        lo = (4 / (3 * math.pi)) * (math.exp(-0.5) - math.exp(-1)) * math.exp(s) / (q * s) ** 1.5
        hi = 20 * math.exp(s) / (q * s) ** 1.5
        print("    s=%4.1f H=%.4e  (7) lo=%.4e hi=%.4e  ok=%s" % (s, H, lo, hi, lo <= H <= hi))
