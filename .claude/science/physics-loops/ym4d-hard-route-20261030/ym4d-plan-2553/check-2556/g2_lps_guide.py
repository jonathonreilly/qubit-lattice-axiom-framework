# Check 2556, guide G2 (floating point and Monte Carlo over the start vertex; a guide, never a proof step).
# Another data path for U1 on a member of the cited family itself: the Lubotzky-Phillips-Sarnak graph X^{5,13}
# (Cayley graph of PGL(2,Z/13Z), 6 generators from 5 = a0^2+a1^2+a2^2+a3^2, a0>0 odd, a1,a2,a3 even; i=5, i^2=-1 mod 13).
# What is looked at:
#  A. the instance against the statements read in the paper: 6-regular, connected, order 13(13^2-1)=2184, bipartite
#     (Legendre symbol (5/13) = -1), girth >= 4 log_5 13 - log_5 4 = 5.51, nontrivial eigenvalues <= 2 sqrt 5 in modulus.
#  B. s_T on this graph (exact sum over the group, line process) against the tree value of guide G1 at small T.
#  C. the concentration step: E m^2 for ONE fixed random sign function against s_T (start vertex sampled).
#  D. the density of the periodic law against the line law: range of n p_{P-2T}(z,y)/Tr p_P against U1's bound.
#  E. the two-point function of f against exp(-lambda t), lambda = 6 - 2 sqrt 5.
# Direction fixed before the run: the run speaks against U1 (or against my reading of the cited theorem) if A fails,
# if in C |E m^2 - s_T| exceeds 4 standard errors + 5/sqrt(n) (the author's own criterion), if D leaves the stated range,
# or if E exceeds exp(-lambda t) (1+1e-9). B is reported without a criterion: the graph is small (girth 6..8), so it can
# follow the tree only for small T. A pass proves nothing.
import math, random, sys
from collections import deque
rng = random.Random(25562)
p, q, ii = 5, 13, 5
assert (ii * ii + 1) % q == 0
inv = {x: pow(x, q - 2, q) for x in range(1, q)}
def norm(m):
    for x in m:
        if x % q:
            s = inv[x % q]; return tuple((y * s) % q for y in m)
    raise ValueError
def mul(x, y):
    a, b, c, d = x; e, f, g, h = y
    return norm(((a * e + b * g) % q, (a * f + b * h) % q, (c * e + d * g) % q, (c * f + d * h) % q))
gens = []
for a0 in range(1, 4, 2):
    for a1 in range(-2, 3, 2):
        for a2 in range(-2, 3, 2):
            for a3 in range(-2, 3, 2):
                if a0 * a0 + a1 * a1 + a2 * a2 + a3 * a3 == p:
                    gens.append(norm(((a0 + ii * a1) % q, (a2 + ii * a3) % q, (-a2 + ii * a3) % q, (a0 - ii * a1) % q)))
k = len(gens)
e = norm((1, 0, 0, 1))
idx = {e: 0}; elems = [e]; dq = deque([e])
while dq:
    x = dq.popleft()
    for s in gens:
        y = mul(x, s)
        if y not in idx: idx[y] = len(elems); elems.append(y); dq.append(y)
n = len(elems)
nbr = [tuple(idx[mul(x, s)] for s in gens) for x in elems]
okA = True
def A(name, cond):
    global okA
    okA = okA and bool(cond); print(f"  A: {name}: {bool(cond)}", flush=True)
print(f"X^(5,13): {k} generators, {n} vertices reached from the identity", flush=True)
A("p+1 = 6 generators, the set is closed under inverse", k == p + 1 and all(any(mul(s, t) == e for t in gens) for s in gens))
A("order = q(q^2-1) = 2184 (so connected: all of PGL(2,13) is reached)", n == q * (q * q - 1))
A("6 distinct neighbours at every vertex, no loops, adjacency symmetric", all(len(set(t)) == k and i not in t for i, t in enumerate(nbr)) and all(i in nbr[j] for i, t in enumerate(nbr) for j in t))
dist = [-1] * n; dist[0] = 0; par = [-1] * n; dq = deque([0]); g = 10 ** 9; bip = True
while dq:
    u = dq.popleft()
    for v in nbr[u]:
        if dist[v] < 0: dist[v] = dist[u] + 1; par[v] = u; dq.append(v)
        elif par[u] != v:
            g = min(g, dist[u] + dist[v] + 1)
            if dist[u] == dist[v]: bip = False
A(f"bipartite, as the paper says for Legendre symbol -1", bip)
low_g = 4 * math.log(q) / math.log(p) - math.log(4) / math.log(p)
A(f"girth through the identity = {g} >= 4 log_p q - log_p 4 = {low_g:.3f} (vertex transitive, so this is the girth)", g >= low_g)
print(f"  diameter from the identity: {max(dist)}", flush=True)
def step(x): return [(x[a] + x[b] + x[c] + x[d] + x[f] + x[h]) for a, b, c, d, f, h in nbr]
# power iteration for the largest nontrivial |eigenvalue|, orthogonal to constants and to the bipartition vector
sgn = [1 if d % 2 == 0 else -1 for d in dist]
x = [rng.random() - 0.5 for _ in range(n)]
est = 0.0
for it in range(700):
    m1 = sum(x) / n; m2 = sum(a * b for a, b in zip(x, sgn)) / n
    x = [a - m1 - m2 * b for a, b in zip(x, sgn)]
    y = step(step(x))
    nx = math.sqrt(sum(a * a for a in x)); ny = math.sqrt(sum(a * a for a in y))
    est = math.sqrt(ny / nx); x = [a / ny for a in y]
A(f"largest nontrivial |eigenvalue| (power iteration on A^2, a lower estimate) = {est:.5f} <= 2 sqrt 5 = {2*math.sqrt(5):.5f}", est <= 2 * math.sqrt(5) + 1e-9)
lam = k - 2 * math.sqrt(k - 1)
def heat(vec, T):
    mean = k * T; M = int(mean + 12 * math.sqrt(mean) + 40)
    out = [0.0] * n; y = vec; w = math.exp(-mean)
    for m in range(M + 1):
        if w > 0: out = [o + w * z for o, z in zip(out, y)]
        w *= mean / (m + 1)
        if m < M: y = [z / k for z in step(y)]
    return out
f = [rng.choice((-1.0, 1.0)) for _ in range(n)]
fbar = sum(f) / n
print(f"fixed sign function: mean^2 = {fbar*fbar:.2e}, 1/n = {1/n:.2e}; lambda = k - 2 sqrt(k-1) = {lam:.4f}", flush=True)
tree = {0.1: 0.5808384, 0.2: 0.3866359, 0.3: 0.2902617, 0.5: 0.2017009, 1.0: 0.1278347}
delta = [0.0] * n; delta[0] = 1.0
okC = True; okD = True; okE = True
for T in (0.1, 0.2, 0.3, 0.5, 1.0):
    PT = heat(delta, T); P2 = heat(PT, T)
    # B: exact s_T on the graph (line process), y = identity by transitivity: sum_v sum_g P_T(v)^2 P_T(g)^2 / P_2T(vg)
    sG = 0.0
    big = [i for i in range(n) if PT[i] > 1e-9]
    for i in big:
        xi = elems[i]; a2 = PT[i] * PT[i]
        for j in big:
            z = idx[mul(xi, elems[j])]
            sG += a2 * PT[j] * PT[j] / P2[z]
    # C: one fixed f, start vertex sampled
    S = 120; vals = []
    for _ in range(S):
        y = rng.randrange(n); d = [0.0] * n; d[y] = 1.0
        row = heat(d, T); den = heat(row, T); num = heat([a * b for a, b in zip(row, f)], T)
        vals.append(sum(a * a / b for a, b in zip(num, den) if b > 1e-300))
    Em2 = sum(vals) / S; se = math.sqrt(sum((v - Em2) ** 2 for v in vals) / (S - 1) / S)
    c_ok = abs(Em2 - sG) <= 4 * se + 5 / math.sqrt(n)
    okC = okC and c_ok
    lowb = (4 / 9) / ((k + 1) * (12 * k * T + 1))
    print(f"T={T:3.1f}: B s_T(graph)={sG:.5f} s_T(tree)={tree[T]:.5f} written bound (4/9)/B={lowb:.2e} | "
          f"C E m^2(fixed f)={Em2:.5f} (se {se:.5f}) diff={Em2-sG:+.5f} {'ok' if c_ok else 'AGAINST'}", flush=True)
# D: density of the periodic law relative to the line law, y = identity
for P in (6.0, 8.0, 12.0):
    for T in (0.5, 1.0):
        rest = heat(delta, P - 2 * T); PP = heat(delta, P)
        dens = [n * v / (n * PP[0]) for v in rest]
        lo = (1 - n * math.exp(-lam * (P - 2 * T))) / (1 + n * math.exp(-lam * P)); hi = 1 + n * math.exp(-lam * (P - 2 * T))
        d_ok = lo - 1e-9 <= min(dens) and max(dens) <= hi + 1e-9
        okD = okD and d_ok
        print(f"D: P={P:4.1f} T={T:3.1f}: density in [{min(dens):.6f}, {max(dens):.6f}], U1 range [{lo:.6f}, {hi:.6f}], n e^(-lam(P-2T))={n*math.exp(-lam*(P-2*T)):.2e} {'ok' if d_ok else 'AGAINST'}", flush=True)
# E: two-point function on the line
for t in (0.5, 1.0, 2.0, 4.0):
    C = sum(a * b for a, b in zip(f, heat(f, t))) / n - fbar * fbar
    e_ok = abs(C) <= math.exp(-lam * t) * (1 + 1e-9)
    okE = okE and e_ok
    print(f"E: t={t:3.1f}: Cov(f(x_0), f(x_t)) = {C:+.3e}, exp(-lambda t) = {math.exp(-lam*t):.3e} {'ok' if e_ok else 'AGAINST'}", flush=True)
ok = okA and okC and okD and okE
print("GUIDE PASS (proves nothing)" if ok else "GUIDE SPEAKS AGAINST")
sys.exit(0 if ok else 1)
