# Referee I: Theorem 1 (D = 2) tested on the exact 2D Ising torus (anisotropic couplings, all sides >= 1).
# Z(m,n) with ONE term per site and direction (also for sides 1, 2), normalised uniform measure.
# Two independent evaluations: brute-force transfer matrix (small m) and Kaufman's formula.
import math, itertools, random

def brute(m, n, K1, K2):
    # side m in direction 1 (coupling K1 inside the row), side n in direction 2 (coupling K2 between rows)
    S = list(itertools.product((-1, 1), repeat=m))
    N = len(S)
    row = [math.exp(K1 * sum(s[i] * s[(i + 1) % m] for i in range(m))) for s in S]
    T = [[row[a] * math.exp(K2 * sum(x * y for x, y in zip(S[a], S[b]))) / N for b in range(N)] for a in range(N)]
    P = [r[:] for r in T]
    for _ in range(n - 1):
        P = [[sum(P[a][c] * T[c][b] for c in range(N)) for b in range(N)] for a in range(N)]
    return math.log(sum(P[a][a] for a in range(N)))

def lse(v):
    # signed log-sum-exp; v = list of (sign, log)
    M = max(l for s, l in v if s != 0)
    return M + math.log(sum(s * math.exp(l - M) for s, l in v if s != 0))

def kaufman(m, n, K1, K2):
    # rows of length m, coupling K1 along the row, K2 between rows; n rows
    # V = (2 sinh 2K2)^{m/2} exp(K2* sum sx) exp(K1 sum sz sz); cosh g = cosh 2K1 cosh 2K2* - sinh 2K1 sinh 2K2* cos k
    Ks = -0.5 * math.log(math.tanh(K2))
    def gam(k):
        c = math.cosh(2 * K1) * math.cosh(2 * Ks) - math.sinh(2 * K1) * math.sinh(2 * Ks) * math.cos(k)
        return math.acosh(max(c, 1.0))
    g_even = [gam(math.pi * (2 * r) / m) for r in range(m)]       # periodic momenta
    g_odd = [gam(math.pi * (2 * r + 1) / m) for r in range(m)]
    # the zero mode has a signed energy 2 K1* ... : gamma_0 = 2 (Ks - K1) up to sign
    g0 = 2 * (Ks - K1)
    g_even[0] = g0
    def lc(x): return abs(x) + math.log1p(math.exp(-2 * abs(x)))            # log 2cosh
    def ls(x):
        a = abs(x)
        if a == 0: return (0, 0.0)
        return (1 if x > 0 else -1, a + math.log(-math.expm1(-2 * a)))
    t = []
    t.append((1, sum(lc(n * g / 2) for g in g_odd)))
    sg = 1; L = 0.0
    for g in g_odd:
        s, l = ls(n * g / 2); sg *= s; L += l
    t.append((sg, L))
    t.append((1, sum(lc(n * g / 2) for g in g_even)))
    sg = 1; L = 0.0
    for g in g_even:
        s, l = ls(n * g / 2); sg *= s; L += l
    t.append((-sg, L))   # sign fixed by comparison with brute force below
    return 0.5 * m * n * math.log(2 * math.sinh(2 * K2)) + lse(t) - math.log(2) - m * n * math.log(2)

print("Kaufman versus brute force")
worst = 0
for (K1, K2) in [(0.2, 0.3), (0.35, 0.35), (0.1, 0.7), (0.6, 0.05), (0.5, 0.5)]:
    for m in range(1, 5):
        for n in range(1, 6):
            a = brute(m, n, K1, K2); b = kaufman(m, n, K1, K2)
            worst = max(worst, abs(a - b))
print("  max |difference| =", worst)

def run(K1, K2, amax=14):
    cache = {}
    def F(b):
        if b not in cache: cache[b] = kaufman(b[0], b[1], K1, K2)
        return cache[b]
    def Phi(b): return 4 * F(b) - F((2 * b[0], 2 * b[1]))
    good = [(a1, a2) for a1 in range(1, amax) for a2 in range(1, amax) if Phi((a1, a2)) <= 1 / 50]
    if not good:
        print("K", K1, K2, "no good box up to", amax - 1, " min Phi", min(Phi((a, b)) for a in range(1, amax) for b in range(1, amax)))
        return
    # reference f from a huge torus
    big = (160, 160)
    f = F(big) / (big[0] * big[1])
    viol = dict(phi=0, Eneg=0, Eup=0, s=0, lem=0)
    minE = 1e9; ratio = 0; ratios = 0
    for a in good:
        th = 13 * Phi(a)
        for k in range(0, 4):
            p = Phi((2 ** k * a[0], 2 ** k * a[1]))
            if p > th ** (2 ** k) / 13 * (1 + 1e-9) + 1e-9: viol['phi'] += 1
        for k in range(0, 3):
            for b1 in range(2 ** k * a[0], 2 ** (k + 1) * a[0] + 1):
                for b2 in range(2 ** k * a[1], 2 ** (k + 1) * a[1] + 1):
                    if b1 > 60 or b2 > 60: continue
                    E = F((b1, b2)) - f * b1 * b2
                    bound = (4 / 3) / 13 * th ** (2 ** k)
                    ratio = max(ratio, E / bound if bound > 1e-9 else 0)
                    if E > bound + 1e-9: viol['Eup'] += 1
        # Lemma 1.3, elongated boxes included
        x = Phi(a); Q1 = 2 * x + 2 * (math.exp(x) - 1) ** 2
        for i in (0, 1):
            c = [2 * a[0], 2 * a[1]]; c[i] = a[i]; c[1 - i] = 4 * a[1 - i]
            ci = c[:]; ci[i] *= 2
            if 2 * F(tuple(c)) - F(tuple(ci)) > Q1 + 1e-9: viol['lem'] += 1
    for b1 in range(1, 40):
        for b2 in range(1, 40):
            E = F((b1, b2)) - f * b1 * b2
            minE = min(minE, E)
            if E < -1e-7: viol['Eneg'] += 1
    print("K", K1, K2, " good boxes:", len(good), " smallest areas:", sorted(good, key=lambda a: a[0] * a[1])[:4],
          " violations:", viol, " min E over 1..39:", "%.2e" % minE, " max E/bound:", "%.3f" % ratio)

for K in [(0.10, 0.10), (0.20, 0.20), (0.30, 0.30), (0.36, 0.36), (0.05, 0.9), (0.02, 1.2), (0.6, 0.12), (0.43, 0.43), (0.46, 0.46), (0.8, 0.8)]:
    run(*K)
