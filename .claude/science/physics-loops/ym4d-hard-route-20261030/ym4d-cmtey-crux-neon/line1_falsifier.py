import math
import numpy as np
from collections import defaultdict
from itertools import product

# --- Helper: exact modified Bessel I_k(beta) via series ---
def bessel_I(k, beta, terms=40):
    s = 0.0
    for m in range(terms):
        s += (beta / 2.0) ** (2 * m + k) / (math.factorial(m) * math.factorial(m + k))
    return s

def rk(k, beta):
    return bessel_I(k, beta) / bessel_I(1, beta)

# --- Helper: exact S^3 Wick pairing evaluator for a 2-complex ---
# A 2-complex is given by a list of oriented faces: each face is a list of (edge_id, sign in {+1, -1}).
# Wait: each face f has trace tr(U_{e_1}^{s_1} ... U_{e_L}^{s_L}).
# Note: in SU(2), U = sum_{a=0}^3 u_a E_a, U^{-1} = sum_{a=0}^3 u_a E_a^{-1}
# where E_0 = I, E_1 = i sigma_1, E_2 = i sigma_2, E_3 = i sigma_3.
# Contracting two occurrences of edge e:
#   (1/4) sum_a (E_a)_{pq} (E_a^{-1})_{rs} = (1/2) delta_{ps} delta_{qr}
#   (1/4) sum_a (E_a)_{pq} (E_a)_{rs}      = (1/2) eps_{pr} eps_{qs}, where eps = [[0,1],[-1,0]].
# Let's verify BOTH by direct matrix contraction AND by topological Euler characteristic + crosscap sign!

E_mats = [
    np.array([[1, 0], [0, 1]], dtype=complex),
    np.array([[0, 1j], [1j, 0]], dtype=complex),
    np.array([[0, 1], [-1, 0]], dtype=complex),
    np.array([[1j, 0], [0, -1j]], dtype=complex),
]
E_inv = [m.conj().T for m in E_mats]

def exact_tensor_contract_one_pairing(faces, pairing):
    """
    Compute the exact matrix-index contraction of prod_{f in faces} (2 * tr(U_f))
    for ONE pairing, using (1/4) sum_a E_a^{s1} (x) E_a^{s2} on every paired edge,
    multiplied by prod_e (2^m / (m+1)!).
    Here 'faces' is list of list of (edge_id, sign).
    'pairing' is a dict mapping (face_idx, pos_in_face) -> (face_idx2, pos2).
    """
    # Actually, let's build the exact topological gluing (half-edge / corner graph)
    # and ALSO do exact tensor contraction on small cases!
    # For each face f of length L, its trace has L edges:
    # Matrix of face f is prod_{p=0}^{L-1} (M_{f,p})_{i_p, i_{p+1}}
    # When (f1, p1) with sign s1 is paired with (f2, p2) with sign s2:
    # If s1 != s2 (opposite orientation): (1/4) sum E^{s1}_{a,b} E^{s2}_{c,d} = (1/2) delta_{a,d} delta_{b,c}
    # If s1 == s2 (same orientation):     (1/4) sum E^{s1}_{a,b} E^{s2}_{c,d} = (1/2) eps_{a,c} eps_{b,d}
    # Wait: check E_a^{-1} (x) E_a^{-1} as well!
    # E_0^{-1}=I, E_k^{-1}=-E_k, so sum E_a^{-1} (x) E_a^{-1} = sum E_a (x) E_a = 2 eps (x) eps!
    # Wait: let's check sign of eps_{ac} eps_{bd}:
    # I (x) I - sum sigma_k (x) sigma_k:
    # (0,0;0,0): 1 - 1 = 0.
    # (0,1;1,0): 0 - (1 + 1) = -2? Wait! Let's check numerically right here!
    pass

# Verify the exact 2-tensor identities numerically FIRST!
T_opp = sum(np.einsum('ab,cd->abcd', E_mats[a], E_inv[a]) for a in range(4)) / 4.0
T_same_plus = sum(np.einsum('ab,cd->abcd', E_mats[a], E_mats[a]) for a in range(4)) / 4.0
T_same_minus = sum(np.einsum('ab,cd->abcd', E_inv[a], E_inv[a]) for a in range(4)) / 4.0
eps = np.array([[0, 1], [-1, 0]], dtype=complex)
err_opp = np.max(np.abs(T_opp - 0.5 * np.einsum('ad,bc->abcd', np.eye(2), np.eye(2))))
err_sp = np.max(np.abs(T_same_plus - 0.5 * np.einsum('ac,bd->abcd', eps, eps)))
err_sm = np.max(np.abs(T_same_minus - 0.5 * np.einsum('ac,bd->abcd', eps, eps)))
print(f"Tensor check: err_opp={err_opp:.2e}, err_same+={err_sp:.2e}, err_same-={err_sm:.2e}")

def eval_pairing_via_corners(faces, pairing_list):
    """
    Exact evaluation of prod_f (2 * tr(U_f)) contracted by pairing_list (list of ((f1,p1),(f2,p2))).
    Each face f of length L has L corners (f, 0), ..., (f, L-1), where edge (f,p) goes from corner (f,p) to corner (f,(p+1)%L).
    In the matrix product M_0 M_1 ... M_{L-1}, edge (f,p) has left index = corner(f,p) and right index = corner(f,(p+1)%L).
    Each paired edge ((f1,p1), (f2,p2)) connects:
      - If s1 != s2: left1 -- right2 (weight delta), right1 -- left2 (weight delta), factor 1/2.
      - If s1 == s2: left1 -- left2 (weight eps(left1, left2)), right1 -- right2 (weight eps(right1, right2)), factor 1/2.
    WAIT: every corner (f, c) has degree 2 in this corner-wire graph (one wire from edge c-1's right, one from edge c's left)!
    So the corner-wire graph decomposes into disjoint CYCLES!
    Each cycle of length K with product of I and eps (and eps^T = -eps) has trace:
      tr(I) = 2, tr(eps) = 0? WAIT: can a cycle have an ODD number of eps matrices?!
      Let's compute tr(prod of M_i) around EVERY cycle!
    """
    # Build corner graph: each corner node is (f, c).
    # Each edge p of face f uses (f, p) as left and (f, (p+1)%L) as right.
    adj = defaultdict(list)
    for (f1, p1), (f2, p2) in pairing_list:
        L1 = len(faces[f1])
        L2 = len(faces[f2])
        s1 = faces[f1][p1][1]
        s2 = faces[f2][p2][1]
        l1, r1 = (f1, p1), (f1, (p1 + 1) % L1)
        l2, r2 = (f2, p2), (f2, (p2 + 1) % L2)
        if s1 != s2:
            # delta(l1, r2) * delta(r1, l2)
            adj[l1].append((r2, np.eye(2)))
            adj[r2].append((l1, np.eye(2)))
            adj[r1].append((l2, np.eye(2)))
            adj[l2].append((r1, np.eye(2)))
        else:
            # eps(l1, l2) * eps(r1, r2)
            # Going l1 -> l2 applies eps; going l2 -> l1 applies eps^T = -eps
            adj[l1].append((l2, eps))
            adj[l2].append((l1, eps.T))
            adj[r1].append((r2, eps))
            adj[r2].append((r1, eps.T))

    # Every node has degree 2 (counting self-loops as degree 2!).
    # Wait: handle self-loops and parallel edges carefully by indexing the wires!
    wires = []
    node_wires = defaultdict(list)
    for (f1, p1), (f2, p2) in pairing_list:
        L1 = len(faces[f1])
        L2 = len(faces[f2])
        s1 = faces[f1][p1][1]
        s2 = faces[f2][p2][1]
        l1, r1 = (f1, p1), (f1, (p1 + 1) % L1)
        l2, r2 = (f2, p2), (f2, (p2 + 1) % L2)
        if s1 != s2:
            w1 = (l1, r2, np.eye(2))
            w2 = (r1, l2, np.eye(2))
        else:
            w1 = (l1, l2, eps)
            w2 = (r1, r2, eps)
        for w in (w1, w2):
            wid = len(wires)
            wires.append(w)
            node_wires[w[0]].append((wid, 0))
            node_wires[w[1]].append((wid, 1))

    visited_wires = set()
    val = (2.0 ** len(faces)) * (0.5 ** len(pairing_list))
    n_cycles = 0
    for wid in range(len(wires)):
        if wid in visited_wires:
            continue
        n_cycles += 1
        cur_w = wid
        cur_dir = 0 # traverse from end 0 to end 1
        M = np.eye(2, dtype=complex)
        while True:
            visited_wires.add(cur_w)
            u, v, mat = wires[cur_w]
            if cur_dir == 0:
                M = M @ mat
                nxt_node = v
                in_end = 1
            else:
                M = M @ mat.T
                nxt_node = u
                in_end = 0
            # find the other wire incident to nxt_node
            inc = node_wires[nxt_node]
            assert len(inc) == 2
            if inc[0] == (cur_w, in_end):
                nxt_w, nxt_end = inc[1]
            else:
                nxt_w, nxt_end = inc[0]
            if nxt_w == wid:
                break
            cur_w, cur_dir = nxt_w, nxt_end
        val *= np.trace(M).real
    # Also compute topological Euler char and number of components of the glued surface!
    # V = n_cycles, E = len(pairing_list), F = len(faces), chi = V - E + F!
    chi = n_cycles - len(pairing_list) + len(faces)
    return val, chi, n_cycles

# --- TEST F1(e): Non-orientable surfaces! ---
# 1) RP^2: 1 face with 2 edges, both same edge e with same orientation: U_e U_e -> tr(U^2), 2*int tr(U^2) = -2!
faces_rp2 = [[(0, +1), (0, +1)]]
val_rp2, chi_rp2, V_rp2 = eval_pairing_via_corners(faces_rp2, [((0,0), (0,1))])
print(f"F1(e1) RP^2 (1 face, tr(U^2)): formula={val_rp2}, chi={chi_rp2}, expected=-2.0 (2^1 * (-1))")

# 2) Klein bottle: 1 face of length 4: U_0 U_1 U_0^{-1} U_1 -> int 2 tr(U_0 U_1 U_0^{-1} U_1) dU_0 dU_1
# Exact: int tr(U_0 U_1 U_0^{-1} U_1) dU_0 = (1/2) tr(U_1)^2 -> int (1/2) chi_2(U_1)^2 dU_1 = 1/2 -> times 2 = +1!
# Wait: what about 2*tr(U_0 U_1 U_0 U_1^{-1})? Same, +1! (chi = 0, 2^0 = 1!)
faces_klein = [[(0, +1), (1, +1), (0, -1), (1, +1)]]
val_klein, chi_klein, V_klein = eval_pairing_via_corners(faces_klein, [((0,0),(0,2)), ((0,1),(0,3))])
print(f"F1(e2) Klein bottle (1 face): formula={val_klein}, chi={chi_klein}, expected=+1.0 (2^0)")

# 3) Torus: 1 face of length 4: U_0 U_1 U_0^{-1} U_1^{-1} -> 2 * int tr([U_0, U_1]) = 2 * (1/2) * int tr(U_1)tr(U_1^{-1}) = +1!
faces_torus = [[(0, +1), (1, +1), (0, -1), (1, -1)]]
val_torus, chi_torus, V_torus = eval_pairing_via_corners(faces_torus, [((0,0),(0,2)), ((0,1),(0,3))])
print(f"F1(e3) Torus (1 face): formula={val_torus}, chi={chi_torus}, expected=+1.0 (2^0)")

# 4) CHECK A SUBTLE NON-ORIENTABLE CASE: 1 face with U_0 U_1 U_0 U_1? No, (U_0 U_1)^2 has int tr((U_0 U_1)^2) = int tr(V^2) = -1, times 2 = -2 (RP^2 again!).
# WAIT: What about a genus-1 + 1-crosscap surface (chi = -1, expected -1/2)?
# Face: U_0 U_1 U_0^{-1} U_1^{-1} U_2 U_2 -> int tr([U_0,U_1] U_2^2):
# First int U_0: (1/2) tr(U_1) tr(U_1^{-1} U_2^2). Int U_1: (1/2)(1/2) tr(U_2^2). Int U_2: (1/4)(-1) = -1/4. Times 2 = -1/2!
faces_chi_m1 = [[(0,+1),(1,+1),(0,-1),(1,-1),(2,+1),(2,+1)]]
val_m1, chi_m1, _ = eval_pairing_via_corners(faces_chi_m1, [((0,0),(0,2)), ((0,1),(0,3)), ((0,4),(0,5))])
print(f"F1(e4) T^2 # RP^2 (chi=-1): formula={val_m1}, chi={chi_m1}, expected=-0.5 (-2^-1)")

# --- Helper: generate all pairings of a list of 2m items ---
def all_pairings(items):
    if not items:
        yield []
        return
    first = items[0]
    for i in range(1, len(items)):
        pair = (first, items[i])
        rest = items[1:i] + items[i+1:]
        for sub in all_pairings(rest):
            yield [pair] + sub

def exact_wick_integral(faces):
    """Exact sum over all global pairings."""
    edge_occ = defaultdict(list)
    for fi, f in enumerate(faces):
        for pi, (eid, s) in enumerate(f):
            edge_occ[eid].append((fi, pi))
    edge_ids = sorted(edge_occ.keys())
    edge_pairings = []
    weight_factor = 1.0
    for eid in edge_ids:
        occ = edge_occ[eid]
        assert len(occ) % 2 == 0
        m = len(occ) // 2
        weight_factor *= (2.0 ** m) / math.factorial(m + 1)
        edge_pairings.append(list(all_pairings(occ)))
    total = 0.0
    abs_total = 0.0
    n_pairings = 0
    for combo in product(*edge_pairings):
        plist = [p for sub in combo for p in sub]
        v, chi, _ = eval_pairing_via_corners(faces, plist)
        total += weight_factor * v
        abs_total += weight_factor * abs(v)
        n_pairings += 1
    return total, abs_total, n_pairings

# --- Build lattice 3-cubes ---
def cube_faces(origin, axes, edge_map, L=None):
    """Build the 6 oriented plaquettes of a unit 3-cube in Z^4 (or torus mod L)."""
    def wrap(pt):
        if L is None:
            return tuple(pt)
        return tuple(c % L for c in pt)
    def get_edge(p, d):
        p = wrap(p)
        key = (p, d)
        if key not in edge_map:
            edge_map[key] = len(edge_map)
        return edge_map[key]
    def plaq(p, d1, d2):
        # p -> p+d1 -> p+d1+d2 -> p+d2 -> p
        p1 = list(p); p1[d1] += 1
        p2 = list(p); p2[d2] += 1
        return [
            (get_edge(p, d1), +1),
            (get_edge(p1, d2), +1),
            (get_edge(p2, d1), -1),
            (get_edge(p, d2), -1),
        ]
    a, b, c = axes
    faces = []
    # 6 faces of the cube
    p0 = list(origin)
    for (d1, d2, d3) in [(a, b, c), (a, c, b), (b, c, a)]:
        faces.append(plaq(p0, d1, d2))
        p_shift = list(p0); p_shift[d3] += 1
        faces.append(plaq(p_shift, d1, d2))
    return faces

# F1(a): single cube
emap = {}
f_cube = cube_faces((0,0,0,0), (0,1,2), emap)
tot_a, abs_a, np_a = exact_wick_integral(f_cube)
print(f"F1(a) Single cube: exact={tot_a:.6f}, abs_sum={abs_a:.6f}, pairings={np_a}, expected=4.0")

# F1(b): two cubes sharing 1 edge ((0,0,0,0), dir 0)
emap = {}
f_2cubes = cube_faces((0,0,0,0), (0,1,2), emap) + cube_faces((0,-1,-1,0), (0,1,2), emap)
tot_b, abs_b, np_b = exact_wick_integral(f_2cubes)
print(f"F1(b) Two cubes sharing 1 edge: exact={tot_b:.6f}, abs_sum={abs_b:.6f}, pairings={np_b}, expected=16.0")

# F1(c): three cubes sharing 1 edge ((0,0,0,0), dir 0) — degree 6 edge!
# Cube 1: axes (0,1,2) at (0,0,0,0) -> uses dirs +1, +2
# Cube 2: axes (0,1,2) at (0,-1,-1,0) -> uses dirs -1, -2
# Cube 3: axes (0,3,1)?? Wait: needs to NOT share a plaquette with Cube 1 or Cube 2!
# Cube 1 uses plaquettes (0,1) at (0,0,0,0) and (0,2) at (0,0,0,0).
# Cube 2 uses plaquettes (0,1) at (0,-1,0,0) and (0,2) at (0,0,-1,0).
# Cube 3 at (0,0,0,0) with axes (0,3,?) — if we pick (0,3) at +3 and (0,3) at -3, wait: each cube has 2 plaquettes on e_0!
# In 4D there are 6 plaquettes on e_0: +1, -1, +2, -2, +3, -3.
# Cube 1 uses (+1, +2). Cube 2 uses (-1, -2). So Cube 3 can use (+3, -3)? No, a cube needs two ORTHOGONAL directions!
# Wait: CAN 3 cubes share ONLY edge e_0 without sharing any plaquette?!
# Each cube picks 2 of the 6 rays {+1,-1,+2,-2,+3,-3} that are NOT opposite!
# Cube 1: {+1, +2}. Cube 2: {-1, +3}. Cube 3: {-2, -3}! ALL 6 RAYS USED, PAIRWISE DISJOINT!!
emap = {}
f_3cubes = (
    cube_faces((0,0,0,0), (0,1,2), emap)
    + cube_faces((0,-1,0,0), (0,1,3), emap)
    + cube_faces((0,0,-1,-1), (0,2,3), emap)
)
tot_c, abs_c, np_c = exact_wick_integral(f_3cubes)
print(f"F1(c) Three cubes sharing 1 edge (deg 6!): exact={tot_c:.6f}, abs_sum={abs_c:.6f}, pairings={np_c}, expected=64.0")

# F1(d): 2x2x2 periodic 3-torus checkerboard of 4 cubes (24 faces, 24 edges all deg 4!)
# Direct SU(2) Monte Carlo to check! (Note: 3^24 pairings is huge, so we ALSO test a 2x2x1 or 3-cube loop with 3 deg-4 edges!)
# First test a CLOSED CYCLE of 3 shared edges (e.g. 3 cubes forming a ring in 3D/4D where the 3 shared edges form a loop — impossible with 3? Take 4 cubes in a 2x2x2 box where 4 shared edges form a closed 4-cycle!)
# Let's build a small loop of 4 shared deg-4 edges:
# Take a 2x2x2x2 torus? Wait: on a 2x2x2 3-torus, the 4 even cubes at (0,0,0),(1,1,0),(1,0,1),(0,1,1) have 24 edges, ALL degree 4!
# Let's compute Monte Carlo of prod (2 chi_2(U_p)) on the 2x2x2 periodic checkerboard!
# Even better: build an EXACT small 2-complex with a 4-cycle of degree-4 edges (only 4 deg-4 edges -> 3^4 = 81 pairings!)
# Take 2 cubes sharing a 4-edge face? No, that shares a plaquette.
# Take a 2x1x1 box of 2 plaquette-disjoint shells sharing a 4-edge square loop!
# Specifically: a 2x2 square loop C in the (0,1) plane of length 4 (a unit square p_0!).
# Attach 4 DISJOINT 5-face cube-caps to C: +2, -2, +3, -3! (ALL 4 caps share the 4 edges of p_0, NO plaquettes shared! Total 20 faces, 4 edges of degree 4 -> 3^4 = 81 pairings!)
emap = {}
def cap_5faces(origin, d_base1, d_base2, d_ext, sign_ext, emap):
    # Cube with base plaquette at origin in (d_base1, d_base2), extending in sign_ext * d_ext, OMITTING the base plaquette!
    o = list(origin)
    if sign_ext == -1:
        o[d_ext] -= 1
    all6 = cube_faces(tuple(o), (d_base1, d_base2, d_ext), emap)
    # In cube_faces, faces 0 and 1 are the (a,b) faces at origin and origin+c
    if sign_ext == +1:
        return all6[1:] # omit face 0 (at origin)
    else:
        return [all6[0]] + all6[2:] # omit face 1 (at origin + c = original base)

f_4caps = (
    cap_5faces((0,0,0,0), 0, 1, 2, +1, emap)
    + cap_5faces((0,0,0,0), 0, 1, 2, -1, emap)
    + cap_5faces((0,0,0,0), 0, 1, 3, +1, emap)
    + cap_5faces((0,0,0,0), 0, 1, 3, -1, emap)
)
tot_d, abs_d, np_d = exact_wick_integral(f_4caps)
# Exact analytic answer for 4 caps of k=2 sharing a 4-edge loop C:
# Each 5-face cap integrates its 8 interior deg-2 edges to 2*chi_2(H_C)!
# Then int_{SU(2)} (2*chi_2(H_C))^4 dH_C = 16 * int chi_2^4 = 16 * 2 = 32.0!
print(f"F1(d1) Four 5-face caps sharing a 4-edge loop (4 deg-4 edges): exact={tot_d:.6f}, abs_sum={abs_d:.6f}, pairings={np_d}, expected=32.0")

# Also check F1(d2): TWO 4-cap loops glued along a face, or 6 caps? No, in 4D only 4 directions perp to (0,1): +2,-2,+3,-3!
# Let's check a degree-6 loop? No, a plaquette only has 4 orthogonal half-directions (+2,-2,+3,-3).
# What about a 4-edge loop where each edge has 6 plaquettes (e.g., 4 caps + the base plaquette + another? No, base plaquette is only 1 -> degree 5, odd!).

# --- TEST F2: r_k(beta) table and exact small closed mod-2 surface counts in Z^4 ---
print("\n--- F2: SU(2) vs U(1) character ratios ---")
for b in [0.81600949, 0.85, 0.90, 0.95, 1.00, 1.01113, 1.05, 1.10, 1.20]:
    r2 = rk(2, b)
    r3 = rk(3, b)
    r4 = rk(4, b)
    r5 = rk(5, b)
    u1 = bessel_I(1, b) / bessel_I(0, b)
    print(f"beta={b:8.5f} | r2={r2:.6f} (1/r2={1/r2:.4f}) | r3={r3:.6f} | r4={r4:.6f} | U(1) I1/I0={u1:.6f}")
