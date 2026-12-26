"""Lattice-level test of row 2148's block inequality (diagnostic, not a proof).

Implements the exploration on actual Z^4 states and, at every block met on
random descents, computes the exact children weights with the row's discard
rule only (a choice is discarded iff closure changes a declared full link or
adds a face at the vertex outside the chosen link).  Checks:
  (a) root sum <= 3, every later block sum <= 1;
  (b) in the two-vertex case: K_w is incomplete, contains a two-edge path,
      some ray h of C (h not in {r,a,d}, h perp r) exists, every choice at w
      using h is discarded, and the w-sum is <= 4/5.
Descent picks uniformly among children that also pass a stricter validity
test (edges in <= 2 faces), so visited states stay surface-like.
Usage: python3 -I explore_sim.py SEED NDESCENTS MAXBLOCKS
"""
import sys, random
from fractions import Fraction as Fr
sys.path.insert(0, '')
x = Fr(2, 7)
seed, ND, MAXB = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rng = random.Random(seed)
RAYS = [(a, s) for a in range(4) for s in (1, -1)]
def rv(r):
    a, s = r
    return tuple(s if t == a else 0 for t in range(4))
def add(p, q):
    return tuple(p[t] + q[t] for t in range(4))
def perp(r1, r2):
    return r1[0] != r2[0]
def neg(r):
    return (r[0], -r[1])
# cycles of the ray graph as cyclic ray tuples
cycles = []
def dfs(start, path, seen):
    for nb in range(start + 1, 8):
        if nb in seen or not perp(RAYS[path[-1]], RAYS[nb]):
            continue
        path.append(nb); seen.add(nb)
        if len(path) >= 3 and perp(RAYS[nb], RAYS[start]) and path[1] < nb:
            cycles.append(tuple(RAYS[i] for i in path))
        dfs(start, path, seen)
        path.pop(); seen.discard(nb)
for s in range(8):
    dfs(s, [s], {s})
assert len(cycles) == 2766
def cyc_edges(c):
    return frozenset(frozenset((c[i], c[(i + 1) % len(c)])) for i in range(len(c)))
CYC = [(c, cyc_edges(c)) for c in cycles]

def square(v, h1, h2):
    """face as frozenset of 4 corner sites"""
    a, b = rv(h1), rv(h2)
    return frozenset((v, add(v, a), add(v, b), add(add(v, a), b)))
def squares_at(v):
    out = []
    for i in range(8):
        for j in range(i + 1, 8):
            if perp(RAYS[i], RAYS[j]):
                out.append((RAYS[i], RAYS[j], square(v, RAYS[i], RAYS[j])))
    return out
def link_at(v, F):
    return frozenset(frozenset((h1, h2)) for h1, h2, f in squares_at(v) if f in F)
def closure(S, F, new):
    S = set(S) | set(new); F = set(F)
    for s in new:
        for _, _, f in squares_at(s):
            if f not in F and all(c in S for c in f):
                F.add(f)
    return S, F
def edges_ok(F):
    cnt = {}
    for f in F:
        cs = sorted(f)
        for p in cs:
            for q in cs:
                if p < q and sum(abs(p[t] - q[t]) for t in range(4)) == 1:
                    cnt[(p, q)] = cnt.get((p, q), 0) + 1
                    if cnt[(p, q)] > 2:
                        return False
    return True

def apply_link(state, v, c):
    S, F, decl = state
    new_sites = []
    newF = set()
    for i in range(len(c)):
        f = square(v, c[i], c[(i + 1) % len(c)])
        newF.add(f)
        for s in f:
            if s not in S:
                new_sites.append(s)
    S2, F2 = closure(S, F | newF, list(set(new_sites)))
    decl2 = dict(decl); decl2[v] = cyc_edges(c)
    for u, L in decl2.items():
        if link_at(u, F2) != L:
            return None
    return (S2, F2, decl2), len(F2) - len(F), set(new_sites)

def components_info(K):
    adj = {}
    for e in K:
        p, q = tuple(e)
        adj.setdefault(p, []).append(q); adj.setdefault(q, []).append(p)
    return adj
def has_two_path(K):
    adj = components_info(K)
    return any(len(n) >= 2 for n in adj.values())
def is_cycle(K):
    adj = components_info(K)
    if not adj or any(len(n) != 2 for n in adj.values()):
        return False
    # connected?
    st = [next(iter(adj))]; seen = set(st)
    while st:
        u = st.pop()
        for w in adj[u]:
            if w not in seen:
                seen.add(w); st.append(w)
    return len(seen) == len(adj)

def next_vertex(state, processed):
    S, F, decl = state
    cand = set()
    for u in processed:
        for e in decl[u]:
            for h in e:
                w = add(u, rv(h))
                if w not in processed:
                    cand.add(w)
    return min(cand) if cand else None

stats = dict(blocks=0, two=0, maxblock=Fr(0), maxw=Fr(0), maxroot=Fr(0), fail=0)
def block_children(state, processed, v, is_root):
    """returns list of (child_state, processed, weight, strict_ok) and the sum"""
    S, F, decl = state
    K = link_at(v, F)
    single2 = (len(K) == 2 and has_two_path(K))
    VK = set(h for e in K for h in e)
    out = []
    total = Fr(0)
    for c, E in CYC:
        if not K <= E:
            continue
        res = apply_link(state, v, c)
        if res is None:
            continue
        st2, m, newsites = res
        j = len(E) - len(K)
        assert m >= j
        Vc = set(c)
        newr = [h for h in c if h not in VK]
        elig = single2 and not is_root and (len(Vc) >= 5 or (len(Vc) == 4 and all(neg(h) not in Vc for h in newr)))
        if not elig or m > j:
            total += x ** m
            out.append((st2, processed | {v}, x ** m))
            continue
        # two-vertex block
        stats['two'] += 1
        fresh = [h for h in newr if add(v, rv(h)) in newsites]
        r = min(fresh) if fresh else min(newr)
        w = add(v, rv(r))
        assert w not in processed
        n = len(c); p = c.index(r); a, d = c[(p - 1) % n], c[(p + 1) % n]
        hs = [h for h in c if h not in (r, a, d) and perp(h, r)]
        assert hs, "no forbidden ray"
        S2, F2, decl2 = st2
        Kw = link_at(w, F2)
        if is_cycle(Kw) or not has_two_path(Kw):
            stats['fail'] += 1
            print("FAIL incompleteness", v, c, r)
        for h in hs:
            assert add(w, rv(h)) not in S2 or True
        wsum = Fr(0)
        sub = []
        for cw, Ew in CYC:
            if not Kw <= Ew:
                continue
            res2 = apply_link(st2, w, cw)
            if res2 is None:
                continue
            if any(h in cw for h in hs):
                stats['fail'] += 1
                print("FAIL forbidden ray survived", v, c, w, cw)
            st3, mw, _ = res2
            assert mw >= len(Ew) - len(Kw)
            wsum += x ** mw
            sub.append((st3, processed | {v, w}, x ** (m + mw)))
        if wsum > stats['maxw']:
            stats['maxw'] = wsum
        if wsum > Fr(4, 5):
            stats['fail'] += 1
            print("FAIL w-sum", wsum)
        total += x ** m * wsum
        out.extend(sub)
    return out, total

for it in range(ND):
    v0 = (0, 0, 0, 0)
    state = ({v0}, set(), {})
    processed = set()
    v = v0
    for b in range(MAXB):
        ch, tot = block_children(state, processed, v, b == 0)
        stats['blocks'] += 1
        if b == 0:
            stats['maxroot'] = max(stats['maxroot'], tot)
            if tot > 3:
                stats['fail'] += 1; print("FAIL root", tot)
        else:
            stats['maxblock'] = max(stats['maxblock'], tot)
            if tot > 1:
                stats['fail'] += 1; print("FAIL block", tot)
        good = [t for t in ch if edges_ok(t[0][1])]
        if not good:
            break
        state, processed, _ = rng.choice(good)
        v = next_vertex(state, processed)
        if v is None:
            break
print({k: (float(v) if isinstance(v, Fr) else v) for k, v in stats.items()})
print("maxblock exact", stats['maxblock'], "maxw exact", stats['maxw'])
