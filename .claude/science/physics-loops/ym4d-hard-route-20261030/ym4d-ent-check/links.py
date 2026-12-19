"""Independent exact check of the vertex-link weights in row 2148.

Ray graph: 8 signed unit rays of Z^4, edges = perpendicular pairs (24 edges).
A full link is a simple cycle (length >= 3) in this graph.
For a known link K (proper edge subset of some cycle, so a linear forest),
S(K) = sum over cycles C containing K of x^{|E(C)|-|E(K)|}, x = 2/7.
S_f(K) = same sum restricted to cycles avoiding the ray f (f not in V(K)).
Exact rationals only.
"""
from fractions import Fraction as Fr
from itertools import combinations
from collections import defaultdict

x = Fr(2, 7)
RAYS = [(a, s) for a in range(4) for s in (1, -1)]
IDX = {r: i for i, r in enumerate(RAYS)}
def perp(i, j):
    return RAYS[i][0] != RAYS[j][0]
def opp(i):
    a, s = RAYS[i]
    return IDX[(a, -s)]
EDGES = [(i, j) for i in range(8) for j in range(i + 1, 8) if perp(i, j)]
assert len(EDGES) == 24
def e(i, j):
    return (i, j) if i < j else (j, i)

# enumerate simple cycles: start at min vertex, canonical direction
cycles = []  # list of (vertex tuple, frozenset of edges)
def dfs(start, path, seen):
    last = path[-1]
    for nb in range(start + 1, 8):
        if not perp(last, nb):
            continue
        if nb in seen:
            continue
        path.append(nb); seen.add(nb)
        # close?
        if len(path) >= 3 and perp(nb, start) and path[1] < nb:
            cycles.append(tuple(path))
        dfs(start, path, seen)
        path.pop(); seen.discard(nb)
for s in range(8):
    dfs(s, [s], {s})
cyc = []
for c in cycles:
    E = frozenset(e(c[i], c[(i + 1) % len(c)]) for i in range(len(c)))
    cyc.append((c, E))
# sanity: distinct edge sets
assert len(set(E for _, E in cyc)) == len(cyc)
bylen = defaultdict(int)
for c, E in cyc:
    bylen[len(c)] += 1
print("cycles by length:", dict(sorted(bylen.items())), "total", len(cyc))
root = sum(x ** len(c) for c, _ in cyc)
print("root sum of x^d =", root, float(root), "< 3:", root < 3)

def components(K):
    adj = defaultdict(list)
    for i, j in K:
        adj[i].append(j); adj[j].append(i)
    seen = set(); comps = []
    for v in adj:
        if v in seen:
            continue
        st = [v]; comp = set([v])
        seen.add(v)
        while st:
            u = st.pop()
            for w in adj[u]:
                if w not in seen:
                    seen.add(w); comp.add(w); st.append(w)
        comps.append(comp)
    return comps, adj
def verts(K):
    s = set()
    for i, j in K:
        s.add(i); s.add(j)
    return s

S = defaultdict(Fr)
SF = defaultdict(Fr)
NJ = defaultdict(lambda: defaultdict(int))
for c, E in cyc:
    El = sorted(E)
    Vc = set(c)
    for r in range(1, len(El)):
        for sub in combinations(El, r):
            K = frozenset(sub)
            w = x ** (len(El) - r)
            S[K] += w
            NJ[K][len(El) - r] += 1
            for f in range(8):
                if f not in Vc:
                    SF[(K, f)] += w
print("distinct incomplete K with a completion:", len(S))

def has_long(K):
    comps, adj = components(K)
    for comp in comps:
        ne = sum(len(adj[v]) for v in comp) // 2
        if ne >= 2:
            return True
    return False

def is_single_two_path(K):
    if len(K) != 2:
        return False
    return len(verts(K)) == 3

# 1. one-vertex bound
over = []
maxother = Fr(0); argother = None
for K, s in S.items():
    if not has_long(K):
        continue
    if is_single_two_path(K):
        continue
    if s > maxother:
        maxother = s; argother = K
    if s > 1:
        over.append(K)
print("max S(K) over K with a >=2-edge component, K not a single 2-edge path:",
      maxother, float(maxother), "K=", sorted(argother))
print("number of such K with S(K) > 1:", len(over))

# 2-edge path values
two = {}
for K, s in S.items():
    if is_single_two_path(K):
        (i, j), (k, l) = sorted(K)
        vs = verts(K)
        mid = [v for v in vs if sum(v in ed for ed in K) == 2][0]
        ends = [v for v in vs if v != mid]
        typ = "perp" if perp(ends[0], ends[1]) else "opp"
        two.setdefault(typ, set()).add(s)
for typ in two:
    print("2-edge path", typ, "S =", two[typ], [float(t) for t in two[typ]],
          "x 7^6 =", [t * 7 ** 6 for t in two[typ]])
# n_j for one representative of each 2-path type
for K in S:
    if is_single_two_path(K):
        pass
reps = {}
for K in S:
    if is_single_two_path(K):
        vs = verts(K)
        mid = [v for v in vs if sum(v in ed for ed in K) == 2][0]
        ends = [v for v in vs if v != mid]
        typ = "perp" if perp(ends[0], ends[1]) else "opp"
        reps.setdefault(typ, K)
for typ, K in reps.items():
    print("n_j", typ, dict(sorted(NJ[K].items())))

# 2. forbidden-ray bound
maxf = Fr(0); argf = None
for (K, f), s in SF.items():
    if not has_long(K):
        continue
    if s > maxf:
        maxf = s; argf = (K, f)
print("max S_f(K) over incomplete K with >=2-edge component, f not in V(C):",
      maxf, float(maxf), "<= 4/5:", maxf <= Fr(4, 5),
      "K=", sorted(argf[0]), "f=", argf[1])

# 3. block bound for single 2-edge path, computed choice by choice
#    eligible: |V(C)|>=5, or |V(C)|==4 and new ray has no opposite in C
def block_bound(K):
    VK = verts(K)
    tot = Fr(0)
    for c, E in cyc:
        if not K <= E:
            continue
        j = len(E) - len(K)
        Vc = set(c)
        new = Vc - VK
        elig = len(Vc) >= 5 or (len(Vc) == 4 and all(opp(r) not in Vc for r in new))
        if elig:
            # check every new ray r has some h in C \ {r, a, d} with h perp r
            n = len(c)
            for r in new:
                p = c.index(r)
                a, d = c[(p - 1) % n], c[(p + 1) % n]
                hs = [h for h in c if h not in (r, a, d) and perp(h, r)]
                assert hs, ("no forbidden ray", c, r)
            tot += Fr(4, 5) * x ** j
        else:
            tot += x ** j
    return tot
for typ, K in reps.items():
    b = block_bound(K)
    print("block bound", typ, b, float(b), "<1:", b < 1)

# 4. a sharper derived number: max S_f restricted to K containing a 2-edge path
#    whose middle is the opposite of a ray perpendicular to f (the actual use)
print("done")
