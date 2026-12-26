# Two independent sanity checks for the audit of Lemma 1094 (pure Python, reads no project file).
# 1. Average of an arbitrary symmetric 6x6 face matrix over the 384 signed coordinate
#    permutations acting on Lambda^2 R^4 is a multiple of the identity (value at q=0
#    of the truncated symbol W*).
# 2. Flat coercivity behind (503)/(2304): periodic 4d box, links vanish on rooted block
#    trees, Q(a)=|da|^2+|Pa|^2, P = straight root-to-root sums.  Smallest eigenvalue by
#    inverse iteration with conjugate gradients; it must be >0 and not fall with the volume.
import itertools, random, math, sys, time
random.seed(1)
pairs = [(i, j) for i in range(4) for j in range(i + 1, 4)]
idx = {p: k for k, p in enumerate(pairs)}
M = [[0.0] * 6 for _ in range(6)]
for i in range(6):
    for j in range(i, 6):
        M[i][j] = M[j][i] = random.gauss(0, 1)
acc = [[0.0] * 6 for _ in range(6)]; cnt = 0
for perm in itertools.permutations(range(4)):
    for sg in itertools.product([1, -1], repeat=4):
        img = []
        for (i, j) in pairs:
            a, b, s = perm[i], perm[j], sg[i] * sg[j]
            if a > b: a, b, s = b, a, -s
            img.append((idx[(a, b)], s))
        for i in range(6):
            for j in range(6):
                acc[img[i][0]][img[j][0]] += img[i][1] * img[j][1] * M[i][j]
        cnt += 1
tr = sum(M[i][i] for i in range(6)) / 6
dev = max(abs(acc[i][j] / cnt - (tr if i == j else 0)) for i in range(6) for j in range(6))
print("signed permutations:", cnt, " max deviation from scalar:", "%.2e" % dev, flush=True)

def build(l, blocks):
    n = l * blocks; N = n ** 4
    def site(c): return (((c[0] % n) * n + c[1] % n) * n + c[2] % n) * n + c[3] % n
    def add(c, mu, t=1):
        c = list(c); c[mu] += t; return tuple(c)
    h = l // 2
    free = {}
    trees = 0
    sites = list(itertools.product(range(n), repeat=4))
    for c in sites:
        loc = [x % l - h for x in c]
        for mu in range(4):
            on = all(loc[k] == 0 for k in range(mu + 1, 4)) and loc[mu] < h
            if on: trees += 1
            else: free[site(c) * 4 + mu] = len(free)
    assert trees == blocks ** 4 * (l ** 4 - 1)
    curl, pred = [], []
    for c in sites:
        for mu, nu in pairs:
            row = []
            for cc, m, v in ((c, mu, 1.0), (add(c, mu), nu, 1.0), (add(c, nu), mu, -1.0), (c, nu, -1.0)):
                k = free.get(site(cc) * 4 + m)
                if k is not None: row.append((k, v))
            if row: curl.append(row)
        if all(x % l == h for x in c):
            for mu in range(4):
                row = []
                for t in range(l):
                    k = free.get(site(add(c, mu, t)) * 4 + mu)
                    if k is not None: row.append((k, 1.0))
                pred.append(row)
    return len(free), curl, pred

def mat(n, rows):
    def f(x):
        y = [0.0] * n
        for r in rows:
            s = 0.0
            for k, v in r: s += v * x[k]
            if s:
                for k, v in r: y[k] += v * s
        return y
    return f
dot = lambda a, b: math.fsum(p * q for p, q in zip(a, b))

def smallest(n, rows, outer=8, tol=1e-8):
    A = mat(n, rows)
    x = [random.gauss(0, 1) for _ in range(n)]
    s = math.sqrt(dot(x, x)); x = [v / s for v in x]
    lam = None
    for it in range(outer):
        y = [0.0] * n; r = x[:]; p = r[:]; rr = dot(r, r); r0 = rr
        for k in range(2000):
            q = A(p); a = rr / dot(p, q)
            y = [u + a * v for u, v in zip(y, p)]
            r = [u - a * v for u, v in zip(r, q)]
            new = dot(r, r)
            if new < tol * tol * r0: break
            b = new / rr; rr = new
            p = [u + b * v for u, v in zip(r, p)]
        s = math.sqrt(dot(y, y)); x = [v / s for v in y]
        old, lam = lam, dot(x, A(x))
        if old and abs(old - lam) < 1e-5 * lam: break
    return lam

for l, bl in ((3, 1), (3, 2), (3, 3)):
    t0 = time.time()
    n, curl, pred = build(l, bl)
    lam = smallest(n, curl + pred)
    print(f"block {l}, {bl} blocks per axis: free links {n}, smallest eigenvalue of curl+predictor = {lam:.5f}  ({time.time()-t0:.0f}s)", flush=True)
