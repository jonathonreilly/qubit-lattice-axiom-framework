"""Referee A: numbers behind the verdicts on Section 3 (standard library only, one process).

A. Upper bound on the eps_0 that the proof in 3.2 can deliver, from rigorous LOWER bounds on its constants.
B. Free-field value of tau_E/E^4 (one-particle sector and vacuum-to-pair sector), and its growth with species.
C. Exponent a when the window acts on the energy transfer only (Remark 3) -- numerical slope.
D. Independent check of the induction in Step 3 with the recursion saturated at every step.
E. Smallest one-particle value of tau_e/e^4 over massive scalars with mass below e/2.
"""
from math import pi, log2, factorial, sqrt, exp, log

# ---------------------------------------------------------------- A
print("A. eps_0 available in the scheme of 3.2")


def eps0_upper(K, m):
    """log2 of an upper bound for eps_0 = c L^(-9/2).

    Lower bounds used (each elementary):
      ||f||_1 >= 36 pi                 (chi = 1 on |x| <= 3, integral of alpha is 1)
      ||alpha^(N)||_1 >= 2^(N-1) N!    (pair alpha^(N) with the Chebyshev polynomial T_N/(2^(N-1) N!))
      C_1 >= sup |h(w)/w^N| >= 1       (value at w = 1)
      C_3 >= sum_nu sup |(1-ghat) k_nu/|k|^2| >= 4 * 1/2 = 2   (value at |k| = 2 along each axis)
    """
    N = max(18, 2 * m + 1)
    A = 36 * pi
    c = min(1.0, (2.0 ** -9 / ((K + 2 * 2) * (4 * A) ** 0.75)) ** 2)
    ratio = 2.0 ** (2 * m - N)
    S = 2.0 ** (2 * m) / (1 - ratio)                       # sum_j 2^(-jN) 2^(2(j+1)m)
    lC2 = 1 + 2 * log2(K) + (N - 1) + log2(factorial(N)) + log2(A) + log2(S)
    lL = (lC2 + 2 * N - log2(2 * A) - 2 * log2(c)) / (N - 9)   # smallest admissible log2 L
    return N, c, lL, log2(c) - 4.5 * lL


for K, m in [(1, 4), (1, 5), (1, 8), (10, 4), (10, 8), (100, 4), (1, 12), (1, 20)]:
    N, c, lL, le = eps0_upper(K, m)
    print("  K=%5g m=%2d N=%2d: c <= %.1e, L >= 2^%.1f = %.1e, eps_0 <= 10^%.1f" % (K, m, N, c, lL, 2 ** lL, le / log2(10)))

# ---------------------------------------------------------------- B
print("B. free massless scalar, T_00(0) with E = 1")
one = 1 / (16 * pi ** 2)
# ||P_1 T_00(0) Omega||^2 = (1/2) int int |D|^2 over w+w'<=1, D = -(ww'+k.k')/(2 sqrt(ww') (2pi)^3)
beta = factorial(3) ** 2 / factorial(8)                    # int int_{w+w'<=1} w^3 w'^3
pair = sqrt(0.5 / 4 / (2 * pi) ** 6 * (4 * pi) ** 2 * (1 + 1 / 3) * beta)
print("  one-particle norm 1/(16 pi^2) = %.5f ; vacuum-to-pair norm = %.2e" % (one, pair))


def simplex_check(n=400):
    h = 1.0 / n
    return sum((((i + .5) * h) ** 3) * (((j + .5) * h) ** 3) for i in range(n) for j in range(n - i - 1)) * h * h


print("  check of the simplex integral: exact %.4e, numerical %.4e" % (beta, simplex_check()))
for n in (1, 10, 100, 1000, 10 ** 4, 10 ** 6):
    print("  N = %7d free species: tau_1 >= max(%.5f, %.5f)" % (n, one, sqrt(n) * pair))
print("  species number at which the vacuum-to-pair term passes the one-particle term: %.0f" % ((one / pair) ** 2))

# ---------------------------------------------------------------- C
print("C. window in the energy transfer only: top eigenvalue on one-particle s-waves, E = 1")


def bump(t):
    return exp(-1 / t) if t > 0 else 0.0


def ghat(x):                                               # 1 for |x| <= 1, 0 for |x| >= 2, smooth
    x = abs(x)
    if x <= 1:
        return 1.0
    if x >= 2:
        return 0.0
    a, b = bump(2 - x), bump(x - 1)
    return a / (a + b)


def top(s, n):
    h = 1.0 / n
    w = [(i + .5) * h for i in range(n)]
    pref = 4 * pi / (2 * (2 * pi) ** 3) * h
    p = [x ** 1.5 for x in w]
    band = int(2 * s / h) + 1
    v = [1.0] * n
    lam = 0.0
    g = [ghat(d * h / s) for d in range(band + 1)]
    for _ in range(300):
        u = [0.0] * n
        for i in range(n):
            lo, hi = max(0, i - band), min(n - 1, i + band)
            u[i] = pref * p[i] * sum(g[abs(i - j)] * p[j] * v[j] for j in range(lo, hi + 1))
        nu = sqrt(sum(x * x for x in u))
        lam, v = nu / sqrt(sum(x * x for x in v)), [x / nu for x in u]
    return lam


prev = None
for s, n in [(3.0, 200), (0.2, 300), (0.1, 400), (0.05, 600), (0.025, 900), (0.0125, 1200)]:
    t = top(s, n)
    msg = "" if prev is None or prev[0] > 1 else "   local exponent a = %.3f" % (log(prev[1] / t) / log(prev[0] / s))
    print("  s = %-7g norm = %.3e  norm/s = %.4f%s" % (s, t, t / s, msg))
    prev = (s, t)
print("  (s = 3 reproduces the unfiltered value 1/(16 pi^2) = %.5f)" % one)

# ---------------------------------------------------------------- D
print("D. induction of Step 3, recursion saturated (log2 arithmetic)")


def add(a, b):
    m = max(a, b)
    return m + log2(2 ** (a - m) + 2 ** (b - m))


def induction(K, A, C2, C3, N, steps=400):
    c = min(1.0, (2.0 ** -9 / ((K + 2 * C3) * (4 * A) ** .75)) ** 2, sqrt(1 / (4 * A)))
    lL = max(0.0, (log2(C2) + 2 * N - log2(2 * A) - 2 * log2(c)) / (N - 9))
    t = log2(c) - 4.5 * lL
    worst = -1e9
    for n in range(steps):
        lam = lL + 2 * n
        g = add(1 + log2(A) + 3 * lam + 2 * t, log2(C2) + 3 * lam - N * (lL + n - 2))
        assert g <= 1e-9, ("g_n > 1", n, g)
        t = log2(K + 2 * C3) + .75 * g
        worst = max(worst, t - (log2(c) - 4.5 * lL - 9 * (n + 1)))
    return worst, t


for pars in [(1, 113.1, 1e26, 2, 18), (50, 400, 1e40, 300, 18), (1e4, 1e5, 1e60, 1e6, 25), (3, 150, 1e80, 9, 41)]:
    w, t = induction(*pars)
    print("  K,A,C2,C3,N = %s: max over 400 steps of log2(t_n / claimed bound) = %.3f, final log2 t_n = %.0f" % (pars, w, t))

# ---------------------------------------------------------------- E
print("E. one-particle norm of T_00(0) on [0,e], e = 1, mass M < 1/2 (a lower bound for tau_e)")


def massive(M, n=4000):
    kap = sqrt(1 - M * M)
    h = kap / n
    a = b = d = p = 0.0
    for i in range(n):
        k = (i + .5) * h
        w = sqrt(k * k + M * M)
        v = 4 * pi * k * k * h
        a += v * w
        b += v * M
        d += v * M * M / w
        p += v * k * k / w / 3
    q = 1 / (2 * (2 * pi) ** 3)
    tr, det = a + d, a * d - b * b
    return q * (tr + sqrt(tr * tr - 4 * det)) / 2, q * p


vals = []
for M in (0, .1, .2, .3, .4, .45, .499):
    s, p = massive(M)
    vals.append(max(s, p))
    print("  M = %.3f: s-wave %.5f, p-wave %.5f" % (M, s, p))
print("  smallest value on this list: %.5f; any valid eps_0 (for a K that these theories satisfy) is below the true infimum of tau_e" % min(vals))
