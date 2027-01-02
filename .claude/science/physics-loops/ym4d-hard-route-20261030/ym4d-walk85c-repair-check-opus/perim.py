"""Own test of the 12/13 independent-perimeter argument (row 2186) on small even tori, own colour code."""
import sys, itertools, random
from collections import defaultdict
sys.path.insert(0, '.')
from geom import colour, selected, sides
random.seed(7)

def sel_axes(v): return tuple(i for i in range(4) if colour(v, i) < 2)

def run(Ls, trials=3):
    def norm(p): return tuple(c % L for c, L in zip(p, Ls))
    def nlink(l): return (norm(l[0]), l[1])
    sites = list(itertools.product(*[range(L) for L in Ls]))
    col = {}
    for v in sites:
        i, j = sel_axes(v)
        m = defaultdict(int)
        for di in (0, -1):
            for dj in (0, -1):
                c = list(v); c[i] += di; c[j] += dj
                a, b = min(i, j), max(i, j)
                from geom import plaquette_sides
                for s in plaquette_sides(tuple(c), a, b):
                    s = nlink(s)
                    if not selected(s): m[s] += 1
        col[v] = frozenset(s for s, k in m.items() if k % 2)
        assert len(col[v]) == 8
    # incidence: each complementary link in exactly 4 perimeters
    inc = defaultdict(list)
    for v, B in col.items():
        for s in B: inc[s].append(v)
    assert set(len(x) for x in inc.values()) == {4}, Counter
    rows = {s: n for n, s in enumerate(inc)}
    vec = {v: sum(1 << rows[s] for s in B) for v, B in col.items()}
    def rank(vs):
        basis = {}
        r = 0
        for x in vs:
            while x:
                h = x.bit_length() - 1
                if h in basis: x ^= basis[h]
                else: basis[h] = x; r += 1; break
        return r
    full = rank(vec.values())
    # type pairing from own geometry: incidence (a,j) -> partner type via w = v + e_i + e_j - e_k
    def tmod(v): return tuple(c % 2 for c in v)
    types = list(itertools.product((0, 1), repeat=4))
    partner = {}
    for a in types:
        i0, j0 = sel_axes(a)
        for j in (i0, j0):
            i = i0 if j == j0 else j0
            s = list(a); s[i] += 1; s = tuple(s)   # s = v + e_i; the j-link at s
            assert not selected((s, j))
            t = list(s); t[j] += 1; t = tuple(t)
            ks = [k for k in range(4) if k != j and set(sel_axes(tuple(t[m] + (1 if m == k else 0) for m in range(4)))) == {j, k}]
            assert len(ks) == 1 and ks[0] != i
            k = ks[0]
            w = list(a); w[i] += 1; w[j] += 1; w[k] -= 1
            partner[(a, j)] = (tmod(w), j)
    for key, val in partner.items():
        assert partner[val] == key and val[0] != key[0]
    # orient cycles of the degree-two multigraph on types
    out_axis = {}
    seen = set()
    for a in types:
        if a in out_axis: continue
        cur, ax = a, sel_axes(a)[0]
        while cur not in out_axis:
            out_axis[cur] = ax
            b, jj = partner[(cur, ax)]
            other = [x for x in sel_axes(b) if x != jj][0]
            cur, ax = b, other
    res = []
    for _ in range(trials):
        level = {a: random.randrange(Ls[out_axis[a]]//2) for a in types}
        kept = [v for v in sites if (v[out_axis[tmod(v)]] // 2) != level[tmod(v)]]
        res.append((len(kept), rank([vec[v] for v in kept])))
    return len(sites), full, res

for Ls in ((4, 4, 4, 4), (4, 6, 4, 8), (6, 6, 6, 6), (8, 4, 6, 4)):
    n, full, res = run(Ls)
    print(Ls, 'patches', n, 'rank of all perimeters', full, ' (kept, rank) after one-slice erasure:', res)
