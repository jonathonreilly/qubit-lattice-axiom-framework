# Referee checks for Corollary 2T'.
# (i) heat-kernel action a_beta(U) = -(1/beta) log(p_t(U)/p_t(1)) as a function g(x), x = 2 - tr U = 4 sin^2(theta/2):
#     is it in the class A(kappa,rho) of Theorem 7 uniformly for t -> 0 ?  beta fixed by g'(0) = 1/2.
# (ii) the 'Fact' (b-t) g(t;h) <= (h-t) g(t;b), the bound g(n;w) <= 3 D(n) per long side and D/2^d <= F <= sum g, on 2d Ising tori
#      (same abstract structure: Z symmetric in the sides, T >= 0).
import math, cmath
pi = math.pi

def logratio(th, t):
    # log p_t(U)/p_t(1) with p_t ~ sum_m (th + 2 pi m)/sin th exp(-(th+2 pi m)^2/t);   normalised by its value at th = 0
    s = 0
    for m in range(-3, 4):
        if m == 0:
            continue
        s += (1 + 2 * pi * m / th) * cmath.exp(-4 * pi * m * (th + pi * m) / t)
    # value at 0 of the bracket: 1 + sum_m (1 - 8 pi^2 m^2/t) e^{-4 pi^2 m^2/t}
    z = 1 + sum((1 - 8 * pi * pi * m * m / t) * math.exp(-4 * pi * pi * m * m / t) for m in range(-3, 4) if m)
    return -th * th / t + cmath.log(th / cmath.sin(th)) + cmath.log(1 + s) - math.log(z)

def g_of_x(x, t, beta):
    th = 2 * cmath.asin(cmath.sqrt(x) / 2)
    return -logratio(th, t) / beta

print("heat kernel: beta(t) from g'(0) = 1/2, compared with 2/t - 1/3")
for t in (1.0, 0.5, 0.2, 0.05, 0.01):
    # derivative at 0 by a small complex circle
    r = 0.05
    K = 64
    raw = lambda x: -logratio(2 * cmath.asin(cmath.sqrt(x) / 2), t)
    d = sum(raw(r * cmath.exp(2j * pi * (k + 0.5) / K)) * cmath.exp(-2j * pi * (k + 0.5) / K) for k in range(K)) / K / r
    beta = 2 * d.real
    sup = {}
    for rho in (1.0, 3.0, 3.9):
        sup[rho] = max(abs(g_of_x(rho * cmath.exp(2j * pi * (k + 0.5) / 720), t, beta)) for k in range(720))
    # (a2) on the group: x/kappa <= a <= kappa
    lo, hi = 1e9, 0
    for i in range(1, 2000):
        th = i * pi / 2000
        a = -(logratio(complex(th), t)).real / beta
        x = 4 * math.sin(th / 2) ** 2
        lo = min(lo, a / x)
        hi = max(hi, a)
    print("  t=%.2f beta=%.5f (2/t-1/3=%.5f) beta*t/2=%.5f | sup|g| on |x|=1: %.4f, 3: %.4f, 3.9: %.4f | min a/x = %.4f, max a = %.4f"
          % (t, beta, 2 / t - 1 / 3, beta * t / 2, sup[1.0], sup[3.0], sup[3.9], lo, hi))

# ---- 2d Ising tori
def jacobi_vals(A):
    n = len(A)
    A = [r[:] for r in A]
    for sweep in range(60):
        off = sum(A[i][j] ** 2 for i in range(n) for j in range(i + 1, n))
        if off < 1e-22 * sum(A[i][i] ** 2 for i in range(n)):
            break
        for p in range(n - 1):
            for q in range(p + 1, n):
                x = A[p][q]
                if x == 0:
                    continue
                th = (A[q][q] - A[p][p]) / (2 * x)
                t = (1 if th >= 0 else -1) / (abs(th) + math.sqrt(th * th + 1))
                c = 1 / math.sqrt(t * t + 1)
                s = t * c
                P, Q = A[p], A[q]
                A[p] = [c * a - s * b for a, b in zip(P, Q)]
                A[q] = [s * a + c * b for a, b in zip(P, Q)]
                for r in A:
                    a, b = r[p], r[q]
                    r[p], r[q] = c * a - s * b, s * a + c * b
    return sorted((A[i][i] for i in range(n)), reverse=True)

def spectrum(h, be):      # ring of h spins, T = V^(1/2) K V^(1/2)
    n = 1 << h
    v = []
    for a in range(n):
        e = 0
        for i in range(h):
            s1 = 1 if a >> i & 1 else -1
            s2 = 1 if a >> ((i + 1) % h) & 1 else -1
            e += s1 * s2
        v.append(math.exp(0.5 * be * e))
    T = [[v[a] * v[b] * math.exp(be * (h - 2 * bin(a ^ b).count("1"))) for b in range(n)] for a in range(n)]
    return jacobi_vals(T)

for be in (0.15, 0.3, 0.44, 0.6):
    sp = {h: spectrum(h, be) for h in range(1, 8)}
    g = lambda t, h: math.log(sum((max(l, 0) / sp[h][0]) ** t for l in sp[h]))
    logZ = lambda t, h: t * math.log(sp[h][0]) + g(t, h)
    symm = max(abs(logZ(a, b) - logZ(b, a)) for a in range(1, 8) for b in range(1, 8))
    worst = min((h - t) * g(t, b) - (b - t) * g(t, h) for t in range(1, 6) for b in range(t + 1, 7) for h in range(b + 1, 8))
    D = lambda n: 4 * logZ(n, n) - logZ(2 * n, 2 * n)
    print("2d Ising beta=%.2f: |Z(a,b)-Z(b,a)| %.1e ; min of (h-t)g(t;b)-(b-t)g(t;h) = %.3e (>=0) ; n=1: g(1;2)=%.4f <= D(1)=%.4f, g(1;4)=%.4f <= 3 D(1)=%.4f ; n=2(size): D(2)/4 = ? skipped"
          % (be, symm, worst, g(1, 2), D(1), g(1, 4), 3 * D(1)) + (" ; g(2;4)=%.4f+g(2;2)=%.4f, D(3)=%.4f, g(3;6)=%.4f" % (g(2, 4), g(2, 2), D(3), g(3, 6))))
