"""ym4d-annealed-fable/theta.py  (FINISH row 2135).  Run: python3 -I theta.py
Certified rational brackets of Theta_k(beta, f) from the integer histograms of pairs.c.
Theta_k = r^k * sum_g sqrt(4 * sum_d H_g[d] u^d),  r = I_2(beta)/I_1(beta),  u = I_2(6 beta)/I_1(6 beta).
Integers and fractions only."""
import sys, os, glob
from fractions import Fraction as Q
from math import isqrt, comb
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
DIG = 10**15

def ratio_bracket(a, depth=80):
    """I_2(a)/I_1(a) from R_i = a/(2i+2+a R_{i+1}), R_i = I_{i+1}/I_i, 0 < R_depth < a/(2 depth+2)."""
    lo, hi = Q(0), a / (2*depth + 2)
    for i in range(depth - 1, 0, -1):
        lo, hi = a / (2*i + 2 + a*hi), a / (2*i + 2 + a*lo)
    assert lo <= hi
    return lo, hi
def up(x):   return Q(-((-x.numerator*DIG)//x.denominator), DIG)
def dn(x):   return Q((x.numerator*DIG)//x.denominator, DIG)
def sqrt_up(x, s=10**9):  return Q(isqrt((x.numerator*s*s)//x.denominator) + 1, s)
def sqrt_dn(x, s=10**9):  return Q(isqrt((x.numerator*s*s)//x.denominator), s)

# ---- normalisations
def M(n):                      # Haar moment of x = tr/2 on SU(2) = S^3
    return Q(0) if n % 2 else Q(comb(n, n//2), 4**(n//2) * (n//2 + 1))
assert M(2) == Q(1, 4) and M(10) == Q(21, 512)
def series_mean(a, N=140):     # E[x e^{ax}]/E[e^{ax}] by the moment series (positive terms, truncated)
    num = den = Q(0); t = Q(1)
    for n in range(N):
        num += t*M(n+1); den += t*M(n); t = t*a/(n+1)
    return num/den
for a in (Q(1), Q(6), Q(21, 5)):
    lo, hi = ratio_bracket(a); s = series_mean(a)
    assert hi - lo < Q(1, 10**25) and abs(s - lo) < Q(1, 10**20), (a, float(lo), float(s))
rlo, rhi = ratio_bracket(Q(1))
print("normalisations: M2 = 1/4, M10 = 21/512; one-link mean = I_2/I_1 agrees with the S^3 moment series at a = 1, 21/5, 6")
print("r_1(1) in [%.15f, %.15f]; cube 4 r_1^6 = %.6e; u(6) = %.12f" % (float(rlo), float(rhi), float(4*rlo**6), float(ratio_bracket(Q(6))[0])))

def load(k, fs):
    fn = os.path.join(HERE, "h_%d_%d.txt" % (k, fs))
    if not os.path.exists(fn): return None
    rows = []
    for line in open(fn):
        t = line.split(); N = int(t[1]); Z = int(t[2]); H = [int(x) for x in t[3:]]
        assert len(H) == 2*k + 1 and sum(H) == N*N and Z <= H[0]
        rows.append((N, Z, H))
    assert sum(r[0] for r in rows) == 5**k
    return rows

def theta(rows, k, beta):
    """Certified bracket.  r, u are rounded outward to 12 digits; all sums are integers."""
    P = 10**12; D = 2*k
    rl, rh = ratio_bracket(beta); ul, uh = ratio_bracket(6*beta)
    UL = (ul.numerator*P)//ul.denominator; UH = -((-uh.numerator*P)//uh.denominator)
    rl = Q((rl.numerator*P)//rl.denominator, P); rh = Q(-((-rh.numerator*P)//rh.denominator), P)
    wu = [UH**d * P**(D-d) for d in range(D+1)]; wl = [UL**d * P**(D-d) for d in range(D+1)]
    den = P**D; S = 10**8
    hi = lo = haar = 0
    for N, Z, H in rows:
        xu = 4*sum(h*w for h, w in zip(H, wu) if h); xl = 4*sum(h*w for h, w in zip(H, wl) if h)
        hi += isqrt((xu*S*S)//den) + 1; lo += isqrt((xl*S*S)//den); haar += isqrt(4*Z*S*S) + 1
    return Q(lo, S)*rl**k, Q(hi, S)*rh**k, Q(haar, S)*rh**k, Q(12, 5)*(5*rl*Q(UL, P))**k

if __name__ == "__main__":
    data = {}
    for k in range(4, int(sys.argv[1]) + 1 if len(sys.argv) > 1 else 13):
        for fs in (0, 4):
            rows = load(k, fs)
            if rows: data[(k, fs)] = rows
    ks = sorted({k for k, fs in data})
    print("Equal-mark totals (must match row 2128): ", {(k, fs): sum(r[1] for r in rows) for (k, fs), rows in sorted(data.items())})
    for beta in (Q(7, 10), Q(4, 5), Q(1)):
        print("\nbeta = %s   5 r u = %.6f" % (beta, float(5*ratio_bracket(beta)[1]*ratio_bracket(6*beta)[1])))
        print("  k class    Theta_lo     Theta_hi     Haar part(2 S_k r^k)  floor (12/5)(5ru)^k")
        for (k, fs), rows in sorted(data.items()):
            lo, hi, haar, fl = theta(rows, k, beta)
            print("  %2d %s  %.6f  %.6f   %.6f   %.6f   %s" % (k, "adj" if fs == 0 else "par", float(lo), float(hi), float(haar), float(fl),
                  "PASS" if hi < 1 else ("FAIL" if lo >= 1 else "undecided")))
    print("\nGrid j/100: smallest certified max over classes of Theta_hi over available k (need both classes at that k)")
    best = None
    for j in range(60, 111):
        beta = Q(j, 100); vals = []
        for k in ks:
            if (k, 0) in data and (k, 4) in data:
                vals.append((max(theta(data[(k, 0)], k, beta)[1], theta(data[(k, 4)], k, beta)[1]), k))
        v, k = min(vals)
        if v < 1: best = j
        if j % 5 == 0 or abs(float(v) - 1) < 0.08: print("  beta = %.2f  min_k Theta_hi = %.6f at k = %d  %s" % (j/100, float(v), k, "PASS" if v < 1 else "no pass"))
    print("largest passing grid beta:", best, "/ 100")
