# Own enumeration of round 1's walk counts on the selected-link graph G of (Z/8)^3
# (cmtex-slice.md L552-L557, first row of the table, and the B_* arithmetic at v = 6/25).
# Exact integers and fractions.
from fractions import Fraction as Fr
L = 8
def add(v, i, sg):
    w = list(v); w[i] = (w[i]+sg) % L; return tuple(w)
def link(v, i):            # link from v to v+e_i, canonical id
    return (v, i)
def selected(lk):
    v, i = lk
    j, k = [a for a in range(3) if a != i]
    return (v[j] % 2) != (v[k] % 2)
sites = [(x,y,z) for x in range(L) for y in range(L) for z in range(L)]
faces = []                 # (selected pair, frozenset of unselected links)
for v in sites:
    for i in range(3):
        for j in range(i+1,3):
            ls = [link(v,i), link(add(v,i,1),j), link(add(v,j,1),i), link(v,j)]
            sel = [l for l in ls if selected(l)]; uns = [l for l in ls if not selected(l)]
            assert len(sel) == 2 and len(uns) == 2
            faces.append((tuple(sel), frozenset(uns)))
print("faces:", len(faces), " selected links:", len({l for f in faces for l in f[0]}))
adj = {}
for fi,(sel,uns) in enumerate(faces):
    a, b = sel
    adj.setdefault(a, []).append((b, fi)); adj.setdefault(b, []).append((a, fi))
assert all(len(x) == 4 for x in adj.values())
# simple graph? no two faces join the same pair
for a in adj: assert len({b for b,_ in adj[a]}) == 4
def count(f0, m):
    (a, b), _ = faces[f0]
    tot = 0; zero = 0
    # words e_1..e_m, e_1 = f0 traversed a->b; non-backtracking incl. the closing transition
    def dfs(node, last, depth, mark):
        nonlocal tot, zero
        if depth == m:
            if node == a and last != f0:
                tot += 1
                if not mark: zero += 1
            return
        for nb_, fi in adj[node]:
            if fi == last: continue
            dfs(nb_, fi, depth+1, mark ^ faces[fi][1])
    dfs(b, f0, 1, faces[f0][1])
    return tot, zero
res = {}
for m in (4,6,8,10):
    vals = {count(f0, m) for f0 in (0, 1, 2, 777, 1500)}
    assert len(vals) == 1, vals
    res[m] = vals.pop()
    print("cyclic non-backtracking words of length %d through a prescribed first arc: %d, with zero mark: %d" % (m, res[m][0], res[m][1]))
c = [res[m][0] for m in (4,6,8,10)]; c0 = [res[m][1] for m in (4,6,8,10)]
def D(j, cs):   # round 1's D_j with c_{2i}, i = 2..j-1
    return 3**j + 2*sum((j-i)*3**(j-1-i)*4*cs[i-2] for i in range(2, j))
print("D_6 base:", D(6, c), " D_6 lifted:", D(6, c0))
v = Fr(6,25); d = 1-9*v*v
A = v**4 + 2*v**6 + c[2]*v**8 + c[3]*v**10 + D(6,c)*v**12/d
Z = c0[1]*v**6 + c0[2]*v**8 + c0[3]*v**10 + D(6,c0)*v**12/d
J = 4*v**4 + 16*(c[2]*v**8 + c[3]*v**10 + D(6,c0)*v**12/d)
B = 4*Z + 4*A*J/(1-16*A)
print("at v=6/25: A=%.7f Z=%.7f J=%.6f 16A=%.5f B_*=%.7f  (round 1: B_*(0.24) < 0.0024)" % (float(A), float(Z), float(J), float(16*A), float(B)), B < Fr(24,10000))
