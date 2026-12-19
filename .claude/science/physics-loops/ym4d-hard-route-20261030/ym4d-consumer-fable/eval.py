"""ym4d-consumer-fable/eval.py  (FINISH row 2138).  Run: python3 -I eval.py N file1 [file2 ...]
Exact evaluation of A_n(beta) = (beta/2)^n sum_{d,P} count(n,d,P) u(6 beta)^d / P from the
histograms of walks.c.  Integers and fractions only; u is bracketed by the continued fraction
R_i = a/(2i+2+a R_(i+1)) (GL3/GL4, row 2136's rule: even truncation depth gives a lower bound,
odd an upper bound)."""
import sys
from fractions import Fraction as Fr
from math import factorial, isqrt
from collections import defaultdict

def ratio_bracket(a, m):
    """bounds of I_2(a)/I_1(a): truncate R_(m+1)=0 at depths m and m+1"""
    def trunc(mm):
        Rv = Fr(0)
        for i in range(mm, 0, -1):
            Rv = a / (2 * i + 2 + a * Rv)
        return Rv
    x, y = trunc(m), trunc(m + 1)
    return min(x, y), max(x, y)

# ---- normalisations
def s3_moment(k):  # E t^(2k) for a coordinate of Haar S^3
    m = Fr(1)
    for j in range(1, k + 1): m *= Fr(2 * j - 1, 2 * j + 2)
    return m
assert s3_moment(1) == Fr(1, 4) and s3_moment(5) == Fr(21, 512)
def ball_moment(n, k):  # E t^(2k) for one coordinate under nu_n (projection of S^(3+2n))
    m = Fr(1); D = 4 + 2 * n
    for j in range(1, k + 1): m *= Fr(2 * j - 1, D + 2 * j - 2)
    return m
assert ball_moment(0, 1) == Fr(1, 4) and ball_moment(1, 1) == Fr(1, 6) and ball_moment(0, 5) == Fr(21, 512)
# H_n(z) = sum_k z^k E_n[t^(2k)]/(2k)!   (one-site normaliser of nu_n in a field of square z)
def Hc(n, k): return ball_moment(n, k) / factorial(2 * k)
for k in range(12):
    assert Hc(0, k) == Fr(1, 4 ** k * factorial(k) * factorial(k + 1))
    # one-bond identity: (beta/4) H_1(beta^2) = d/dbeta H_0(beta^2)  [= r H_0], coefficient of beta^(2k+1)
    assert Fr(1, 4) * Hc(1, k) == (2 * k + 2) * Hc(0, k + 1)
lo, hi = ratio_bracket(Fr(1), 20)
assert hi - lo < Fr(1, 10 ** 20)
r1 = lo
print("normalisations pass: S^3 moments 1/4, 21/512; nu_1 second moment 1/6; one-bond identity (12 coefficients)")
print("r_1(1) = %.12f, cube 4 r_1^6 = %.6e" % (float(r1), float(4 * r1 ** 6)))

N = int(sys.argv[1])
H = defaultdict(int); saw = defaultdict(int)
for fn in sys.argv[2:]:
    for line in open(fn):
        t = line.split()
        if t[0] == "SAW": saw[int(t[1])] += int(t[2])
        else: H[(int(t[0]), int(t[1]), int(t[2]))] += int(t[3])
for n in range(1, N + 1):
    tot = sum(c for (m, d, P), c in H.items() if m == n)
    assert tot == 6 ** n, (n, tot)
    sawP = sum(c for (m, d, P), c in H.items() if m == n and P == 2 ** n)
    print("n = %2d walks 6^n ok; all sites 0..n distinct: %d; visits distinct (P = 2^n): %d" % (n, saw[n], sawP))

def A(n, beta, u):
    s = Fr(0)
    for (m, d, P), c in H.items():
        if m == n: s += Fr(c, P) * u ** d
    return s * (beta / 2) ** n
def flat(n, beta):
    return A(n, beta, Fr(1))
def rnd(x, up, D=10 ** 9):
    q = x * D
    f = q.numerator // q.denominator
    return Fr(f + (1 if up and f * q.denominator != q.numerator else 0), D)
grid = [Fr(7, 10), Fr(4, 5), Fr(9, 10)] + [Fr(j, 100) for j in range(71, 100) if j not in (80, 90)] + [Fr(1)]
res = {}
for beta in grid:
    ulo, uhi = ratio_bracket(6 * beta, 40)
    ulo, uhi = rnd(ulo, False), rnd(uhi, True)
    Alo = [None] + [A(n, beta, ulo) for n in range(1, N + 1)]
    Ahi = [None] + [A(n, beta, uhi) for n in range(1, N + 1)]
    res[beta] = (ulo, uhi, Alo, Ahi)
for beta in grid[:3] + [Fr(1)]:
    ulo, uhi, Alo, Ahi = res[beta]
    print("\nbeta = %s   u(6 beta) in [%.9f, %.9f]" % (beta, float(ulo), float(uhi)))
    print("  n   A_n (lower)    A_n (upper)    q_n^2 lower    q_n^2 upper   flat A_n (u = 1)")
    for n in range(1, N + 1):
        if n >= 3:
            qlo = Alo[n] / Ahi[n - 2]; qhi = Ahi[n] / Alo[n - 2]
            print(" %2d  %.9f  %.9f   %.6f       %.6f     %.6f" % (n, float(Alo[n]), float(Ahi[n]), float(qlo), float(qhi), float(flat(n, beta))))
        else:
            print(" %2d  %.9f  %.9f                                %.6f" % (n, float(Alo[n]), float(Ahi[n]), float(flat(n, beta))))
    dec = all(Ahi[n] < Alo[n - 1] for n in range(5, N + 1))
    print("  certified: q_N^2 upper < 1: %s;  q_N^2 lower >= 1: %s;  A_n strictly decreasing for n = 4..N (certified): %s"
          % (Ahi[N] < Alo[N - 2], Alo[N] >= Ahi[N - 2], dec))
print("\ngrid j/100: certified q_N^2 upper bound (N = %d)" % N)
for beta in sorted(res):
    ulo, uhi, Alo, Ahi = res[beta]
    print("  beta = %-6s q_N^2 <= %.6f   q_(N-1)^2 <= %.6f  q_(N-2)^2 <= %.6f" % (beta, float(Ahi[N] / Alo[N - 2]), float(Ahi[N-1] / Alo[N - 3]), float(Ahi[N-2] / Alo[N - 4])))
