"""Check the bookkeeping of the one-energy criterion (floating point, no proof step).

Recursion to be closed (n >= 0), with lam_n = L 4^n and E_n = (e/2)(1+2^-n):
    g_n     <= C1 lam_n^3 ( t_n^2 + C2 (lam_n 2^(-n-2))^(-N) )
    t_{n+1} <= K s^3 + C3 g_n / s          for every 0 < s <= 1
Choice s = g_n^(1/4) gives t_{n+1} <= (K+C3) g_n^(3/4).
Claim: with t_n <= c L^(-9/2) 2^(-9n) at n = 0 the bound propagates for all n,
once c is small (from K, C1, C3) and then L is large (from C2, N >= 18).
"""
import math


def low_transfer_exponent(a):
    """t' <= s^a + t^2/s  =>  t' <= const * t^(2a/(1+a))."""
    return 2 * a / (1 + a)


def run(K, C1, C2, C3, N, steps=60):
    # c from C4 * c^(1/2) <= 2^-10 with C4 = (K+C3) * C1^(3/4)
    C4 = (K + C3) * C1 ** 0.75
    c = min(1.0, 2.0 ** -20 / C4 ** 2)
    # find the least power of two L for which the induction closes for all n
    for k in range(2, 400):
        L = 2.0 ** k
        ok, gmax = True, 0.0
        for n in range(steps):
            logt = math.log2(c) - 4.5 * k - 9 * n                    # log2 t_n at the bound
            loglam = k + 2 * n
            a = math.log2(C1) + 3 * loglam + 2 * logt                 # log2 of first part of g_n
            b = math.log2(C1) + 3 * loglam + math.log2(C2) - N * (loglam - n - 2)
            m = max(a, b)
            logg = m + math.log2(2 ** (a - m) + 2 ** (b - m))
            gmax = max(gmax, logg)
            lognext = math.log2(K + C3) + 0.75 * logg
            target = math.log2(c) - 4.5 * k - 9 * (n + 1)
            if logg > 0 or lognext > target + 1e-9:
                ok = False
                break
        if ok:
            return c, k, 2 ** (math.log2(c) - 4.5 * k), gmax
    return None


print("exponent 2a/(1+a):", {a: round(low_transfer_exponent(a), 4) for a in (1, 1.5, 3, 4)})
for pars in [(1, 1, 1, 1, 18), (10, 100, 1e3, 10, 18), (10, 1e4, 1e8, 1e3, 20), (1e3, 1e6, 1e20, 1e4, 30)]:
    r = run(*pars)
    print("K,C1,C2,C3,N =", pars, "->", None if r is None else
          "closes: c=%.2e, L=2^%d, eps0=%.2e, max log2 g=%.1f" % r)
