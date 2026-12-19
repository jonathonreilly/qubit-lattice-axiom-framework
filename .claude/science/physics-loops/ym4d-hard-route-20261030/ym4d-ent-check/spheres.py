"""Independent census of induced plaquette spheres in Z^4 (row 2149 check).

Method (not the row's): face-by-face growth from a root face.
State = known site set S and ALL squares with four corners in S (closure).
Prune if some lattice edge lies in >= 3 known squares, or some vertex link
(graph on rays, one edge per known square at the vertex) contains a cycle
together with another edge.  Branch on the lexicographically least edge that
lies in exactly one known square: its second square is one of the other five
squares through it.  Stop branching when |S| > KMAX.  A state with no open
edge is accepted if every vertex link is one cycle, the face graph is
connected, every site lies on a face, and V - E + F = 2.

Completeness: for a target sphere X containing the root face, the branch that
always picks X's second square keeps S inside X (closure squares are faces of
X since X is induced), never triggers a prune, and ends exactly at X.

Every sphere has a face; a hyperoctahedral symmetry plus translation maps it
onto the root face.  So the set of translation classes is the union of the
384 symmetry images of the spheres found, translation-normalised.
Usage: python3 -I spheres.py KMAX
"""
import sys
from itertools import permutations, product

KMAX = int(sys.argv[1])
UNIT = [tuple(1 if t == i else 0 for t in range(4)) for i in range(4)]
def add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2], a[3] + b[3])
def sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2], a[3] - b[3])
def corners(f):
    b, i, j = f
    return (b, add(b, UNIT[i]), add(b, UNIT[j]), add(add(b, UNIT[i]), UNIT[j]))
def face_edges(f):
    b, i, j = f
    bi, bj = add(b, UNIT[i]), add(b, UNIT[j])
    return ((b, j), (bi, j), (b, i), (bj, i))   # edge = (lower endpoint, dir)
def faces_at_site(s):
    """all squares having s as a corner"""
    out = []
    for i in range(4):
        for j in range(i + 1, 4):
            for di in (0, 1):
                for dj in (0, 1):
                    b = list(s); b[i] -= di; b[j] -= dj
                    out.append((tuple(b), i, j))
    return out
def faces_at_edge(ed):
    b, d = ed
    out = []
    for k in range(4):
        if k == d:
            continue
        for dk in (0, 1):
            bb = list(b); bb[k] -= dk
            i, j = (d, k) if d < k else (k, d)
            out.append((tuple(bb), i, j))
    return out
def rays_of_face_at(f, v):
    """the two rays at corner v spanned by face f"""
    b, i, j = f
    rs = []
    for ax in (i, j):
        rs.append((ax, 1 if v[ax] == b[ax] else -1))
    return tuple(rs)

def link_ok(v, Fset):
    """link at v: rays as vertices, faces as edges; degree<=2 is guaranteed by
    the edge test; reject a cycle that is not the whole link."""
    adj = {}
    for f in faces_at_site(v):
        if f in Fset:
            a, c = rays_of_face_at(f, v)
            adj.setdefault(a, []).append(c)
            adj.setdefault(c, []).append(a)
    if not adj:
        return True, False
    # components
    seen = set(); comps = 0; has_cycle = False
    for r in adj:
        if r in seen:
            continue
        comps += 1
        st = [r]; seen.add(r); nv = 0; ne2 = 0
        while st:
            u = st.pop(); nv += 1; ne2 += len(adj[u])
            for w in adj[u]:
                if w not in seen:
                    seen.add(w); st.append(w)
        if ne2 // 2 == nv:
            has_cycle = True
    if has_cycle and comps > 1:
        return False, False
    return True, has_cycle

found = set()
nodes = 0
def closure_add(S, F, ecount, newsites):
    """add sites; add every square on S; return (ok, S, F, ecount)"""
    S = S | set(newsites)
    F = set(F); ecount = dict(ecount)
    for s in newsites:
        for f in faces_at_site(s):
            if f in F:
                continue
            if all(c in S for c in corners(f)):
                F.add(f)
                for ed in face_edges(f):
                    ecount[ed] = ecount.get(ed, 0) + 1
                    if ecount[ed] > 2:
                        return False, None, None, None
    # link checks at all sites touched
    touched = set()
    for s in newsites:
        for f in faces_at_site(s):
            if f in F:
                touched.update(corners(f))
    for v in touched:
        ok, _ = link_ok(v, F)
        if not ok:
            return False, None, None, None
    return True, S, F, ecount

def accept(S, F, ecount):
    # every link a single cycle
    for v in S:
        ok, cyc = link_ok(v, F)
        if not (ok and cyc):
            return False
    V = len(S); E = len(ecount); A = len(F)
    if V - E + A != 2:
        return False
    # face connectivity
    Fl = list(F); start = Fl[0]; seen = {start}; st = [start]
    while st:
        f = st.pop()
        for ed in face_edges(f):
            for g in faces_at_edge(ed):
                if g in F and g not in seen:
                    seen.add(g); st.append(g)
    return len(seen) == len(F)

def dfs(S, F, ecount):
    global nodes
    nodes += 1
    opens = [ed for ed, c in ecount.items() if c == 1]
    if not opens:
        if accept(S, F, ecount):
            found.add(frozenset(S))
        return
    ed = min(opens)
    for g in faces_at_edge(ed):
        if g in F:
            continue
        new = [c for c in corners(g) if c not in S]
        if not new:
            continue  # would already be in the closure
        if len(S) + len(new) > KMAX:
            continue
        ok, S2, F2, e2 = closure_add(S, F, ecount, new)
        if ok:
            dfs(S2, F2, e2)

root = ((0, 0, 0, 0), 0, 1)
ok, S0, F0, e0 = closure_add(set(), set(), {}, list(corners(root)))
assert ok and F0 == {root}
sys.setrecursionlimit(10000)
dfs(S0, F0, e0)

# symmetry images, translation-normalised
syms = []
for perm in permutations(range(4)):
    for sg in product((1, -1), repeat=4):
        syms.append((perm, sg))
assert len(syms) == 384
def norm(X):
    m = [min(p[t] for p in X) for t in range(4)]
    return frozenset(sub(p, tuple(m)) for p in X)
classes = set()
for X in found:
    for perm, sg in syms:
        Y = [tuple(sg[t] * p[perm[t]] for t in range(4)) for p in X]
        classes.add(norm(Y))
bysize = {}
for X in classes:
    bysize[len(X)] = bysize.get(len(X), 0) + 1
print("KMAX", KMAX, "dfs nodes", nodes, "spheres through root face", len(found))
print("translation classes s_k:", dict(sorted(bysize.items())))
for k in sorted(bysize):
    sk = bysize[k]
    lhs = k * sk; rhs = 3 * 7 ** (k - 2)  # compare k s_k 2^(k-2) <= 3 7^(k-2)
    print(" k", k, "s_k", sk, "k*s_k", lhs, "bound 3*(7/2)^(k-2) holds:",
          lhs * 2 ** (k - 2) <= rhs)
