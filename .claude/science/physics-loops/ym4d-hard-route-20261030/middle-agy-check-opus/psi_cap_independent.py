"""Independent exact bounds on agy's Psi_1(beta, s) (Theorem 3.1, eq. 3.1).
Route differs from agy (no Riemann bins): incomplete-gamma series in closed
form, with sqrt(1-u/2) bounded by polynomials:
  (1-w)(1+w/2) <= sqrt(1-w) <= 1 - w/2,   w = u/2 in [0,1].
  int_0^C e^{-lam u} u^{1/2+m} du = C^{3/2+m} A_m(lam C),
  A_m(x) = sum_k (-x)^k / (k! (k+3/2+m))   (alternating; bracketed exactly).
Numerator N <= sqrt2 u_s^{3/2} [A_0(x_s) - (u_s/4) A_1(x_s)].
Denominator D >= sqrt2 C^{3/2} [A_0(x_c) - (C/4) A_1(x_c) - (C^2/8) A_2(x_c)],
with C = u_s t^2 (t rational), x = lam*C, lam = 6 beta. The sqrt2 and
u_s^{3/2} cancel exactly: Psi <= num / (t^3 den). Fractions only."""
from fractions import Fraction as F
import sys

def A_bounds(m, x):
    """Return (lo, hi) for A_m(x), x >= 0 rational, by alternating partial sums."""
    a = F(3, 2) + m
    s = F(0)
    term = F(1)               # x^k / k!
    k = 0
    lo = hi = None
    while True:
        t = term / (k + a)
        s_new = s + (t if k % 2 == 0 else -t)
        # magnitude of next term
        nxt = term * x / (k + 1) / (k + 1 + a)
        if k > x + 2 and nxt < t and nxt < F(1, 10**40):   # decreasing and tiny
            # partial sums bracket the limit
            lo, hi = (s_new - nxt, s_new) if k % 2 == 0 else (s_new, s_new + nxt)
            return lo, hi
        s = s_new
        term = term * x / (k + 1)
        k += 1

def psi_upper(beta, s, t):
    lam = 6 * F(beta)
    us = F(s) ** 2 / 2
    C = us * F(t) ** 2
    assert C <= 2
    xs, xc = lam * us, lam * C
    a0s = A_bounds(0, xs); a1s = A_bounds(1, xs)
    a0c = A_bounds(0, xc); a1c = A_bounds(1, xc); a2c = A_bounds(2, xc)
    num = a0s[1] - (us / 4) * a1s[0]
    den = a0c[0] - (C / 4) * a1c[1] - (C * C / 8) * a2c[1]
    assert num > 0 and den > 0
    return num / (F(t) ** 3 * den)

def psi_lower(beta, s, t):
    """Lower bound on Psi (for float guidance of the threshold): swap the roles."""
    lam = 6 * F(beta)
    us = F(s) ** 2 / 2
    xs = lam * us
    a0s = A_bounds(0, xs); a1s = A_bounds(1, xs); a2s = A_bounds(2, xs)
    num = a0s[0] - (us / 4) * a1s[1] - (us * us / 8) * a2s[1]
    # D <= sqrt2 * Gamma(3/2) lam^{-3/2}: use full upper integral bound with t s.t. C=2? too big;
    # instead D <= sqrt2 int_0^inf e^{-lam u} sqrt(u) du = sqrt2 Gamma(3/2) lam^{-3/2}.
    return num, xs   # caller handles Gamma(3/2) in floats (guide only)

if __name__ == "__main__":
    cases = [  # (s, beta_max, t, agy's printed lower bound on 1 - Psi^14)
        (F(1, 64), 5000, F(4), "0.528749"),
        (F(1, 40), 2000, F(4), "0.498860"),
        (F(1, 16), 500, F(3), "0.084989"),
        (F(1, 4), 30, F(3), "0.105011"),
    ]
    for s, b, t, agy in cases:
        P = psi_upper(b, s, t)
        low14 = 1 - P ** 14
        print(f"s={s}, beta={b}: Psi_1 <= {float(P):.8f}; 1-Psi^14 >= {float(low14):.6f} "
              f"(agy {agy}); > 1/64: {low14 > F(1,64)}; 1-Psi > 1/256: {1-P > F(1,256)}")
