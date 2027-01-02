import math
from collections import defaultdict

# 1. Analyze the exact branching inequality for corner-DFS and edge-closure DFS!
# Suppose at each step we pop an open edge e_1 at the lexicographically largest vertex v_max of partial boundary.
# Case A (no duplicate open edge at e_1): e_1 and e_2 at v_max are perpendicular!
#   - 1 corner plaquette p(e_1, e_2): adds 1 face (z), removes 2 open edges (e_1, e_2) and adds 2 new open edges -> Delta L = 0!
#   - 4 non-corner plaquettes: adds 1 face (z), Delta L = +2 -> 4 z x^2!
#   Wait: What if we pick ANY edge e_1 that ALREADY has a duplicate open edge on the boundary (Case B) BEFORE picking a Case A corner?!
#   In Case B (edge e_1 has a duplicate open edge ALREADY in the boundary queue):
#   - Option 0: pair them! Adds 0 faces, Delta L = -2 -> x^{-2}!
#   - Option 1..4: add one of the 4 other plaquettes at e_1 (not the partner's face, since distinct plaquettes!) -> wait: at most 4 new plaquettes (or if corner, 1 with Delta L=0 and 3 with Delta L=+2!).
#   WAIT A SECOND! Check the generating function condition for Case A AND Case B:
#     Case A: z + 4 z x^2 <= 1  (wait: NO! When you replace 1 corner by 0 net edges, that's z * x^0 <= 1!)
#     Case B: x^{-2} + 4 z x^2 <= 1  (or with corner: x^{-2} + z + 3 z x^2 <= 1!)
#   WAIT A MINUTE! Let's solve BOTH systems!

def solve_dfs_bound(mode):
    best_z = 0.0
    for i in range(1, 10000):
        x = 1.0 + i * 0.001
        if mode == "naive":
            # Case A (no dup): 5 z x^2 <= 1
            # Case B (dup): x^{-2} + 4 z x^2 <= 1
            zA = 1.0 / (5.0 * x**2)
            zB = (1.0 - x**(-2)) / (4.0 * x**2)
            z = min(zA, zB)
        elif mode == "corner_A_only":
            # Case A (v_max corner): z + 4 z x^2 <= 1
            # Case B (dup): x^{-2} + 4 z x^2 <= 1
            zA = 1.0 / (1.0 + 4.0 * x**2)
            zB = (1.0 - x**(-2)) / (4.0 * x**2)
            z = min(zA, zB)
        elif mode == "corner_AB":
            # Case A (v_max corner): z + 4 z x^2 <= 1
            # Case B (dup, which ALSO has a neighbor edge at one endpoint? Wait: if dup is NOT at v_max, its neighbors might be collinear!)
            # So Case B without corner is x^{-2} + 4 z x^2 <= 1.
            # What if we ALWAYS work at v_max (where if e_1=e_2 it's a 180-deg hairpin = dup!)?
            # At v_max, if e_1=e_2 (hairpin): closing removes 2 edges (x^{-2}), opening adds 1 of 4 other faces (4 z x^2).
            zA = 1.0 / (1.0 + 4.0 * x**2)
            zB = (1.0 - x**(-2)) / (4.0 * x**2)
            z = min(zA, zB)
        if z > best_z:
            best_z = z
            best_x = x
    return best_z, best_x

for m in ["naive", "corner_A_only"]:
    z, x = solve_dfs_bound(m)
    print(f"Mode {m:15s}: max z = {z:.6f} (mu = {1/z:.4f}) at x = {x:.4f}")

# WAIT A SECOND! Why did BOTH give z <= 0.0625 (mu >= 16)?!
# Check: x^{-2} + 4 z x^2 <= 1 has max z = 1/16 at x^2 = 2!
# Because 4 z x^2 <= 1 - x^{-2} => z <= (1 - x^{-2}) / (4 x^2) = (u - 1)/(4 u^2) whose max over u is 1/16 at u=2!
# AH!! Look at WHY:
# If at a duplicate edge (Case B), you allow BOTH closing (weight 1, Delta L = -2) AND opening 4 new faces (weight 4 z, Delta L = +2),
# then the quadratic inequality u^{-1} + 4 z u <= 1 AUTOMATICALLY forces z <= 1/16!

# NOW CHECK: WHAT IS THE *TRUE* EXACT COUNT OF CLOSED MOD-2 2-CYCLES IN Z^4 OF SIZE F = 6, 8, 10, 12?!
# Let's enumerate connected closed mod-2 plaquette 2-cycles in Z^4 containing p_0 = ((0,0,0,0), (0,1))!
# Each plaquette is (x0, x1, x2, x3, d1, d2) with d1 < d2.
# Each edge is (x0, x1, x2, x3, d).
def plaq_edges(p):
    x0, x1, x2, x3, d1, d2 = p
    pt = [x0, x1, x2, x3]
    p1 = list(pt); p1[d1] += 1
    p2 = list(pt); p2[d2] += 1
    return (
        (x0, x1, x2, x3, d1),
        (p1[0], p1[1], p1[2], p1[3], d2),
        (p2[0], p2[1], p2[2], p2[3], d1),
        (x0, x1, x2, x3, d2),
    )

def edge_plaqs(e):
    x0, x1, x2, x3, d = e
    res = []
    for d2 in range(4):
        if d2 == d:
            continue
        a, b = (d, d2) if d < d2 else (d2, d)
        # +d2 direction
        res.append((x0, x1, x2, x3, a, b))
        # -d2 direction
        pt = [x0, x1, x2, x3]
        pt[d2] -= 1
        res.append((pt[0], pt[1], pt[2], pt[3], a, b))
    return res

# Exact DFS enumeration of closed mod-2 2-cycles S containing p0 with |S| <= max_F!
# Maintain S (frozenset of plaquettes), odd_edges (set of edges currently having odd degree in S),
# and forbidden plaquettes (for canonical deduplication: when we branch on an odd edge e, we pick a subset of
# incident plaquettes of odd size, OR pick one plaquette to add and forbid it in the "not chosen" branch!).
# Wait: even simpler! To enumerate every closed mod-2 set S containing p0 of size <= max_F ONCE:
# At each step:
#   If odd_edges is empty:
#     Record S! (Wait: could S have additional components or extra cycles sharing an edge? We only want edge-connected!)
#     To also find larger connected S containing this S, we could branch, OR just note that if we want ALL
#     edge-connected closed S of size <= 12:
#     If odd_edges is empty, a minimal cycle is closed. Could a larger edge-connected closed S contain a proper closed subset?
#     YES! (e.g., two cubes sharing an edge, F=12!).
#     So first let's count ALL minimal (no proper closed subset) AND all edge-connected closed S up to F=12!
p0 = (0, 0, 0, 0, 0, 1)
found = defaultdict(set)

def dfs_closed(S, odd_edges, forbidden, max_F):
    if not odd_edges:
        found[len(S)].add(frozenset(S))
        # Also allow attaching a new plaquette sharing an edge with S (for non-minimal connected cycles like 2 cubes sharing an edge)
        if len(S) + 6 <= max_F:
            # Find all edges of S
            e_set = set()
            for p in S:
                for e in plaq_edges(p):
                    e_set.add(e)
            cand = sorted({p for e in e_set for p in edge_plaqs(e) if p not in S and p not in forbidden})
            for idx, p in enumerate(cand):
                new_forb = forbidden | set(cand[:idx+1])
                new_odd = set(plaq_edges(p))
                dfs_closed(S | {p}, new_odd, new_forb, max_F)
        return
    # Lower bound on remaining faces needed to close odd_edges:
    # Each added face can close at most 4 odd edges -> need at least ceil(|odd_edges|/4) faces!
    rem = max_F - len(S)
    if len(odd_edges) > 4 * rem:
        return
    # Pick the odd edge with the FEWEST available (non-S, non-forbidden) incident plaquettes! (MRV heuristic!)
    best_e = None
    best_cands = None
    for e in odd_edges:
        cands = [p for p in edge_plaqs(e) if p not in S and p not in forbidden]
        if best_cands is None or len(cands) < len(best_cands):
            best_e = e
            best_cands = cands
            if len(best_cands) <= 1:
                break
    if not best_cands:
        return
    # At least one plaquette from best_cands MUST be added to make deg(best_e) even!
    # Branch on the first plaquette in best_cands that is included in S:
    for idx, p in enumerate(best_cands):
        new_forb = forbidden | set(best_cands[:idx])
        new_odd = odd_edges ^ set(plaq_edges(p))
        dfs_closed(S | {p}, new_odd, new_forb, max_F)

dfs_closed({p0}, set(plaq_edges(p0)), set(), 12)
print("\nExact counts of edge-connected closed mod-2 2-cycles S through p0 in Z^4:")
for F in sorted(found.keys()):
    cnt = len(found[F])
    print(f"  F = {F:2d}: count = {cnt:8d}  (count^(1/F) = {cnt**(1.0/F):.4f})")
