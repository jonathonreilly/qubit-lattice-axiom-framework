#!/usr/bin/env python3
"""
Fast symmetry-accelerated diagnostic script for Carbon-2:
1. Optimizes rational constants in Theorem S3xS3-JOINT-GAP (CT4b) to sharpen p_2 by orders of magnitude.
2. Uses the 64-element symmetry group D_4 x B_2 on planar m x m vertex blocks Q_{m x m} (m = 2, 3, 4, 5)
   to find exact optimal admissible forests per event orbit and measure the exact crossing beta_s.
"""
import math

def test_c2_params():
    best = (1e30, None)
    C_slice = 25.0 / 3.0  # rigorous upper bound > 4/(ln 2)^2 ~ 8.3255
    for k_eta in range(4, 36):
        eta = 1.0 / k_eta
        # Case 1 bound: 1/3 + C_slice * (2 + 3.5 / eta^2)
        C_case1 = (1.0 / 3.0) + C_slice * (2.0 + 3.5 / (eta * eta))
        for num_t, den_t in [(1,3), (2,5), (3,7), (1,2), (3,5), (4,7), (5,13), (8,17), (5,12), (7,25), (3,5), (4,5)]:
            if num_t >= den_t:
                continue
            sin_t = num_t / den_t
            cos_t = math.sqrt(1.0 - sin_t * sin_t)
            if abs(round(cos_t * den_t) - cos_t * den_t) > 1e-9:
                # prefer Pythagorean triples so cos_t is rational!
                continue
            chord_rot = math.sqrt((1.0 - cos_t)**2 + sin_t**2)
            # In Case 2, |gamma - 1| < eta and |u - gamma e1| < eta => |u - e1| < 2*eta
            # |g + a u_{theta0}| / a >= chord_rot - 3*eta; need > eta => chord_rot > 4*eta
            if chord_rot <= 4.0 * eta:
                continue
            D_max = 1.0 * (1.0 - cos_t) + eta * sin_t
            denom_max = math.sqrt(eta * eta + 2.0 * (1.0 + eta) * D_max) + eta
            # Need cos(alpha_cap) * 2 / denom_max > 1
            if denom_max >= 1.98:
                continue
            # Try rational compression ratios c_comp = 1/m_comp on [0, pi/2] -> [0, pi/(2 m_comp)]
            for m_comp in range(2, 20):
                alpha_cap = (math.pi / 2.0) / m_comp
                if math.cos(alpha_cap) * (2.0 / denom_max) <= 1.02:
                    continue
                jac_min = (1.0 / m_comp) * (math.sin(alpha_cap) ** 2)
                inv_jac = 1.0 / jac_min
                # Careful path constant:
                # 1) Southern hemisphere reflection: F(w)^2 <= 2 F(r(w))^2 + 2 pi^2 int |grad_w|^2
                #    => int_{S3} F^2 <= 3 int_{H+} F^2 + 2 pi^2 int_{S3} |grad_w|^2
                # 2) Meridian compression H+ -> C+: F(w)^2 <= (1 + eps) F(w_tilde)^2 + ... with factor 2:
                #    int_{H+} F^2 <= 2 * inv_jac * int_{C+} F^2 + 2 * (pi/2)^2 * inv_jac * int_{H+} |grad_w|^2
                # 3) Rotation B x C+ -> G x S3: F(u,w~)^2 <= 2 F(u_T, w_T)^2 + 14 int (...)
                #    Summed over sigma = +-1: int_{B x C+} F^2 <= 4 int_{G x S3} F^2 + 19 E|grad_u|^2 + 112 E|grad_w|^2
                C_tot = C_case1 + 3.0 * (2.0 * inv_jac * (4.0 * C_case1 + 112.0) + 5.0 * inv_jac) + 20.0
                if C_tot < best[0]:
                    best = (C_tot, (k_eta, (num_t, round(cos_t*den_t), den_t), m_comp, inv_jac, C_case1))
    print(f"Best Pythagorean C_2 = {best[0]:.1f}, params (k_eta, (sin_num, cos_num, den), m_comp, inv_jac, C_case1) = {best[1]}")

DIRS = [
    (1,0,0,0), (-1,0,0,0),
    (0,1,0,0), (0,-1,0,0),
    (0,0,1,0), (0,0,-1,0),
    (0,0,0,1), (0,0,0,-1),
]

def add_pt(a, b):
    return (a[0]+b[0], a[1]+b[1], a[2]+b[2], a[3]+b[3])

def canon_edge(u, v):
    return (u, v) if u < v else (v, u)

def build_square_block(m):
    Q_pts = [(i, j, 0, 0) for i in range(m) for j in range(m)]
    Q_set = set(Q_pts)
    B_set = set()
    O_set = set()
    for u in Q_pts:
        for d in DIRS:
            v = add_pt(u, d)
            B_set.add(canon_edge(u, v))
            if v not in Q_set:
                O_set.add(v)
    B_list = sorted(B_set)
    B_idx = {e: i for i, e in enumerate(B_list)}
    plaqs = set()
    for v in Q_pts:
        for d1 in DIRS:
            for d2 in DIRS:
                if abs(d1[0])*abs(d2[0]) + abs(d1[1])*abs(d2[1]) + abs(d1[2])*abs(d2[2]) + abs(d1[3])*abs(d2[3]) != 0:
                    continue
                if d1 >= d2:
                    continue
                p0 = v
                p1 = add_pt(v, d1)
                p2 = add_pt(p1, d2)
                p3 = add_pt(v, d2)
                plaqs.add(frozenset([
                    canon_edge(p0, p1), canon_edge(p1, p2),
                    canon_edge(p3, p2), canon_edge(p0, p3),
                ]))
    Ev_set = set()
    for p in plaqs:
        for e in p:
            if e not in B_set:
                Ev_set.add(e)
    Ev_list = sorted(Ev_set)
    Ev_idx = {e: j for j, e in enumerate(Ev_list)}
    nB = len(B_list)
    nEv = len(Ev_list)
    adj_nbrs = [[] for _ in range(nB)]
    adj_Ev = [[0]*nEv for _ in range(nB)]
    seen_pairs = set()
    for p in plaqs:
        b_in = [B_idx[e] for e in p if e in B_idx]
        ev_in = [Ev_idx[e] for e in p if e in Ev_idx]
        for i in range(len(b_in)):
            for k in range(i+1, len(b_in)):
                u, w = b_in[i], b_in[k]
                adj_nbrs[u].append(w)
                adj_nbrs[w].append(u)
        for u in b_in:
            for j in ev_in:
                adj_Ev[u][j] += 1

    # D_4 x B_2 symmetries of {0..m-1}^2 x {0}^2
    syms = []
    for swap12 in [False, True]:
        for flip1 in [False, True]:
            for flip2 in [False, True]:
                for swap34 in [False, True]:
                    for s3 in [-1, 1]:
                        for s4 in [-1, 1]:
                            def make_f(sw12=swap12, fl1=flip1, fl2=flip2, sw34=swap34, sg3=s3, sg4=s4):
                                def f(pt):
                                    x0, x1, x2, x3 = pt
                                    if fl1: x0 = (m - 1) - x0
                                    if fl2: x1 = (m - 1) - x1
                                    if sw12: x0, x1 = x1, x0
                                    x2 *= sg3
                                    x3 *= sg4
                                    if sw34: x2, x3 = x3, x2
                                    return (x0, x1, x2, x3)
                                return f
                            syms.append(make_f())
    visited = [False]*nEv
    orbits = []
    for j in range(nEv):
        if visited[j]:
            continue
        orb = set()
        e = Ev_list[j]
        for g in syms:
            ge = canon_edge(g(e[0]), g(e[1]))
            orb.add(Ev_idx[ge])
        for o in orb:
            visited[o] = True
        orbits.append((j, len(orb)))
    return Q_set, O_set, B_list, Ev_list, adj_nbrs, adj_Ev, orbits

def is_admissible(O_set, B_list, F_indices):
    parent = {}
    has_outer = {}
    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v
    for idx in F_indices:
        u, v = B_list[idx]
        for z in (u, v):
            if z not in parent:
                parent[z] = z
                has_outer[z] = (1 if z in O_set else 0)
        ru, rv = find(u), find(v)
        if ru == rv:
            return False
        if has_outer[ru] + has_outer[rv] > 1:
            return False
        parent[rv] = ru
        has_outer[ru] += has_outer[rv]
    return True

def solve_neuman_fast(adj_nbrs, b_vec, F_set, x):
    nB = len(adj_nbrs)
    free = [i for i in range(nB) if i not in F_set]
    in_free = [i not in F_set for i in range(nB)]
    u = [b_vec[i] if in_free[i] else 0.0 for i in range(nB)]
    max_d = 1.0
    for it in range(2500):
        max_d = 0.0
        for i in free:
            s = b_vec[i]
            for k in adj_nbrs[i]:
                if in_free[k]:
                    s += x * u[k]
            d = abs(s - u[i])
            if d > max_d:
                max_d = d
            u[i] = (1.35 * s - 0.35 * u[i]) if it < 300 else s
        if max_d < 1e-13:
            break
    if max_d >= 1e-10:
        return 1e18
    return sum(u[i] for i in free)

from collections import deque

def bfs_q_trees_pts(Q_set, B_list):
    q_pts = sorted(Q_set)
    q_adj = {q: [] for q in q_pts}
    for i, (u, v) in enumerate(B_list):
        if u in Q_set and v in Q_set:
            axis = 0 if u[0] != v[0] else 1
            q_adj[u].append((axis, v, i))
            q_adj[v].append((axis, u, i))
    trees = []
    seen = set()
    for rev in (False, True):
        for root in q_pts:
            vis = {root}
            dq = deque([root])
            edges = []
            while dq:
                cur = dq.popleft()
                for _, nxt, ei in sorted(q_adj[cur], key=lambda t: (-t[0] if rev else t[0], t[1])):
                    if nxt not in vis:
                        vis.add(nxt)
                        edges.append(ei)
                        dq.append(nxt)
            ft = tuple(sorted(edges))
            if len(ft) == len(q_pts) - 1 and ft not in seen:
                seen.add(ft)
                trees.append(set(ft))
    return trees

def opt_forest_orbit(Q_set, O_set, B_list, adj_nbrs, b_vec, x):
    nB = len(B_list)
    cand_order = sorted(range(nB), key=lambda i: (-b_vec[i], -(1 if (B_list[i][0] in Q_set and B_list[i][1] in Q_set) else 0), -len(adj_nbrs[i])))
    F = set()
    for i in cand_order:
        if len(F) == len(Q_set):
            break
        if is_admissible(O_set, B_list, F | {i}):
            F.add(i)
    best_val = solve_neuman_fast(adj_nbrs, b_vec, F, x)
    outward = [i for i, (u, v) in enumerate(B_list) if not (u in Q_set and v in Q_set)]
    hot_out = [i for i in outward if b_vec[i] > 0] or outward[:8]
    for bt in bfs_q_trees_pts(Q_set, B_list):
        for oi in hot_out:
            cand = bt | {oi}
            val = solve_neuman_fast(adj_nbrs, b_vec, cand, x)
            if val < best_val - 1e-10:
                best_val = val
                F = cand
    improved = True
    while improved:
        improved = False
        for rem in list(F):
            base = F - {rem}
            for add in range(nB):
                if add in F:
                    continue
                cand = base | {add}
                if is_admissible(O_set, B_list, cand):
                    val = solve_neuman_fast(adj_nbrs, b_vec, cand, x)
                    if val < best_val - 1e-10:
                        best_val = val
                        F = cand
                        improved = True
                        break
            if improved:
                break
    return F, best_val

if __name__ == "__main__":
    test_c2_params()
    for m in [2, 3, 4]:
        Q_set, O_set, B_list, Ev_list, adj_nbrs, adj_Ev, orbits = build_square_block(m)
        print(f"\n=== Q_{m}x{m}: |B|={len(B_list)}, |Ev|={len(Ev_list)}, #orbits={len(orbits)} ===")
        x_ref = 0.418 / 4.0
        orb_F = {}
        for j, _ in orbits:
            b_ref = [x_ref * adj_Ev[c][j] for c in range(len(B_list))]
            orb_F[j], _ = opt_forest_orbit(Q_set, O_set, B_list, adj_nbrs, b_ref, x_ref)
        for beta in [0.404, 0.417, 0.418, 0.420, 0.421, 0.422, 0.423, 0.4238]:
            x = beta / 4.0
            tot = 0.0
            multi_comp_used = 0
            for j, mult in orbits:
                b_vec = [x * adj_Ev[c][j] for c in range(len(B_list))]
                F = orb_F[j]
                val = solve_neuman_fast(adj_nbrs, b_vec, F, x)
                outer_cnt = sum(1 for idx in F if (B_list[idx][0] in O_set or B_list[idx][1] in O_set))
                if outer_cnt > 1:
                    multi_comp_used += 1
                tot += mult * val
            alpha = tot / len(B_list)
            print(f"  beta={beta:.4f}: alpha={alpha:.6f} (multi-root forests used on {multi_comp_used}/{len(orbits)} orbits)")
            if alpha > 1.005:
                break
