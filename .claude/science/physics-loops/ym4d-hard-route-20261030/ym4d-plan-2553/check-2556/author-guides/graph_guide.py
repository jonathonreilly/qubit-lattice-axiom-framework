# Guide for the separate UNCHECKED argument U1, on one finite graph and one fixed sign function.
# Direction, fixed before the run: U1's concentration step says that for one fixed fair sign function f
# the average E m^2 is close to E sum_v w(v)^2. The run speaks against that step if
# |E m^2 - E sum w^2| exceeds four standard errors plus 5/sqrt(n) at some T. A pass proves nothing.
# Line process (period infinite). Pure Python, one thread, no numpy.
import math, random
rng = random.Random(2554)
n, k = 8192, 3
def matching():
    p = list(range(n)); rng.shuffle(p)
    m = [0]*n
    for i in range(0, n, 2):
        m[p[i]] = p[i+1]; m[p[i+1]] = p[i]
    return m
ms = []
while len(ms) < k:
    m = matching()
    # repair repeated edges by redrawing the whole matching when there are any
    if all(m[v] != q[v] for q in ms for v in range(0, n)):
        ms.append(m)
A, B, C = ms
def step(x):
    return [(x[a]+x[b]+x[c])/3.0 for a, b, c in zip(A, B, C)]
def heat(x, T):
    lam = k*T
    out = [0.0]*n; w = math.exp(-lam); y = x; j = 0; acc = 0.0
    while acc < 1-1e-12 and j < 400:
        if w > 0:
            out = [o+w*z for o, z in zip(out, y)]
        acc += w; j += 1; w *= lam/j; y = step(y)
    return out
# second eigenvalue of A/3 by power iteration on (A/3 + 1)/2, orthogonal to constants
x = [rng.random()-0.5 for _ in range(n)]
r = 0.0
for it in range(400):
    s = sum(x)/n; x = [v-s for v in x]
    y = step(x); y = [(a+b)/2 for a, b in zip(x, y)]
    nx = math.sqrt(sum(v*v for v in x)); ny = math.sqrt(sum(v*v for v in y)); r = ny/nx
    x = [v/ny for v in y]
gap = k*(1-(2*r-1))
print(f"n={n} k={k} gap estimate {gap:.4f}  (tree value {k-2*math.sqrt(k-1):.4f})")
f = [rng.choice((-1.0, 1.0)) for _ in range(n)]
fbar = sum(f)/n
print(f"fbar^2 = {fbar*fbar:.2e}   1/n = {1/n:.2e}")
def poisson(l):
    L = math.exp(-l); p = 1.0; c = 0
    while True:
        p *= rng.random()
        if p <= L: return c
        c += 1
def walk(v, T):
    for _ in range(poisson(k*T)):
        v = rng.choice((A, B, C))[v]
    return v
for T, S in ((1.0, 150), (2.0, 150), (4.0, 120), (6.0, 90)):
    m2 = []; pr = []
    for _ in range(S):
        v0 = rng.randrange(n); a = walk(v0, T); b = walk(v0, T)
        ea = [0.0]*n; ea[a] = 1.0; eb = [0.0]*n; eb[b] = 1.0
        pa = heat(ea, T); pb = heat(eb, T)
        w = [u*v for u, v in zip(pa, pb)]; Z = sum(w)
        mm = sum(u*g for u, g in zip(w, f))/Z
        m2.append(mm*mm); pr.append(sum(u*u for u in w)/(Z*Z))
    g = heat(f, 2*T); K = sum(u*v for u, v in zip(f, g))/n - fbar*fbar
    e1 = sum(m2)/S; e2 = sum(pr)/S
    d = [u-v for u, v in zip(m2, pr)]; md = sum(d)/S
    se = math.sqrt(sum((u-md)**2 for u in d)/(S-1)/S)
    ok = abs(md) <= 4*se + 5/math.sqrt(n)
    print(f"T={T:4.1f} S={S}: E m^2={e1:.4f}  E sum w^2={e2:.4f}  diff={md:+.4f} (se {se:.4f}) {'ok' if ok else 'AGAINST U1'}"
          f"   K(2T)={K:.2e}  exp(-2T gap)={math.exp(-2*T*gap):.2e}")
