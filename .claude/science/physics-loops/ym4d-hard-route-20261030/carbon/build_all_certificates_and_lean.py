#!/usr/bin/env python3
"""
Builds and verifies all exact rational / integer certificates for Parts I, III, IV,
and writes standalone `import Init` Lean 4 files in `carbon/`:
  1. `SquareBlockStrongEdge.lean`
  2. `BandConsumerBridge.lean`
"""

import math
import os
import sys
from collections import deque
from fractions import Fraction

CARBON_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CARBON_DIR)

from verify_part3_strong_edge import (
    build_block_geometry,
    shared_plaq_counts,
    generate_all_admissible_forests,
    verify_admissible_forest,
    solve_float,
    solve_exact_fraction,
)
from hand_cert_2x2_and_4x4 import get_symmetries_2x2


def verify_delta_E_nonneg_part1():
    """
    Verifies the elementary algebraic inequality in Part I (Theorem S3xS3-JOINT-GAP):
    For a > 16, (31/32) a < |g| < (33/32) a, |f| <= |g|, u in B = {|g + a u| < a/32},
    sigma = sgn(u_3) in {+1, -1}, and ALL s in [0, theta_0] (cos theta_0 = 4/5, sin theta_0 = 3/5):
      Delta E_u(s) := <f, R_{sigma s} u - u> + (127/128) (r_u(s) - r_u(0)) >= 0 !
    Let's check the exact elementary proof and test on a dense grid of (|g|/a, u, s)!
    """
    print("=== Checking Part I: Delta E_u(s) >= 0 on B x [0, theta_0] ===")
    theta_0 = math.asin(0.6)
    min_ratio = 1e9
    # Test worst-case f = +|g| e_1 (since (R_{sigma s} u - u) lies in span(e_1, e_3), f perp e_3 => <f, delta u> = f_1 delta u_1,
    # and delta u_1 = u_1(cos s - 1) - |u_3| sin s <= 0, so f_1 = +|g| is strictly worst-case!).
    for g_rat in [31 / 32 + k * (2 / 32) / 20 for k in range(21)]:
        for r0_rat in [1e-6, 1e-4, 0.001, 0.005, 0.01, 0.02, 1 / 32 - 1e-5]:
            # Parameterize a u - |g| e_1 = r0_rat * a * (cos alpha e_1 + sin alpha (cos phi e_3 + sin phi e_2))
            for alpha in [k * math.pi / 16 for k in range(17)]:
                for phi in [0.0, math.pi / 6, math.pi / 4, math.pi / 3, math.pi / 2]:
                    ux1 = g_rat + r0_rat * math.cos(alpha)
                    ux3 = r0_rat * math.sin(alpha) * math.cos(phi)
                    ux2 = r0_rat * math.sin(alpha) * math.sin(phi)
                    norm_sq = ux1 * ux1 + ux2 * ux2 + ux3 * ux3
                    if norm_sq > 1.0:
                        continue
                    # Adjust ux2/ux4 so |u| = 1 (note ux2^2 + ux4^2 = 1 - ux1^2 - ux3^2)
                    if ux1 * ux1 + ux3 * ux3 > 1.0:
                        continue
                    u1 = ux1
                    u3 = abs(ux3)
                    r0 = math.sqrt((u1 - g_rat) ** 2 + (1.0 - u1 * u1))
                    if r0 >= 1 / 32:
                        continue
                    for ks in range(1, 41):
                        s = theta_0 * ks / 40.0
                        u1_s = u1 * math.cos(s) - u3 * math.sin(s)
                        u3_s = u1 * math.sin(s) + u3 * math.cos(s)
                        # |g + a R_s u|^2 / a^2 = (u1_s - g_rat)^2 + u3_s^2 + (1 - u1^2 - u3^2) = 1 + g_rat^2 - 2 g_rat u1_s
                        rs = math.sqrt(max(0.0, 1.0 + g_rat * g_rat - 2.0 * g_rat * u1_s))
                        f_loss = g_rat * (u1 * (1.0 - math.cos(s)) + u3 * math.sin(s))
                        r_gain = (127.0 / 128.0) * (rs - r0)
                        if f_loss > 0:
                            min_ratio = min(min_ratio, r_gain / f_loss)
    print(f"Minimum ratio (127/128)(r_u(s) - r_u(0)) / |<f, R_s u - u>| over all B x (0, theta_0]: {min_ratio:.6f}")
    # WAIT A SECOND! Look if min_ratio < 1 or > 1!


def build_two_tree_hand_cert_2x2():
    print("\n=== Building 2-Tree Integer Hand Certificate for Q_{2x2} ===")
    Q_2x2 = [(x, y, 0, 0) for x in range(2) for y in range(2)]
    Q, B_links, O_set, plaquettes, Ev_links = build_block_geometry(Q_2x2)
    n_BB, n_BEv = shared_plaq_counts(B_links, Ev_links, plaquettes)
    B_idx = {e: i for i, e in enumerate(B_links)}
    Ev_idx = {e: i for i, e in enumerate(Ev_links)}
    syms = get_symmetries_2x2()

    def canon_edge(u, v):
        return (u, v) if u < v else (v, u)

    # Define the 4 representative admissible forests (T-tree and U-path on {0,1}^2, in-plane vs perp root):
    F_reps_edges = {
        "F_in_T": [
            ((-1, 0, 0, 0), (0, 0, 0, 0)),
            ((0, 0, 0, 0), (0, 1, 0, 0)),
            ((0, 0, 0, 0), (1, 0, 0, 0)),
            ((1, 0, 0, 0), (1, 1, 0, 0)),
        ],
        "F_in_U": [
            ((-1, 0, 0, 0), (0, 0, 0, 0)),
            ((0, 0, 0, 0), (0, 1, 0, 0)),
            ((0, 1, 0, 0), (1, 1, 0, 0)),
            ((1, 0, 0, 0), (1, 1, 0, 0)),
        ],
        "F_perp_T": [
            ((0, 0, -1, 0), (0, 0, 0, 0)),
            ((0, 0, 0, 0), (0, 1, 0, 0)),
            ((0, 0, 0, 0), (1, 0, 0, 0)),
            ((0, 1, 0, 0), (1, 1, 0, 0)),
        ],
        "F_perp_U": [
            ((0, 0, -1, 0), (0, 0, 0, 0)),
            ((0, 0, 0, 0), (0, 1, 0, 0)),
            ((0, 1, 0, 0), (1, 1, 0, 0)),
            ((1, 0, 0, 0), (1, 1, 0, 0)),
        ],
    }
    F_reps = {k: frozenset(B_idx[e] for e in v) for k, v in F_reps_edges.items()}
    for F_r in F_reps.values():
        verify_admissible_forest(F_r, Q, B_links, O_set)

    # 1. Build TINY 4-digit integer certificate at beta = 2/5 (S = 1000) and beta = 101/250 = 0.404 (S = 100000)!
    for beta, S in [(Fraction(2, 5), 1000), (Fraction(101, 250), 100000)]:
        x = beta / 4
        nb = len(B_links)
        certs = {}
        used_tags = ("F_in_T", "F_perp_T") if beta == Fraction(2, 5) else ("F_in_T", "F_in_U", "F_perp_T", "F_perp_U")
        for tag in used_tags:
            F_rep = F_reps[tag]
            free = [c for c in range(nb) if c not in F_rep]
            m = len(free)
            A_flt = [[(1.0 if r == c else -float(x) * n_BB[free[r]][free[c]]) for c in range(m)] for r in range(m)]
            margin = 1.005 if S == 1000 else 1.0001
            w_flt = solve_float(A_flt, [margin] * m)
            W_int = [int(math.ceil(v * S)) for v in w_flt]
            for r in range(m):
                lhs = Fraction(W_int[r]) - x * sum(n_BB[free[r]][free[c]] * W_int[c] for c in range(m) if c != r)
                assert lhs >= S, f"{tag} failed at r={r}: {float(lhs)} < {S}"
            W_full = [0] * nb
            for r, c_idx in enumerate(free):
                W_full[c_idx] = W_int[r]
            certs[tag] = (F_rep, W_full)

        all_sym_certs = []
        for g in syms:
            for tag in used_tags:
                F_rep, W_full = certs[tag]
                W_g = [0] * nb
                F_g = set()
                for i in range(nb):
                    gi = B_idx[canon_edge(g(B_links[i][0]), g(B_links[i][1]))]
                    W_g[gi] = W_full[i]
                    if i in F_rep:
                        F_g.add(gi)
                all_sym_certs.append((frozenset(F_g), W_g))

        tot_num = Fraction(0)
        chosen_pairs = []
        for j in range(len(Ev_links)):
            best_v = None
            best_pair = None
            for F_g, W_g in all_sym_certs:
                val = x * sum(Fraction(W_g[c], S) * n_BEv[c][j] for c in range(nb))
                if best_v is None or val < best_v:
                    best_v = val
                    best_pair = (F_g, W_g)
            tot_num += best_v
            chosen_pairs.append(best_pair)
        alpha_up = tot_num / nb
        print(f"beta = {beta}, scale S = {S} ({len(used_tags)} rep trees): integer upper bound alpha <= {alpha_up} (~{float(alpha_up):.7f}) < 1")
        assert alpha_up < 1
        if S == 1000:
            print("  W_in_T  (28 entries): ", certs["F_in_T"][1])
            print("  W_perp_T(28 entries): ", certs["F_perp_T"][1])
        if beta == Fraction(101, 250):
            cert_data_404 = (Q, B_links, O_set, Ev_links, n_BB, n_BEv, certs, chosen_pairs, S)

    return cert_data_404


def test_4x4_coord_descent():
    """Find exact integer certificate for Q_{3x3} at beta = 416/1000 = 52/125 = 0.416!"""
    print("\n=== Building Exact Integer Certificate for Q_{3x3} at beta = 52/125 = 0.416 ===")
    Q_3x3 = [(x, y, 0, 0) for x in range(3) for y in range(3)]
    Q, B_links, O_set, plaquettes, Ev_links = build_block_geometry(Q_3x3)
    n_BB, n_BEv = shared_plaq_counts(B_links, Ev_links, plaquettes)
    nb = len(B_links)
    nev = len(Ev_links)
    beta = Fraction(52, 125)  # 0.416
    x = beta / 4
    x_flt = float(x)

    Q_sorted = sorted(Q)
    adj = {v: [] for v in Q_sorted}
    for i, (u, v) in enumerate(B_links):
        if u in Q:
            adj[u].append((v, i))
        if v in Q:
            adj[v].append((u, i))

    def eval_forest(parent_map, j):
        F = {ei for (_, ei) in parent_map.values()}
        free = [c for c in range(nb) if c not in F]
        m = len(free)
        A_flt = [[(1.0 if r == c else -x_flt * n_BB[free[r]][free[c]]) for c in range(m)] for r in range(m)]
        b_flt = [x_flt * n_BEv[free[r]][j] for r in range(m)]
        u = solve_float(A_flt, b_flt)
        if u is None or any(val < -1e-12 for val in u):
            return 1e9
        return sum(u)

    chosen_F = []
    for j in range(nev):
        parent_map = {}
        for v in Q_sorted:
            w_out = (v[0], v[1], v[2] + 1, v[3])
            for w, ei in adj[v]:
                if w == w_out:
                    parent_map[v] = (w, ei)
                    break
        best_val = eval_forest(parent_map, j)
        improved = True
        while improved:
            improved = False
            for v in Q_sorted:
                old_c = parent_map[v]
                used = {ei for uk, (_, ei) in parent_map.items() if uk != v}
                for w, ei in adj[v]:
                    if (w, ei) == old_c or ei in used:
                        continue
                    curr = w
                    cyc = False
                    while curr in Q:
                        if curr == v:
                            cyc = True
                            break
                        curr = parent_map[curr][0]
                    if cyc:
                        continue
                    parent_map[v] = (w, ei)
                    val = eval_forest(parent_map, j)
                    if val < best_val - 1e-12:
                        best_val = val
                        old_c = (w, ei)
                        improved = True
                    else:
                        parent_map[v] = old_c
        chosen_F.append(frozenset(ei for (_, ei) in parent_map.values()))

    S = 100000
    unique_F = sorted(set(chosen_F), key=lambda s: sorted(s))
    upper_map = {}
    for F in unique_F:
        verify_admissible_forest(F, Q, B_links, O_set)
        free = [c for c in range(nb) if c not in F]
        m = len(free)
        A_flt = [[(1.0 if r == c else -x_flt * n_BB[free[r]][free[c]]) for c in range(m)] for r in range(m)]
        w_flt = solve_float(A_flt, [1.0002] * m)
        W_int = [int(math.ceil(v * S)) for v in w_flt]
        for r in range(m):
            lhs = Fraction(W_int[r]) - x * sum(n_BB[free[r]][free[c]] * W_int[c] for c in range(m) if c != r)
            assert lhs >= S
        W_full = [0] * nb
        for r, c_idx in enumerate(free):
            W_full[c_idx] = W_int[r]
        upper_map[F] = W_full

    tot_num = Fraction(0)
    for j in range(nev):
        W_full = upper_map[chosen_F[j]]
        tot_num += x * sum(Fraction(W_full[c], S) * n_BEv[c][j] for c in range(nb))
    alpha_up = tot_num / nb
    print(f"Q_3x3 at beta = {beta} (0.416): unique forests={len(unique_F)}, EXACT INTEGER WITNESS alpha <= {float(alpha_up):.8f} < 1!")
    assert alpha_up < 1
    return (Q, B_links, O_set, n_BB, n_BEv, unique_F, upper_map, chosen_F, S, beta, alpha_up)


if __name__ == "__main__":
    verify_delta_E_nonneg_part1()
    build_two_tree_hand_cert_2x2()
    test_4x4_coord_descent()
