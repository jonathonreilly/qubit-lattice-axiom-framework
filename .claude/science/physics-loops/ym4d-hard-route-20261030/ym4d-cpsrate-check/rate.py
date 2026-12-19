"""Vertex-loop bound H(j), exact selected-link connectivity, and the rational constants."""
import itertools, math
from fractions import Fraction as F
from link import pairings, cycles
import mpmath as mp

# ---- H(j): min over (sigma, gamma) of E_pi[2^{c(pi,gamma)}], pi ~ 2^{c(pi,sigma)}
def H(j):
    r = F(2)
    for h in range(2, j + 1):
        r *= 1 + F(1, 2 * h)
    return r
for j in (1, 2, 3, 4, 5):
    n = 2 * j
    P = list(pairings(range(n)))
    sg = P[0]  # relabelling symmetry: sigma fixed, gamma arbitrary
    wts = [2 ** cycles(p, sg, n) for p in P]
    Z = sum(wts)
    best = None
    for gm in P:
        e = F(sum(w * 2 ** cycles(p, gm, n) for w, p in zip(wts, P)), Z)
        best = e if best is None or e < best else best
    print(f"H check j={j}: min_gamma E[2^c(pi,gamma)] = {best} >= H(j) = {H(j)}: {best >= H(j)}")
    assert best >= H(j)
assert H(13) == F(36 * math.comb(26, 13), 4 ** 13) == F(11700675, 2097152)

# ---- exact P(connected) of the 6-group graph at a link, via Moebius on set partitions
def set_partitions(items):
    if not items:
        yield []
        return
    first, rest = items[0], items[1:]
    for p in set_partitions(rest):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p

def p_conn(sizes):
    n = sum(sizes); tot = F(0)
    for part in set_partitions(list(range(len(sizes)))):
        bs = [sum(sizes[i] for i in b) for b in part]
        if any(b % 2 for b in bs):
            continue
        f = F(math.prod(math.factorial(b) for b in bs), math.factorial(n))
        m = len(part)
        tot += (-1) ** (m - 1) * math.factorial(m - 1) * f
    return tot

# validate Moebius formula by brute force: groups of sizes (2,2,2) and (2,1,3), (2,2,2,2)
def brute(sizes):
    n = sum(sizes); grp = [g for g, s in enumerate(sizes) for _ in range(s)]
    P = list(pairings(range(n))); num = 0; den = 0
    for a in P:
        for b in P:
            w = 2 ** cycles(a, b, n); den += w
            par = list(range(len(sizes)))
            def find(x):
                while par[x] != x: x = par[x]
                return x
            for (u, v) in a + b:
                par[find(grp[u])] = find(grp[v])
            if len({find(g) for g in range(len(sizes))}) == 1: num += w
    return F(num, den)
for sz in [(2, 2, 2), (1, 3, 2), (2, 2, 2, 2), (3, 3, 2)]:
    assert brute(sz) == p_conn(sz), sz
print("Moebius connectivity formula agrees with brute force on (2,2,2),(1,3,2),(2,2,2,2),(3,3,2)")
worst = None
for sizes in itertools.product(range(2, 7), repeat=6):
    if sum(sizes) % 2 or list(sizes) != sorted(sizes):
        continue
    pc = p_conn(sizes)
    worst = (pc, sizes) if worst is None or pc < worst[0] else worst
print(f"min P(connected) over group sizes 2..6 (even total) = {worst[0]} ~ {float(worst[0]):.6f} at {worst[1]}; "
      f"1-61/462 = {float(1-F(61,462)):.6f}; 6/7 = {6/7:.6f}")
assert worst[0] >= 1 - F(61, 462) > F(6, 7)
assert F(6, 66) + F(15, 495) + F(10, 924) == F(61, 462) < F(1, 7)

# ---- constants
def C(j): return F(math.comb(2 * j, j), (j + 1) ** 2)
q = C(13) / C(12); t = (C(13) / 13) / (C(12) / 12); d = C(13) * H(13) / (C(12) * H(12))
assert (q, t, d) == (F(325, 98), F(150, 49), F(675, 196))
s2 = q * q * t * d
print("s^2 =", s2, float(s2))
assert s2 == F(5347265625, 46118408) and F(231, 2) < s2 < 116 and F(376, 35) ** 2 < F(231, 2)
assert (F(54, 5)) ** 2 > s2
assert C(13) == F(371450, 7) > 53000
assert H(13) > F(11, 2)
beta = F(7, 10)
# Haar moments of cos(theta) with density (2/pi) sin^2 : independent mpmath quadrature
mp.mp.dps = 40
for k, want in [(2, F(1, 4)), (4, F(1, 8)), (10, F(21, 512))]:
    val = mp.quad(lambda th: mp.cos(th) ** k * 2 / mp.pi * mp.sin(th) ** 2, [0, mp.pi])
    assert abs(val - mp.mpf(want.numerator) / want.denominator) < mp.mpf(10) ** -30
print("Haar moments M2=1/4, M4=1/8, M10=21/512 confirmed by quadrature")
M = [F(1)]
for sidx in range(1, 40):
    M.append(M[-1] * F(2 * sidx - 1, 2 * sidx + 2))
A_part = sum(beta ** (2 * k) * M[k] / math.factorial(2 * k) for k in range(40))
assert A_part < F(800, 751) < F(16, 15)
Aq = mp.quad(lambda th: mp.e ** (mp.mpf(0.7) * mp.cos(th)) * 2 / mp.pi * mp.sin(th) ** 2, [0, mp.pi])
print("A(7/10) quadrature =", mp.nstr(Aq, 15), "series =", float(A_part), "bound 800/751 =", float(F(800, 751)))
# Taylor floors
b = [None, 376]
for k in range(2, 13):
    b.append((94 * b[-1]) // (25 * k))
print("floors b_2..b_12 =", b[2:], "sum =", sum(b[2:]))
for k in range(2, 13):
    assert 100 * F(94, 25) ** k / math.factorial(k) >= b[k]
xlow = F(94, 25)
wlow = sum(xlow ** k / math.factorial(k) for k in range(2, 13)) / F(16, 15)
assert wlow > F(285, 8)
assert 2 * 116 ** 3 < 59 * 53000
lhs = F(2, 59) ** 2 * F(285, 8) ** 3 * F(5, 54)
assert lhs == F(4286875, 891136) > F(24, 5)
br = F(6, 7) * F(11, 2) * F(24, 5) ** 2 / 104
assert br == F(2376, 2275) > F(26, 25)
# exact rational lower bound with exact C(13),H(13) and s^26 <= (116)^13 ... direct high-precision value
s = mp.sqrt(mp.mpf(s2.numerator) / s2.denominator)
def bracket(bt, K=None):
    x = s * bt / 2
    A = mp.quad(lambda th: mp.e ** (bt * mp.cos(th)) * 2 / mp.pi * mp.sin(th) ** 2, [0, mp.pi])
    num = (mp.e ** x - 1 - x) if K is None else mp.fsum(x ** k / mp.factorial(k) for k in range(2, K + 1))
    Cq = mp.mpf(C(13).numerator) / C(13).denominator; Hq = mp.mpf(H(13).numerator) / H(13).denominator
    return 6 * Hq / (7 * 8 * 13) * Cq ** 4 / s ** 26 * (num / A) ** 6
for bt, K in [(0.7, 12), (0.7, None), (0.65, None), (0.6, None), (0.8, None), (1.0, None)]:
    print(f"bracket(beta={bt}, K={K}) = {mp.nstr(bracket(mp.mpf(bt), K), 10)}  (26/25 = 1.04)")
# monotone-ratio extrapolation f(j) >= f(13) r^(j-13), diagnostic j = 6..80
for f, r in [(C, q), (lambda j: C(j) / j, t), (lambda j: C(j) * H(j), d)]:
    for j in range(6, 81):
        assert f(j) >= f(13) * r ** (j - 13)
print("f(j) >= f(13) r^(j-13) for j=6..80 (all three sequences) ok")
