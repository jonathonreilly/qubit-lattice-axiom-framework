"""Structure checks of the projected graph on side 6 (item 1, graph description)."""
import sys
from graph import build, adjacency_lists

N = 6
G = build(N)
lid, add, sites = G['lid'], G['add'], G['sites']

def node_desc(l):
    s, i = divmod(l, 4)
    z = sites[s]
    if sum(z) % 2 == 0:
        return (z, i, +1)
    return (add(z, i), i, -1)

def link_from(E, i, sg):
    # link with even endpoint E along axis i, ray sign sg
    if sg == 1:
        return lid(E, i)
    return lid(add(E, i, -1), i)

ok = True
for pi in (0, 1):
    adj = adjacency_lists(G, pi)
    deg = {len(v) for v in adj.values()}
    simple = all(len({w for w, _ in v}) == len(v) for v in adj.values())
    print('pair', pi, 'nodes', len(adj), 'degrees', deg, 'simple', simple)
    for l, nb in adj.items():
        E, i, sg = node_desc(l)
        O = add(E, i, sg)  # odd endpoint
        exp = set()
        for s2 in (1, -1):
            exp.add(link_from(E, i ^ 1, s2))          # both rays of axis i^1 at even endpoint
            # both rays of axis i^2 at odd endpoint: link from O along +-e_{i^2}
            if s2 == 1:
                exp.add(lid(O, i ^ 2))
            else:
                exp.add(lid(add(O, i ^ 2, -1), i ^ 2))
            # parallel translates along i^3
            s, _ = divmod(l, 4)
            exp.add(lid(add(sites[s], i ^ 3, s2), i))
        got = {w for w, _ in nb}
        if got != exp:
            ok = False
            print('MISMATCH', l, node_desc(l)); break
print('neighbour description (i^1 at even end, i^2 at odd end, parallel along i^3):', ok)

# D4 translation invariance of the union graph
uadj = adjacency_lists(G, None)
eset = {(min(u, v), max(u, v)) for (u, v, p, pi) in G['edges']}
def trans(l, t):
    s, i = divmod(l, 4)
    z = sites[s]
    w = tuple((z[j] + t[j]) % N for j in range(4))
    return lid(w, i)
inv = True
for t in [(1, 1, 0, 0), (1, 0, 1, 0), (1, 0, 0, 1), (0, 1, 1, 0), (2, 0, 0, 0)]:
    for (u, v) in list(eset)[:]:
        a, b = trans(u, t), trans(v, t)
        if (min(a, b), max(a, b)) not in eset:
            inv = False; break
print('union graph invariant under even-site translations:', inv)
# colour shift under t=e_a+e_b is uniform J(a^b)
from graph import colour
unif = True
for a in range(4):
    for b in range(4):
        if a == b: continue
        t = [0]*4; t[a] += 1; t[b] += 1
        for z in sites[:200]:
            for i in range(4):
                w = tuple((z[j]+t[j]) % N for j in range(4))
                if colour(w, i) ^ colour(z, i) != [0,2,3,1][a ^ b]:
                    unif = False
print('uniform colour shift J(a^b) under e_a+e_b:', unif)
