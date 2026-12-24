# Referee F.  Attempts to break Theorem FL with arrays that change with n (2D analogue, same proof).
# Building blocks: 2D Ising tori (Kaufman), determinants Z = prod(mu^2+sum(2-2cos(pi(j+1/2)/L))) (2 levels +-E_k per mode,
# gapless at mu=0), exact vacua.  Direct sums sum_i e^{s_i V} Z_i and products are again torus arrays.  The shifts s_i are
# tuned at the scale n (phase coexistence, "false vacua").  Question: is there an array with e_{m+1}(w_n) small on n x 2n whose
# e_{m+1}(w_{2n}) is NOT of the order of the square?     Standard library only.  Run: python3 -I refF_sums.py
import math, random
random.seed(4343)
def lse(xs):
    m = max(xs)
    return m if m == -math.inf else m+math.log(sum(math.exp(x-m) for x in xs))
# Every array returns top(L) = log lam_1(L) and lnN(T,L) = log(Z(T;L)/lam_1(L)^T), so that no large numbers are subtracted.
class Ising:
    def __init__(self, K):
        self.K = K; s2 = math.sinh(2*K); self.c = math.cosh(2*K)**2/s2; self.lnA = math.log(2*s2)/2
        self.g0 = 2*K+math.log(math.tanh(K)); self.gc = {}
    def g(self, L):
        if L not in self.gc:
            f = lambda k: math.acosh(max(1.0, self.c-math.cos(math.pi*k/L)))
            od = [f(2*r+1) for r in range(L)]; ev = [self.g0]+[f(2*r) for r in range(1, L)]
            self.gc[L] = (od, ev, math.fsum(od+[-abs(x) for x in ev])/2)     # last: E of the best even-momentum state >= 0
        return self.gc[L]
    def top(self, L): return L*self.lnA+math.fsum(self.g(L)[0])/2
    def parts(self, T, L):
        """log(trace/lam_1^T) of the spin-even and the spin-odd sector"""
        od, ev, dE = self.g(L)
        def two(gs):
            a = d = 0.0
            for x in gs:
                q = math.exp(-T*abs(x)); a += math.log1p(q)
                d += (math.log1p(-q)-math.log1p(q)) if q < 1 else -math.inf      # log tanh(T|x|/2)
            return a, d
        a, d = two(od); e = a+math.log1p(math.expm1(d)/2)
        a, d = two(ev)
        o = -T*dE+a+(math.log(-math.expm1(d)/2) if self.g0 < 0 else math.log1p(math.expm1(d)/2))
        return e, o
    def lnN(self, T, L): return lse(self.parts(T, L))
class Det:
    def __init__(self, mu, p=1): self.mu2 = mu*mu; self.p = p; self.ec = {}
    def E(self, L):
        if L not in self.ec:
            u = [(self.mu2+4*math.sin(math.pi*(j+.5)/(2*L))**2)/2 for j in range(L)]
            self.ec[L] = [math.log1p(x+math.sqrt(x*(x+2))) for x in u]
        return self.ec[L]
    def top(self, L): return self.p*math.fsum(self.E(L))
    def lnN(self, T, L): return self.p*math.fsum(math.log1p(math.exp(-2*T*e)) for e in self.E(L))
class Vac:
    def __init__(self, k): self.k = k
    def top(self, L): return 0.0
    def lnN(self, T, L): return math.log(self.k)
class Sum:
    def __init__(self, parts): self.parts = parts        # (s, array)
    def tops(self, L): return [s*L+z.top(L) for s, z in self.parts]
    def top(self, L): return max(self.tops(L))
    def lnN(self, T, L):
        t = self.tops(L); m = max(t)
        return lse([T*(x-m)+z.lnN(T, L) for x, (s, z) in zip(t, self.parts)])
class Prod:
    def __init__(self, a, b): self.a = a; self.b = b
    def top(self, L): return self.a.top(L)+self.b.top(L)
    def lnN(self, T, L): return self.a.lnN(T, L)+self.b.lnN(T, L)
def lnZ(z, T, L): return T*z.top(L)+z.lnN(T, L)
def esym(p):
    e = [1.0]
    for l in range(1, len(p)):
        e.append(sum((1 if j % 2 else -1)*e[l-j]*p[j] for j in range(1, l+1))/l)
    return e
def ew(Z, n, r):
    z = Z.lnN(n, 2*n)
    return esym([None]+[math.exp(Z.lnN(j*n, 2*n)-j*z) for j in range(1, r+1)])
Kc = math.log(1+math.sqrt(2))/2
# ---- 1. Corollary N on the ordered Ising model: k = 1, |H| = 2, m = 2
# check of the representation against brute force (3 x 4, K = 0.44: 11.8077259454) and of the crossing symmetry
print('0. log Z(3,4) at K=0.44: %.10f; Z(6,11) = Z(11,6): %.1e; Det: %.1e' % (lnZ(Ising(.44), 3, 4), lnZ(Ising(.46), 6, 11)-lnZ(Ising(.46), 11, 6), lnZ(Det(.1), 6, 11)-lnZ(Det(.1), 11, 6)))
print('1. Ordered 2D Ising (H = spin flip): e_2(v) of the even sector; e_2(w), e_3(w) of the full list; 4n times the lowest even excitation energy at L = 8n')
for dK in (0.005, 0.02, 0.05, 0.1):
    I = Ising(Kc+dK)
    for n in (4, 8, 16, 32):
        z = I.parts(n, 2*n)[0]
        v = esym([None]+[math.exp(I.parts(j*n, 2*n)[0]-j*z) for j in (1, 2, 3)])
        w = ew(I, n, 3)
        L = 8*n; od = I.g(L)[0]
        E3 = 2*min(od)            # two fermions of lowest energy: lowest excitation of the even sector
        print('   K-Kc=%.3f n=%2d  e_2(v)=%.3e  e_2(w)=%.3e  e_3(w)=%.3e   lowest even excitation * 4n at L=8n: %.2f' % (dK, n, v[2], w[2], w[3], 4*n*E3))
# ---- 2. false vacua: ordered + disordered Ising near a tuned coexistence, m = 1,2,3
print('2. Direct sum e^{sV} Z_{K1} + Z_{K2}, K1 = Kc+x (two vacua), K2 = Kc-x (one vacuum), s tuned so that both weigh the same at n0:')
for x in (0.05, 0.1, 0.2):
    A, B = Ising(Kc+x), Ising(Kc-x)
    for n0 in (6, 12):
        s = (lnZ(B, n0, 2*n0)+math.log(2)-lnZ(A, n0, 2*n0))/(2*n0*n0)
        Z = Sum([(s, A), (0.0, B)])
        for n in (n0//2, n0, 2*n0, 4*n0):
            if n < 3: continue
            e = ew(Z, n, 5); print('   x=%.2f n0=%2d n=%2d  e_2=%.3e e_3=%.3e e_4=%.3e e_5=%.3e' % (x, n0, n, e[2], e[3], e[4], e[5]))
# ---- 3. random search
print('3. Random search, 2D, n = 4..10: direct sums/products of up to 4 near-critical blocks with shifts tuned at the scale n')
bins = {}
bad = {}
N = 20000
for it in range(N):
    n = random.randint(4, 10); V = 2*n*n
    k = random.randint(1, 4); parts = []
    for _ in range(k):
        t = random.random()
        if t < .45: b = Ising(Kc+random.choice((-1, 1))*10**random.uniform(-3.5, -.6))
        elif t < .8: b = Det(random.choice((0, 1))*10**random.uniform(-2, .3))
        else: b = Vac(random.randint(1, 3))
        if random.random() < .15: b = Prod(b, Det(10**random.uniform(-2, .3)))
        parts.append([0.0, b])
    ref = lnZ(parts[0][1], n, 2*n)
    for p in parts[1:]:
        p[0] = (ref-lnZ(p[1], n, 2*n)+random.gauss(0, 3))/V
    Z = Sum([tuple(p) for p in parts])
    e = ew(Z, n, 5); e2 = ew(Z, 2*n, 5)
    for m in (1, 2, 3, 4):
        a, b = e[m+1], e2[m+1]
        if a < 1e-11: continue
        key = (m, math.floor(math.log10(a)))
        q = b/a**2 if a > 1e-7 else 0
        r = b/a
        o = bins.get(key, (0, 0.0, 0.0)); bins[key] = (o[0]+1, max(o[1], r), max(o[2], q))
        if r > 1 and a < bad.get(m, (9,))[0]: bad[m] = (a, b, n, [(round(p[0], 5), type(p[1]).__name__) for p in parts])
for m in (1, 2, 3, 4):
    print('   m=%d   decade of e_{m+1}(w_n): count, max e(w_2n)/e(w_n), max e(w_2n)/e(w_n)^2' % m)
    for key in sorted(bins):
        if key[0] == m: print('        1e%-3d  %6d  %.3e  %.3e' % (key[1], *bins[key]))
    if m in bad: print('        smallest e(w_n) with e(w_2n) > e(w_n): %.4e -> %.4e, n=%d, %s' % bad[m])
d = Det(0.0)
print('   for comparison the gapless minimal array (mu=0), n=4..64: e_2..e_5 =', ['%.3e %.3e %.3e %.3e' % tuple(ew(d, n, 5)[2:]) for n in (4, 16, 64)])
print('   and m+1 vacua: (m+1)^-(m+1) =', ['%.3e' % (r**-float(r)) for r in (2, 3, 4, 5)])
# ---- 4. the same kind of search, restricted to arrays whose value at n is below that of the minimal gapless array
print('4. 20000 more random arrays: those with e_{m+1}(w_n) below the value of the minimal gapless array at the same n')
random.seed(99)
ref0 = {n: ew(Det(0.0), n, 5) for n in range(4, 11)}
st = {m: [0, 0.0, 0.0, 0.0, 0.0] for m in (1, 2, 3, 4)}
for it in range(20000):
    n = random.randint(4, 10); V = 2*n*n
    k = random.randint(1, 4); parts = []
    for _ in range(k):
        t = random.random()
        if t < .35: b = Ising(Kc+random.choice((-1, 1))*10**random.uniform(-3.5, -.4))
        elif t < .85: b = Det(random.choice((0, 1, 1, 1))*10**random.uniform(-3, .5))
        else: b = Vac(random.randint(1, 3))
        parts.append([0.0, b])
    ref = lnZ(parts[0][1], n, 2*n)
    for p in parts[1:]: p[0] = (ref-lnZ(p[1], n, 2*n)-random.uniform(-2, 14))/V
    Z = Sum([tuple(p) for p in parts])
    e = ew(Z, n, 5); e2 = ew(Z, 2*n, 5); e4 = ew(Z, 4*n, 5)
    for m in (1, 2, 3, 4):
        a = e[m+1]
        if a < 1e-11 or a >= ref0[n][m+1]: continue
        s = st[m]; s[0] += 1; s[1] = max(s[1], e2[m+1]/a); s[2] = max(s[2], e4[m+1]/a)
        if a < .5*ref0[n][m+1]: s[3] = max(s[3], e2[m+1]/a); s[4] = max(s[4], e4[m+1]/a)
for m in st: print('   m=%d: %5d arrays; max e(w_2n)/e(w_n) = %.3f, max e(w_4n)/e(w_n) = %.3f; if below half of that value: %.3f, %.3f' % ((m,)+tuple(st[m])))
