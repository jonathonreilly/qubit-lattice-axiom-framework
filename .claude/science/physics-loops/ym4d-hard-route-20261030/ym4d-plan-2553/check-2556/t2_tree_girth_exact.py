# Check 2556, test T2. EXACT (rationals and integers). A finite example is a guide, never a proof step.
# Purpose: the two combinatorial facts behind U1 step 3.
#  (a) k-regular tree: for independent walks of a and b steps from o, the geodesics o->y and o->z share their
#      first two edges with probability exactly P(|y|>=2) P(|z|>=2) / (k(k-1)).
#  (b) finite graph of girth g, walks from x0 with a+b <= R jumps and 2R < g: the geodesics x0->y, x0->z, y->z are
#      unique and are the reduced walks; if the common prefix c of the two reduced walks is <= 1 then x0 lies in
#      S(y,z) = closed 1-neighbourhood of the geodesic [y,z]; |S| <= (k+1)(d(y,z)+1).
#      Negative control: with 2R >= g uniqueness must fail somewhere.
# Failure condition, fixed before the run: any printed check is False.
from fractions import Fraction as Fr
from itertools import product
from collections import deque
import sys
ok_all = True
def check(name, cond):
    global ok_all
    ok_all = ok_all and bool(cond)
    print(f"  {name}: {bool(cond)}")

# ---------- (a) tree ----------
def tree_step(dist, k):
    out = {}
    for w, p in dist.items():
        for c in range(k):
            w2 = w[:-1] if (w and w[-1] == c) else w + (c,)
            out[w2] = out.get(w2, 0) + p / k
    return out
def cp(x, y):
    i = 0
    for a, b in zip(x, y):
        if a != b: break
        i += 1
    return i
for k, amax in ((3, 6), (4, 5), (6, 4)):
    dists = [{(): Fr(1)}]
    for _ in range(amax): dists.append(tree_step(dists[-1], k))
    good = True; worst = Fr(0)
    for a in range(amax + 1):
        for b in range(amax + 1):
            pc2 = sum(p * q for y, p in dists[a].items() for z, q in dists[b].items() if cp(y, z) >= 2)
            pa = sum(p for y, p in dists[a].items() if len(y) >= 2); pb = sum(q for z, q in dists[b].items() if len(z) >= 2)
            good = good and pc2 == pa * pb / (k * (k - 1)) and pc2 <= Fr(1, k * (k - 1))
            worst = max(worst, pc2)
    check(f"tree k={k}, all step counts a,b <= {amax}: P(common prefix >= 2) = P(|y|>=2)P(|z|>=2)/(k(k-1)) <= 1/(k(k-1))", good)
    print(f"    largest value {worst} = {float(worst):.5f}; 1/(k(k-1)) = {float(Fr(1,k*(k-1))):.5f}")

# ---------- (b) finite graphs ----------
def lcf(n, pattern):
    adj = [set() for _ in range(n)]
    for i in range(n):
        adj[i].add((i + 1) % n); adj[(i + 1) % n].add(i)
        j = (i + pattern[i % len(pattern)]) % n
        adj[i].add(j); adj[j].add(i)
    return [sorted(a) for a in adj]
def bfs(adj, s):
    n = len(adj); d = [-1] * n; cnt = [0] * n; d[s] = 0; cnt[s] = 1; q = deque([s])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if d[v] < 0: d[v] = d[u] + 1; q.append(v)
            if d[v] == d[u] + 1: cnt[v] += cnt[u]
    return d, cnt
def girth(adj):
    n = len(adj); g = 10 ** 9
    for s in range(n):
        d = [-1] * n; par = [-1] * n; d[s] = 0; q = deque([s])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if d[v] < 0: d[v] = d[u] + 1; par[v] = u; q.append(v)
                elif par[u] != v: g = min(g, d[u] + d[v] + 1)
    return g
def reduce(walk):
    out = []
    for v in walk:
        if len(out) >= 2 and out[-2] == v: out.pop()
        else: out.append(v)
    return out
def walks(adj, s, a):
    ws = [[s]]
    for _ in range(a): ws = [w + [v] for w in ws for v in adj[w[-1]]]
    return ws
def geodesic(adj, D, y, z):
    # the unique shortest path y -> z, valid when the count is 1; D[z] = distances from z
    path = [y]
    while path[-1] != z:
        nxt = [v for v in adj[path[-1]] if D[z][v] == D[z][path[-1]] - 1]
        path.append(nxt[0])
    return path
def test_graph(name, adj, R, expect_fail):
    n = len(adj); k = len(adj[0]); g = girth(adj)
    assert all(len(a) == k for a in adj)
    D = []; C = []
    for s in range(n):
        d, c = bfs(adj, s); D.append(d); C.append(c)
    uniq = True; incl = True; size = True; npairs = 0; lens = True
    for x0 in range(n):
        for a in range(R + 1):
            Wa = walks(adj, x0, a)
            for b in range(R + 1 - a):
                Wb = walks(adj, x0, b)
                for wa in Wa:
                    ra = reduce(wa); y = wa[-1]
                    for wb in Wb:
                        rb = reduce(wb); z = wb[-1]; npairs += 1
                        c = cp(ra, rb) - 1            # common edges of the two reduced walks
                        u1 = (C[x0][y] == 1 and D[x0][y] == len(ra) - 1 and C[x0][z] == 1 and D[x0][z] == len(rb) - 1)
                        u2 = (C[y][z] == 1)
                        l2 = (D[y][z] == len(ra) + len(rb) - 2 - 2 * c)
                        uniq = uniq and u1 and u2; lens = lens and l2
                        if u2:
                            geo = geodesic(adj, D, y, z)
                            S = set(geo)
                            for v in geo: S.update(adj[v])
                            size = size and len(S) <= (k + 1) * (D[y][z] + 1)
                            if c <= 1: incl = incl and (x0 in S)
    print(f"{name}: n={n}, k={k}, girth={g}, R={R} (2R {'<' if 2*R < g else '>='} girth), {npairs} pairs of walks")
    if not expect_fail:
        check("geodesics x0->y, x0->z, y->z unique and equal to the reduced walks", uniq)
        check("d(y,z) = |y|+|z|-2c", lens)
        check("c <= 1 implies x0 in S(y,z)", incl)
        check("|S| <= (k+1)(d(y,z)+1)", size)
    else:
        check("negative control: uniqueness or the length formula fails when 2R >= girth", (not uniq) or (not lens))

heawood = lcf(14, [5, -5])
mcgee = lcf(24, [12, 7, -7])
tutte = lcf(30, [-13, -9, 7, -7, 9, 13])
test_graph("Heawood", heawood, 2, False)
test_graph("McGee", mcgee, 3, False)
test_graph("Tutte-Coxeter", tutte, 3, False)
test_graph("Heawood (control)", heawood, 3, True)
test_graph("Tutte-Coxeter (control)", tutte, 4, True)
print("ALL CHECKS PASS" if ok_all else "SOME CHECK FAILED")
sys.exit(0 if ok_all else 1)
