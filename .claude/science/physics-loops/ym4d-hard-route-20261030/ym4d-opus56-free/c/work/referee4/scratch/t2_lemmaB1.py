#!/usr/bin/env python3
# Test 2: Lemma B.1, Z(u) <= Z(1), for a finite analogue: G = 2I-image A5 acting on the 12 vertices of the
# icosahedron times a discrete label {0,1}; w positive definite.  All edges (both directions) twisted.
# (The lemma only uses invariance of nu, w and positivity (W2), so a finite group is a legitimate test.)
import math, random, itertools, sys
random.seed(3)
ph = (1+5**.5)/2
V = []
for s1 in (1, -1):
    for s2 in (1, -1):
        V += [(0, s1, s2*ph), (s1, s2*ph, 0), (s2*ph, 0, s1)]
nrm = math.sqrt(1+ph*ph)
V = [tuple(t/nrm for t in v) for v in V]
def dot(a, b): return sum(x*y for x, y in zip(a, b))
# rotation group: permutations of vertices preserving inner products and orientation
def det(a, b, c):
    return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
base = None
for c in itertools.combinations(range(12), 3):
    if abs(det(*[V[i] for i in c])) > 0.1: base = c; break
G = []
bv = [V[i] for i in base]; D0 = det(*bv)
gram = [[dot(a, b) for b in bv] for a in bv]
def solve(img):
    # linear map M with M bv[i] = V[img[i]] ; return permutation or None
    iv = [V[i] for i in img]
    if any(abs(dot(iv[a], iv[b])-gram[a][b]) > 1e-9 for a in range(3) for b in range(3)): return None
    if det(*iv)*D0 < 0: return None
    perm = []
    for v in V:
        co = [det(v, bv[1], bv[2])/D0, det(bv[0], v, bv[2])/D0, det(bv[0], bv[1], v)/D0]
        x = tuple(sum(co[k]*iv[k][m] for k in range(3)) for m in range(3))
        hit = [j for j in range(12) if abs(dot(x, V[j])-1) < 1e-6]
        if len(hit) != 1: return None
        perm.append(hit[0])
    return perm
for img in itertools.permutations(range(12), 3):
    p = solve(img)
    if p: G.append(p)
print("group order", len(G))
# spin space: (vertex, label)
labels = 2
S = [(i, a) for i in range(12) for a in range(labels)]
nu = [1.0, 0.35]
def act(g, s): return (G[g][s[0]], s[1])
def make_w(beta, gam, k):
    # exp(sum of positive definite kernels) is positive definite: kernels c_a c_b q.q', (q.q')^2, delta_ab
    c = [1.0, -0.6]
    def w(s, t):
        d = dot(V[s[0]], V[t[0]])
        return math.exp(beta*c[s[1]]*c[t[1]]*d+gam*d*d+k*(s[1] == t[1]))
    return w
idx = {s: i for i, s in enumerate(S)}
n = len(S)
def Zratio(w, n0, n1, u0, u1):
    """u0[x0][x1], u1[x0][x1] group indices or None; transfer matrix over rings of length n1=2"""
    states = list(itertools.product(range(n), repeat=n1))
    W = [[w(S[i], S[j]) for j in range(n)] for i in range(n)]
    def wt(i, g, j):
        if g is None: return W[i][j]
        return W[i][idx[act(g, S[j])]]
    # sum over configurations via matrix product; apply to basis by sequential contraction
    N = len(states)
    # use symmetric trick: trace by vectors is N^2*n0*n*... do sequential site contraction instead
    tot = 0.0
    nuS = [nu[S[i][1]] for i in range(n)]
    for st0 in states:
        # fix ring 0 = st0
        vec = {st0: 1.0}
        arr = [0.0]*(n**n1)
        def code(st):
            c = 0
            for t in st: c = c*n+t
            return c
        cur = [0.0]*N
        cur[code(st0)] = 1.0
        for x0 in range(n0):
            # multiply by ring weights of ring x0 (and measure)
            for k, st in enumerate(states):
                if cur[k] != 0.0:
                    f = 1.0
                    for x1 in range(n1): f *= wt(st[x1], u1[x0][x1], st[(x1+1) % n1])*nuS[st[x1]]
                    cur[k] *= f
            # apply K R(c): new[t'] = sum_t cur[t] prod_x w(t_x, u t'_x); site by site
            for x1 in range(n1):
                stride = n**(n1-1-x1)
                new = [0.0]*N
                g = u0[x0][x1]
                M = [[wt(i, g, j) for j in range(n)] for i in range(n)]
                for k in range(N):
                    v = cur[k]
                    if v == 0.0: continue
                    i = (k//stride) % n; b0 = k-i*stride
                    row = M[i]
                    for j in range(n): new[b0+j*stride] += v*row[j]
                cur = new
        tot += cur[code(st0)]
    return tot
if __name__ == "__main__":
    worst = 0
    for trial in range(6):
        w = make_w(random.uniform(0.2, 2.5), random.uniform(0, 1.5), random.uniform(0, 1))
        n0, n1 = 2, 1
        # n1 = 1 : use ring of length 1 (edge from site to itself) - skip; use n1=2 with restricted labels for speed
        pass
    # speed: n=24, n1=2 -> 576 states; trace = 576 vectors * 2 rings * (576*24*2) ~ 3e7
    import time
    for trial in range(4):
        beta, gam, k = random.uniform(0.2, 2.5), random.uniform(0, 1.5), random.uniform(0, 1)
        w = make_w(beta, gam, k)
        n0, n1 = 2, 2
        one = [[None]*n1 for _ in range(n0)]
        t = time.time()
        Z1 = Zratio(w, n0, n1, one, one)
        res = []
        for rep in range(3):
            u0 = [[random.randrange(60) for _ in range(n1)] for _ in range(n0)]
            u1 = [[random.randrange(60) for _ in range(n1)] for _ in range(n0)]
            if rep == 2:   # a single twisted edge
                u0 = [[None]*n1 for _ in range(n0)]; u1 = [[None]*n1 for _ in range(n0)]; u0[0][0] = random.randrange(60)
            res.append(Zratio(w, n0, n1, u0, u1)/Z1)
        print("beta=%.2f gamma=%.2f k=%.2f  Z(u)/Z(1) =" % (beta, gam, k), ["%.6f" % r for r in res], "max<=1:", max(res) <= 1+1e-12, "%.0fs" % (time.time()-t))
        sys.stdout.flush()
