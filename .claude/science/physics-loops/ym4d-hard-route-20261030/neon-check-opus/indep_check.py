# Independent exact check of decisive inequalities in library/gap-band-mid-neon.md.
# Written by the checker (Claude Opus 5.5). Stdlib only. Run: python3 -I indep_check.py
# All proof comparisons use Fraction with proved enclosures; floats only for printing.
from fractions import Fraction as Fr
import math

# ---------- proved enclosures ----------
def atan_inv(m, N):
    # alternating series for atan(1/m); partial sums bracket the value
    s = Fr(0); p = Fr(1, m); out = []
    for k in range(N + 1):
        t = p / (2 * k + 1)
        s = s + t if k % 2 == 0 else s - t
        out.append(s); p /= m * m
    a, b = out[-2], out[-1]
    return (min(a, b), max(a, b))

def pi_enc():
    a = atan_inv(5, 30); b = atan_inv(239, 30)
    return (16 * a[0] - 4 * b[1], 16 * a[1] - 4 * b[0])

def besselI(n, x, N=40):
    # positive series sum_k (x/2)^(n+2k)/(k!(n+k)!), tail bounded by geometric series
    h2 = (x / 2) ** 2; t = (x / 2) ** n / math.factorial(n); s = Fr(0)
    for k in range(N):
        s += t; t = t * h2 / ((k + 1) * (n + k + 1))
    r = h2 / ((N + 1) * (n + N + 1)); assert r < 1
    return (s, s + t / (1 - r))

def exp_enc(x, N=60):
    assert x >= 0
    s = Fr(0); t = Fr(1)
    for k in range(N):
        s += t; t = t * x / (k + 1)
    r = x / (N + 1); assert r < 1
    return (s, s + t / (1 - r))

PI = pi_enc()
assert PI[0] < Fr(314159266, 10**8) and PI[1] > Fr(314159265, 10**8)

rho = Fr(117, 100); eta4 = Fr(113, 100)
B1 = rho * eta4 ** 4
print("B1 = rho*eta4^4 =", float(B1))

# ---------- F8: constant for the ABSOLUTE integrand ----------
# For f >= 0 the convolution operator T_f satisfies ||T_f||_{3/2->3} >= ||T_f 1||_3 / ||1||_{3/2} = ||f||_1.
# So any transfer bound of the Prop 3.3 form for |g_h| has per-plaquette factor
#   W_abs >= sqrt(||g_h||_1 * ||g_h||_4^{2/3} ||g_h||_12^{1/3}).
# Lower bound: |sinh y| >= |y|, so ||g_h||_p >= (beta/c0)||x||_p and (beta/c0)/u_{1/2} = beta^2/(2 I_2).
# Moments of x = cos(theta) under Haar on SU(2): E|x| = 4/(3 pi), E x^4 = 1/8, E x^12 = 33/1024.
assert Fr(math.comb(12, 6), 7 * 4 ** 6) == Fr(33, 1024)
def W_abs_lower_sq_check(beta):
    I2 = besselI(2, beta)
    a = beta ** 2 / (2 * I2[1])          # lower bound of beta^2/(2 I_2)
    A = a * a * Fr(4, 3) / PI[1]         # lower bound of (beta/c0/u)^2 * E|x|
    # (W_abs/u)^2 >= A * (1/8)^{1/6} * (33/1024)^{1/36}.  Claim: this exceeds B1^2.
    # Equivalent: (B1^2/A)^36 < (1/8)^6 * 33/1024.
    lhs = (B1 * B1 / A) ** 36; rhs = Fr(1, 8) ** 6 * Fr(33, 1024)
    ok = lhs < rhs
    approx = math.sqrt(float(A) * (1 / 8) ** (1 / 6) * (33 / 1024) ** (1 / 36))
    return ok, approx

for beta in (Fr(1, 100), Fr(1, 4), Fr(1, 2), Fr(253, 500), Fr(13, 25)):
    ok, ap = W_abs_lower_sq_check(beta)
    print(f"beta={float(beta):.3f}: W_abs/u >= {ap:.4f} (GUIDE value); exact claim W_abs/u > B1={float(B1):.4f}: {ok}")
    assert ok

# Signed constant of the note, for comparison (GUIDE): K_h/u -> 4(8/(15pi))^{2/3}
Kh0 = 4 * (8 / (15 * math.pi)) ** (2 / 3)
Mh0 = 4 * (1 / 8) ** (1 / 6) * (33 / 1024) ** (1 / 36)
print(f"GUIDE beta->0: signed K_h/u={Kh0:.4f}, M_h/u={Mh0:.4f}, sqrt(K M)={math.sqrt(Kh0*Mh0):.4f}; "
      f"abs ||g_h||_1/u={16/(3*math.pi):.4f}, sqrt={math.sqrt(16/(3*math.pi)*Mh0):.4f}")

# Integer sector: E|chi_1| = 3 sqrt(3)/(2 pi) (exact integral), versus signed K_i/u_1 -> 3^{1/3}.
print(f"GUIDE integer sector: ||g_i||_1/u_1 -> 3*E|chi_1| = {3*3*math.sqrt(3)/(2*math.pi):.4f} vs signed 3^(1/3)={3**(1/3):.4f}")

# ---------- exact two-sided enclosure of ||g_h||_1 / u at beta = 253/500 (for the record) ----------
def gh1_over_u(beta, N=30):
    # E|sinh(beta x)| = (4/pi) sum_k beta^{2k+1}/(2k+1)! * k! 2^k / (3*5*...*(2k+3))
    s = Fr(0)
    def term(k):
        odd = 1
        for i in range(1, k + 2): odd *= (2 * i + 1)
        return beta ** (2 * k + 1) / math.factorial(2 * k + 1) * Fr(math.factorial(k) * 2 ** k, odd)
    for k in range(N):
        s += term(k)
    # term(k+1)/term(k) = beta^2/((2k+3)(2k+5)) <= beta^2/15 < 1, so the tail is geometric
    r = beta ** 2 / 15; assert r < 1
    tail = term(N) / (1 - r)
    I2 = besselI(2, beta)
    lo = beta * (Fr(4) * s / PI[1]) / (2 * I2[1])
    hi = beta * (Fr(4) * (s + tail) / PI[0]) / (2 * I2[0])
    return lo, hi
lo, hi = gh1_over_u(Fr(253, 500))
print(f"||g_h||_1/u at 253/500 in [{float(lo):.6f}, {float(hi):.6f}]")

# ---------- FP margin ----------
e = exp_enc(Fr(47, 2000))
assert e[0] - 1 > Fr(237783, 10**7) and e[1] - 1 < Fr(24, 1000)
assert Fr(236659, 10**7) < e[0] - 1
print("FP: 0.0236659 < e^{47/2000}-1 in", float(e[0] - 1), float(e[1] - 1), "< 0.024")

# ---------- seed arithmetic (Cor 6.2), conditional on Theorem B ----------
def Phi_hi(n):
    return 32 * Fr(n) ** 3 * (e[1] - 1) / exp_enc(Fr(3 * n, 250), N=400)[0]
P3072 = Phi_hi(3072); P4096 = Phi_hi(4096)
assert P3072 < Fr(22, 10**7) and P3072 < Fr(19, 10**5)
s3072 = exp_enc(P3072)[1] - 1
assert 5041 * s3072 < 1
# gap log(1/(5041 s))/3072 >= 1/700  <=>  5041 s * e^{3072/700} <= 1
assert 5041 * s3072 * exp_enc(Fr(3072, 700), N=200)[1] <= 1
s4096 = exp_enc(P4096)[1] - 1
assert 5041 * s4096 * exp_enc(Fr(4096, 260), N=300)[1] <= 1
print(f"Phi(3072) <= {float(P3072):.4e}; Phi(4096) <= {float(P4096):.4e}; S3' gaps 1/700 (L>=6144), 1/260 (L>=8192) follow")
# Cor 6.3 rate 8*delta
assert 8 * Fr(3, 2000) == Fr(3, 250)
# Cor 6.4 purity at u = 4096: D <= (512u)^3 (e^{l1}-1) e^{-3u/250}; purity >= e^{-2D}
u = 4096
D = Fr(512 * u) ** 3 * (e[1] - 1) / exp_enc(Fr(3 * u, 250), N=500)[0]
assert 2 * D < Fr(1, 1000)
print(f"purity bound at u=4096: D <= {float(D):.3e}, purity >= 1-2D > 0.999 (conditional on Thm B)")
print("ALL INDEPENDENT CHECKS DONE")
