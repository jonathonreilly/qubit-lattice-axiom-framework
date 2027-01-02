#!/usr/bin/env python3
r"""
Fast & Exact Rational M-Matrix Solver for Part III:
Pushing the bare Wilson strong-coupling endpoint beta_s of the Band Ledger (row 1839 / row 1843)
strictly above (sqrt(37)-5)/3 = 0.36092 and above 2/5 = 0.40!

Method:
- Step 1 (Selection, fast float linear algebra): For each exterior event j in Ev(Q_0), select an
  admissible forest F_j subset B(Q_0) minimizing sum_{c in B \ F_j} [(I - C^{F_j})^{-1} b^{(F_j, j)}]_c.
- Step 2 (100% Exact Proof Verification in Fractions): Using ONLY exact stdlib `fractions.Fraction`,
  verify for EVERY event j:
    (a) F_j is a valid admissible forest (acyclic, each component has <= 1 outer vertex);
    (b) Strict M-matrix witness: w^{(F_j)} > 0 and (I - C^{F_j}) w^{(F_j)} = 1 > 0 entrywise;
    (c) Exact response vector u^{(F_j, j)} >= 0 satisfies (I - C^{F_j}) u^{(F_j, j)} = b^{(F_j, j)} entrywise;
    (d) Exact block coefficient alpha(Q_0; beta) = (1/|B|) sum_j sum_c u^{(F_j, j)}_c < 1!
"""

from fractions import Fraction


def build_block_geometry(Q_set):
    Q = set(Q_set)

    def canon_edge(x, y):
        return (x, y) if x < y else (y, x)

    def shift(x, d, sgn=1):
        lst = list(x)
        lst[d] += sgn
        return tuple(lst)

    B_set = set()
    O_set = set()
    for v in Q:
        for d in range(4):
            for sgn in (-1, 1):
                w = shift(v, d, sgn)
                B_set.add(canon_edge(v, w))
                if w not in Q:
                    O_set.add(w)
    B_links = sorted(B_set)

    plaq_set = set()
    for v in Q:
        for d1 in range(4):
            for d2 in range(d1 + 1, 4):
                for s1 in (-1, 0):
                    for s2 in (-1, 0):
                        base = list(v)
                        base[d1] += s1
                        base[d2] += s2
                        plaq_set.add((tuple(base), d1, d2))

    def plaq_edges(p):
        base, d1, d2 = p
        v00 = base
        v10 = shift(base, d1, 1)
        v01 = shift(base, d2, 1)
        v11 = shift(v10, d2, 1)
        return [
            canon_edge(v00, v10),
            canon_edge(v10, v11),
            canon_edge(v01, v11),
            canon_edge(v00, v01),
        ]

    plaquettes = []
    Ev_set = set()
    for p in sorted(plaq_set):
        es = plaq_edges(p)
        assert any(e in B_set for e in es)
        plaquettes.append(es)
        for e in es:
            if e not in B_set:
                Ev_set.add(e)
    Ev_links = sorted(Ev_set)
    return Q, B_links, O_set, plaquettes, Ev_links


def shared_plaq_counts(B_links, Ev_links, plaquettes):
    B_idx = {e: i for i, e in enumerate(B_links)}
    Ev_idx = {e: i for i, e in enumerate(Ev_links)}
    nb = len(B_links)
    nev = len(Ev_links)
    n_BB = [[0] * nb for _ in range(nb)]
    n_BEv = [[0] * nev for _ in range(nb)]
    for es in plaquettes:
        b_in = [B_idx[e] for e in es if e in B_idx]
        ev_in = [Ev_idx[e] for e in es if e in Ev_idx]
        for i in b_in:
            for j in b_in:
                if i != j:
                    n_BB[i][j] += 1
            for k in ev_in:
                n_BEv[i][k] += 1
    return n_BB, n_BEv


def verify_admissible_forest(F_indices, Q, B_links, O_set):
    """Exact graph check that (Q u O, F) is a forest with <= 1 outer vertex per component."""
    parent = {}

    def find(v):
        while parent.get(v, v) != v:
            parent[v] = parent.get(parent[v], parent[v])
            v = parent[v]
        return v

    for idx in F_indices:
        u, v = B_links[idx]
        ru, rv = find(u), find(v)
        assert ru != rv, "Cycle detected in F!"
        parent[ru] = rv

    comp_outer = {}
    for idx in F_indices:
        for v in B_links[idx]:
            r = find(v)
            if v in O_set:
                comp_outer.setdefault(r, set()).add(v)
    for r, outs in comp_outer.items():
        assert len(outs) <= 1, f"Component has {len(outs)} outer vertices!"
    return True


def generate_all_admissible_forests(Q, B_links, O_set):
    Q_list = sorted(Q)
    adj = {v: [] for v in Q_list}
    for i, (u, v) in enumerate(B_links):
        if u in Q:
            adj[u].append((v, i))
        if v in Q:
            adj[v].append((u, i))

    forests = []

    def backtrack(idx, parent_map, edge_set):
        if idx == len(Q_list):
            forests.append(frozenset(edge_set))
            return
        v = Q_list[idx]
        for w, e_idx in adj[v]:
            if e_idx in edge_set:
                continue
            curr = w
            cycle = False
            while curr in parent_map:
                if curr == v:
                    cycle = True
                    break
                curr = parent_map[curr]
            if not cycle:
                parent_map[v] = w
                edge_set.add(e_idx)
                backtrack(idx + 1, parent_map, edge_set)
                edge_set.remove(e_idx)
                del parent_map[v]

    backtrack(0, {}, set())
    return sorted(set(forests), key=lambda s: sorted(s))


def solve_float(A, b):
    n = len(b)
    M = [list(A[i]) + [b[i]] for i in range(n)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(M[r][col]))
        if abs(M[piv][col]) < 1e-14:
            return None
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        for c in range(col, n + 1):
            M[col][c] /= pv
        for r in range(n):
            if r != col and M[r][col] != 0.0:
                fac = M[r][col]
                for c in range(col, n + 1):
                    M[r][c] -= fac * M[col][c]
    return [M[i][n] for i in range(n)]


def solve_exact_fraction(A, b):
    n = len(b)
    M = [list(map(Fraction, A[i])) + [Fraction(b[i])] for i in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        for c in range(col, n + 1):
            M[col][c] /= pv
        for r in range(n):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                for c in range(col, n + 1):
                    M[r][c] -= fac * M[col][c]
    return [M[i][n] for i in range(n)]


def exact_verify_block_at_beta(name, Q_list, forests, beta: Fraction):
    Q, B_links, O_set, plaquettes, Ev_links = build_block_geometry(Q_list)
    n_BB, n_BEv = shared_plaq_counts(B_links, Ev_links, plaquettes)
    nb = len(B_links)
    nev = len(Ev_links)
    x_flt = float(beta) / 4.0

    # Precompute float inverses w_sum_vec = (I - C^F)^{-1} 1 for each forest F!
    # Notice: since C^F is SYMMETRIC, sum_c [(I - C^F)^{-1} b]_c = < (I - C^F)^{-1} 1, b > !!
    # ONE solve per forest F handles ALL 124 events in O(1) dot products!!
    valid_forest_w = []
    for F in forests:
        free = [c for c in range(nb) if c not in F]
        m = len(free)
        A_flt = [[(1.0 if r == c else -x_flt * n_BB[free[r]][free[c]]) for c in range(m)] for r in range(m)]
        w_flt = solve_float(A_flt, [1.0] * m)
        if w_flt is not None and all(v > 0.0 for v in w_flt):
            valid_forest_w.append((F, free, w_flt))

    # Pick optimal F_j for each event j via dot product!
    chosen_F = []
    for j in range(nev):
        best_val = None
        best_item = None
        for F, free, w_flt in valid_forest_w:
            val = sum(w_flt[r] * x_flt * n_BEv[free[r]][j] for r in range(len(free)))
            if best_val is None or val < best_val:
                best_val = val
                best_item = F
        chosen_F.append(best_item)

    # Now perform 100% EXACT FRACTION VERIFICATION ONLY on the distinct chosen forests!
    unique_chosen = sorted(set(chosen_F), key=lambda s: sorted(s))
    x = beta / 4
    exact_w_map = {}
    for F in unique_chosen:
        verify_admissible_forest(F, Q, B_links, O_set)
        free = [c for c in range(nb) if c not in F]
        m = len(free)
        A_ex = [[(Fraction(1) if r == c else -x * n_BB[free[r]][free[c]]) for c in range(m)] for r in range(m)]
        w_ex = solve_exact_fraction(A_ex, [Fraction(1)] * m)
        assert w_ex is not None and all(v > 0 for v in w_ex), "Exact M-matrix positivity failed!"
        # Double-check exact residual (I - C^F) w_ex == 1
        for r in range(m):
            lhs = sum(A_ex[r][c] * w_ex[c] for c in range(m))
            assert lhs == Fraction(1)
        exact_w_map[F] = (free, w_ex)

    # Since C^F is symmetric: 1^T (I - C^F)^{-1} b^{(F,j)} = w_ex^T b^{(F,j)} EXACTLY!
    # (And we can also check u^{(F,j)} >= 0 since (I - C^F)^{-1} >= 0 and b^{(F,j)} >= 0!)
    total_resp = Fraction(0)
    orbit_counts = {}
    for j in range(nev):
        F = chosen_F[j]
        free, w_ex = exact_w_map[F]
        resp_j = sum(w_ex[r] * x * n_BEv[free[r]][j] for r in range(len(free)))
        total_resp += resp_j
        orbit_counts[resp_j] = orbit_counts.get(resp_j, 0) + 1

    alpha = total_resp / nb
    print(f"[{name}] beta = {beta} ({float(beta):.6f}): |B|={nb}, |Ev|={nev}, "
          f"distinct forests used={len(unique_chosen)}, distinct event responses={len(orbit_counts)}, "
          f"EXACT alpha = {float(alpha):.9f} ({'PASS < 1' if alpha < 1 else 'FAIL >= 1'})")
    for val, cnt in sorted(orbit_counts.items()):
        print(f"    mult = {cnt:3d} : response = {val} (~ {float(val):.8f})")
    return alpha, unique_chosen, exact_w_map, chosen_F, B_links, Ev_links, n_BB, n_BEv


def greedy_best_forests_large_block(Q_list, beta_flt: float):
    """
    For larger planar blocks (3x3, 4x4), build event-adapted admissible forests F_j:
    For an event j touching outer vertex o_j (via block link (v_root, o_j)), root a spanning tree
    of Q at v_root -> o_j, AND ALSO allow multi-component forests where outer-boundary vertices of Q
    each exit directly to their own distinct outer vertex in O_set!!
    WAIT A SECOND!! Look at Opus's heuristic in row 836 L248:
    Opus wrote: "for larger Q only F = a breadth-first spanning tree of Q plus ONE outward link"!
    A SINGLE spanning tree of Q plus ONE outward link leaves |Q|-1 internal links fixed and ONLY 1 boundary link fixed,
    WHEREAS EVERY VERTEX OF Q HAS 4 TRANSVERSE LINKS TO DISTINCT OUTER VERTICES IN (x_3, x_4)!!
    Wait: every admissible forest of maximal size fixes |Q| links either way!
    Which |Q| links should be fixed to minimize (I - C^F)^{-1} b^{(F, j)}?
    The links CLOSEST to event j (especially links in P_j that touch Q!)!
    Let's optimize F_j per event j by greedy / local-swap search over size-|Q| admissible forests!
    """
    Q, B_links, O_set, plaquettes, Ev_links = build_block_geometry(Q_list)
    n_BB, n_BEv = shared_plaq_counts(B_links, Ev_links, plaquettes)
    nb = len(B_links)
    nev = len(Ev_links)
    x_flt = beta_flt / 4.0

    Q_sorted = sorted(Q)
    adj = {v: [] for v in Q_sorted}
    for i, (u, v) in enumerate(B_links):
        if u in Q:
            adj[u].append((v, i))
        if v in Q:
            adj[v].append((u, i))

    def eval_forest_for_event(parent_map, j):
        F = {e_idx for (_, e_idx) in parent_map.values()}
        free = [c for c in range(nb) if c not in F]
        m = len(free)
        A_flt = [[(1.0 if r == c else -x_flt * n_BB[free[r]][free[c]]) for c in range(m)] for r in range(m)]
        b_flt = [x_flt * n_BEv[free[r]][j] for r in range(m)]
        u = solve_float(A_flt, b_flt)
        if u is None or any(val < -1e-12 for val in u):
            return 1e9
        return sum(u)

    chosen_forests = []
    total_flt = 0.0
    for j in range(nev):
        # Start with every v in Q pointing to +e_3 outer vertex (guaranteed acyclic, |F| = |Q|!)
        parent_map = {}
        for v in Q_sorted:
            w_out = (v[0], v[1], v[2] + 1, v[3])
            for w, e_idx in adj[v]:
                if w == w_out:
                    parent_map[v] = (w, e_idx)
                    break
        best_val = eval_forest_for_event(parent_map, j)

        # Coordinate-descent local search over parent choices for each v in Q!
        improved = True
        while improved:
            improved = False
            for v in Q_sorted:
                old_choice = parent_map[v]
                for w, e_idx in adj[v]:
                    if (w, e_idx) == old_choice:
                        continue
                    # Check no cycle and no duplicate edge
                    used_edges = {ei for u_k, (_, ei) in parent_map.items() if u_k != v}
                    if e_idx in used_edges:
                        continue
                    curr = w
                    cycle = False
                    while curr in Q:
                        if curr == v:
                            cycle = True
                            break
                        curr = parent_map[curr][0]
                    if cycle:
                        continue
                    parent_map[v] = (w, e_idx)
                    val = eval_forest_for_event(parent_map, j)
                    if val < best_val - 1e-12:
                        best_val = val
                        old_choice = (w, e_idx)
                        improved = True
                    else:
                        parent_map[v] = old_choice
        F_best = frozenset(ei for (_, ei) in parent_map.values())
        chosen_forests.append(F_best)
        total_flt += best_val
    print(f"Local-search optimized float alpha at beta={beta_flt}: {total_flt / nb:.8f}")
    return chosen_forests


if __name__ == "__main__":
    Q_2x2 = [(x, y, 0, 0) for x in range(2) for y in range(2)]
    forests_2x2 = generate_all_admissible_forests(*build_block_geometry(Q_2x2)[:3])
    print(f"=== Unit Square Q_2x2 ({len(forests_2x2)} admissible forests) ===")
    for b in [Fraction(2, 5), Fraction(101, 250), Fraction(20205, 50000)]:
        exact_verify_block_at_beta("Q_2x2", Q_2x2, forests_2x2, b)

    print("\n=== 3x3 Planar Square Q_3x3 (Exact Rational Verification via Coordinate-Descent Forests) ===")
    Q_3x3 = [(x, y, 0, 0) for x in range(3) for y in range(3)]
    cand_3x3 = greedy_best_forests_large_block(Q_3x3, 0.418)
    for b in [Fraction(418, 1000), Fraction(419, 1000), Fraction(420, 1000)]:
        exact_verify_block_at_beta("Q_3x3", Q_3x3, sorted(set(cand_3x3), key=lambda s: sorted(s)), b)
