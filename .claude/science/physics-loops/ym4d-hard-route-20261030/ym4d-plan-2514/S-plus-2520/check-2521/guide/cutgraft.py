#!/usr/bin/env python3
# GUIDE ONLY (not a proof step): exhaustive enumeration test of the cut-and-graft
# correspondence claimed in INPUT (N), lines 271-279:
#   { (sector sigma of Gamma, antichain A of non-root nodes) }
#     <->  { (S, sector tau of Gamma/S, one sector rho_gamma of each gamma in S) }
# S = set of pairwise vertex-disjoint, proper, connected, nonempty edge subgraphs.
# A sector is a recursive choice of one edge in each remaining connected piece;
# it is stored as its parent map (edge -> parent edge or -1).
import itertools, sys

def edge_components(edges, ids):
    """edge-connected components of the edge-id set `ids` (lists of ids)."""
    ids = list(ids); comps = []; left = set(ids)
    while left:
        e = min(left); comp = {e}; verts = set(edges[e]); grew = True
        while grew:
            grew = False
            for f in list(left - comp):
                if edges[f][0] in verts or edges[f][1] in verts:
                    comp.add(f); verts.update(edges[f]); grew = True
        comps.append(sorted(comp)); left -= comp
    return comps

def sectors(edges, ids, parent=-1):
    """all recursive deletion sectors of the connected edge set ids, as dicts."""
    ids = list(ids)
    if not ids:
        return [dict()]
    out = []
    for e in ids:
        rest = [f for f in ids if f != e]
        comps = edge_components(edges, rest)
        subs = [sectors(edges, c, e) for c in comps]
        for combo in itertools.product(*subs):
            d = {e: parent}
            for c in combo: d.update(c)
            out.append(d)
    return out

def ancestors(pm, e):
    a = []; 
    while pm[e] != -1:
        e = pm[e]; a.append(e)
    return a

def subtree(pm, a):
    return sorted(e for e in pm if e == a or a in ancestors(pm, e))

def left_objects(edges):
    E = list(range(len(edges))); objs = []
    for pm in sectors(edges, E):
        nonroot = [e for e in E if pm[e] != -1]
        for r in range(len(nonroot) + 1):
            for A in itertools.combinations(nonroot, r):
                if all(a not in ancestors(pm, b) and b not in ancestors(pm, a)
                       for a, b in itertools.combinations(A, 2)):
                    objs.append((pm, A))
    return objs

def connected(edges, ids):
    return len(ids) > 0 and len(edge_components(edges, ids)) == 1

def verts(edges, ids):
    s = set()
    for e in ids: s.update(edges[e])
    return s

def spinneys(edges):
    """all sets S of pairwise vertex-disjoint proper connected nonempty edge subsets."""
    E = list(range(len(edges)))
    parts = [c for r in range(1, len(E)) for c in itertools.combinations(E, r) if connected(edges, c)]
    out = [()]
    def rec(start, chosen, used):
        for i in range(start, len(parts)):
            v = verts(edges, parts[i])
            if not (v & used):
                out.append(chosen + (parts[i],)); rec(i + 1, chosen + (parts[i],), used | v)
    rec(0, (), set())
    return out

def quotient(edges, S):
    """edges of Gamma/S as dict id -> (u,v), contracted vertices renamed."""
    ren = {}
    for k, g in enumerate(S):
        for v in verts(edges, g): ren[v] = ('c', k)
    inside = set(e for g in S for e in g)
    return {e: (ren.get(edges[e][0], edges[e][0]), ren.get(edges[e][1], edges[e][1]))
            for e in range(len(edges)) if e not in inside}

def key(pm): return tuple(sorted(pm.items()))

def right_objects(edges):
    out = []
    for S in spinneys(edges):
        q = quotient(edges, S)
        qids = sorted(q)
        # sectors of the quotient, computed on a relabelled edge list
        qedges = {e: q[e] for e in qids}
        taus = sectors(qedges, qids)
        Ssorted = tuple(sorted(S))          # canonical order of the parts (same as to_right)
        rhos = [sectors(edges, list(g)) for g in Ssorted]
        for tau in taus:
            for combo in itertools.product(*rhos):
                out.append((Ssorted, key(tau), tuple(key(r) for r in combo)))
    return out

def to_right(edges, pm, A):
    S = tuple(sorted(tuple(subtree(pm, a)) for a in A))
    inside = set(e for g in S for e in g)
    tau = {e: pm[e] for e in pm if e not in inside}
    rhos = []
    for g in S:
        root = [e for e in g if pm[e] not in g][0]
        rhos.append(key({e: (pm[e] if e != root else -1) for e in g}))
    return (S, key(tau), tuple(rhos))

GRAPHS = {
 'theta (3 parallel edges)':            [(0,1),(0,1),(0,1)],
 'triangle + doubled edge':             [(0,1),(1,2),(0,2),(0,1)],
 'double edge + self-loop':             [(0,1),(0,1),(0,0)],
 'dumbbell (two self-loops, bridge)':   [(0,0),(0,1),(1,1)],
 'two bubbles in a chain':              [(0,1),(0,1),(1,2),(1,2)],
 'bubble chain with bridge':            [(0,1),(0,1),(1,2),(2,3),(2,3)],
 'K4 minus an edge':                    [(0,1),(1,2),(2,3),(3,0),(0,2)],
 'theta with a subdivided edge':        [(0,1),(0,1),(0,2),(2,1)],
 'four parallel edges':                 [(0,1),(0,1),(0,1),(0,1)],
 'K4':                                  [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)],
 'sunset with tadpole':                 [(0,1),(0,1),(0,1),(1,1)],
}
ok = True
for name, edges in GRAPHS.items():
    L = left_objects(edges)
    R = right_objects(edges)
    img = [to_right(edges, pm, A) for pm, A in L]
    Rset = set(R)
    inj = len(set(img)) == len(img)
    into = all(x in Rset for x in img)
    onto = set(img) == Rset and len(R) == len(Rset)
    nsec = len(sectors(edges, list(range(len(edges)))))
    print(f"{name:36s} E={len(edges)} sectors={nsec:5d} left={len(L):6d} right={len(R):6d} "
          f"injective={inj} into={into} onto={onto}")
    ok = ok and inj and into and onto
print("ALL AGREE" if ok else "MISMATCH FOUND")
sys.exit(0 if ok else 1)
