"""Referee A: (i) best case over m of the upper bound for eps_0 in the scheme of 3.2 (log arithmetic, any m >= 4),
(ii) example with an improvement term linear in the field, (iii) massive scalar with e/2 < M < e.  Standard library only."""
from math import pi, log2, lgamma, log, sqrt

LN2 = log(2.0)


def bound(K, m):
    N = max(18, 2 * m + 1)
    A = 36 * pi
    lc = min(0.0, 2 * (-9 - log2(K + 4) - 0.75 * log2(4 * A)))
    lS = 2 * m - log2(1 - 2.0 ** (2 * m - N))
    lC2 = 1 + 2 * log2(K) + (N - 1) + lgamma(N + 1) / LN2 + log2(A) + lS
    lL = max(0.0, (lC2 + 2 * N - log2(2 * A) - 2 * lc) / (N - 9))
    return (lc - 4.5 * lL) / log2(10)


for K in (1, 10, 100):
    best = max((bound(K, m), m) for m in range(4, 3000))
    print("K = %3d: eps_0 <= 10^%.1f at m = 4;  best case over all m >= 4: 10^%.1f (at m = %d)" % (K, bound(K, 4), best[0], best[1]))

print()
print("free massless scalar with T' = T + c (d d - g box) phi, same charges:")
print("  ||P_E T'_00(0) Omega||_one-particle part = c E^3 / (2 pi sqrt 6) = %.4f c E^3" % (1 / (2 * pi * sqrt(6))))
print("  so (EB) at s ~ E needs K >= const c/E: with one fixed K it fails for E << c although H, P and the field are unchanged")

print()
print("massive free scalar, one-particle norm of T_00(0) on [0,e], e = 1, for M close to 1 (gap M, no spectrum in (0,M)):")
q = 1 / (2 * (2 * pi) ** 3)
for M in (.5, .7, .9, .99, .999, .9999):
    kap = sqrt(1 - M * M)
    n = 4000
    h = kap / n
    a = b = d = 0.0
    for i in range(n):
        k = (i + .5) * h
        w = sqrt(k * k + M * M)
        v = 4 * pi * k * k * h
        a, b, d = a + v * w, b + v * M, d + v * M * M / w
    tr, det = a + d, max(0.0, a * d - b * b)
    print("  M = %-6g tau_e >= %.2e   (non-relativistic M kappa^3/(6 pi^2) = %.2e)" % (M, q * (tr + sqrt(max(0.0, tr * tr - 4 * det))) / 2, M * kap ** 3 / (6 * pi ** 2)))
print("  tau_e/e^4 -> 0 as M -> e, so an interval (0, theta e) can be reached only with theta < 1; the factor 2 can be any factor > 1")
