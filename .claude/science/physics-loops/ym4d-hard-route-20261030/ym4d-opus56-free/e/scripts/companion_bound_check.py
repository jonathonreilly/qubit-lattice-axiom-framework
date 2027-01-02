# Check on the 2D Ising torus (exact, Kaufman): with zeta(t,L) = log Z(t x L) and Lam(L) = log of the top eigenvalue of
# the row-to-row operator on a ring of L sites, g(t;L) = zeta(t,L) - t Lam(L); claim: g(t;L)/(L-t) does not increase in L > t.
import math, sys

def logcosh2(x):   # log(2 cosh x)
    x = abs(x)
    return x + math.log1p(math.exp(-2 * x))

def logsinh2(x):   # log(2 |sinh x|), sign returned separately
    s = 1 if x > 0 else (-1 if x < 0 else 0)
    x = abs(x)
    if x == 0:
        return -math.inf, 0
    return x + math.log(-math.expm1(-2 * x)), s

def gammas(K, L):
    Ks = -0.5 * math.log(math.tanh(K))   # dual coupling
    g = []
    for l in range(2 * L):
        if l == 0:
            g.append(2 * (Ks - K) * (-1))     # gamma_0 = 2(K - K*), sign kept (see below)
        else:
            c = math.cosh(2 * K) * math.cosh(2 * Ks) - math.sinh(2 * K) * math.sinh(2 * Ks) * math.cos(math.pi * l / L)
            g.append(math.acosh(max(c, 1.0)))
    return g

def logZ(K, t, L, g):
    # Z = 1/2 (2 sinh 2K)^{tL/2} [ prod 2cosh(t g_odd/2) + prod 2sinh(t g_odd/2) + prod 2cosh(t g_even/2) + prod 2sinh(t g_even/2) ]
    # with gamma_0 = 2(K-K*) its sign matters in the last product (minus sign in front in the disordered phase).
    a = sum(logcosh2(t * g[2 * r + 1] / 2) for r in range(L))
    b = [logsinh2(t * g[2 * r + 1] / 2) for r in range(L)]
    c = sum(logcosh2(t * g[2 * r] / 2) for r in range(L))
    d = [logsinh2(t * g[2 * r] / 2) for r in range(L)]
    terms = [(a, 1), (sum(x for x, _ in b), 1), (c, 1)]
    s = 1
    for _, q in d:
        s *= q
    if s != 0:
        terms.append((sum(x for x, _ in d), s))
    m = max(x for x, _ in terms)
    tot = sum(q * math.exp(x - m) for x, q in terms)
    return 0.5 * t * L * math.log(2 * math.sinh(2 * K)) + m + math.log(tot) - math.log(2)

def brute(K, t, L):
    import itertools
    z = 0.0
    N = t * L
    for bits in itertools.product((1, -1), repeat=N):
        e = 0
        for i in range(t):
            for j in range(L):
                s = bits[i * L + j]
                e += s * (bits[((i + 1) % t) * L + j] + bits[i * L + (j + 1) % L])
        z += math.exp(K * e)
    return math.log(z)

for K in (0.2, 0.44, 0.6):
    for (t, L) in ((3, 4), (4, 3), (3, 3)):
        print('formula against sum over states', K, t, L, '%.2e' % (logZ(K, t, L, gammas(K, L)) - brute(K, t, L)))

bad = 0; n = 0; worst = 0.0
for K in [0.1, 0.2, 0.3, 0.35, 0.4, 0.42, 0.43, 0.4406867935, 0.45, 0.47, 0.5, 0.6, 0.8]:
    G = {L: gammas(K, L) for L in range(3, 61)}
    lam = {L: 0.5 * L * math.log(2 * math.sinh(2 * K)) + 0.5 * sum(G[L][2 * r + 1] for r in range(L)) for L in G}
    for t in range(3, 40):
        prev = None
        for L in range(t + 1, 61):
            g = logZ(K, t, L, G[L]) - t * lam[L]
            v = g / (L - t)
            if prev is not None:
                n += 1
                if v > prev * (1 + 1e-9) + 1e-12:
                    bad += 1
                    worst = max(worst, v / prev - 1)
            prev = v
print('cases', n, 'violations', bad, 'worst relative excess %.2e' % worst)
