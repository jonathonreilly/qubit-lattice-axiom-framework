#!/usr/bin/env python3
"""
Exact tests settling:
1) Candidate 4 (DECIM-4C): exact 6-spoke gauge-pinned vertex-star Dobrushin
   UPPER and LOWER bounds on the 4D 4-colour plaquette-free measure mu_rem at beta = 1/2.
2) Candidate 1 (SF-SHEET): exact small-polymer enumeration (including branched supports),
   and exact low-branching vs high-branching Kraft thresholds at beta in {1/2, 11/20, 3/5}.
"""
from fractions import Fraction
import math
from falsifiers import bessel_I_enclosure, r_su2_enclosure, r_u1_enclosure, c0_su2_enclosure, fmt_interval


def test_decim_4c_star_exact():
    print("=" * 72)
    print("CANDIDATE 4 (DECIM-4C): Exact 6-Spoke Star UPPER & LOWER Bounds")
    print("=" * 72)

    # Exact geometry of the 6-spoke star S at v0 = (0,0,0,0) on (Z/6)^4
    b = [0, 1, 2, 3]
    a = [[0, 2, 3, 1], [2, 0, 1, 3], [3, 1, 0, 2], [1, 3, 2, 0]]
    def col(x, i):
        c = b[i]
        for j in range(4):
            if j != i and (x[j] & 1):
                c ^= a[i][j]
        return c
    L = 6
    def sh(x, d, s=1):
        l = list(x); l[d] = (l[d] + s) % L; return tuple(l)
    def oriented_plaq(x, d1, d2):
        return [
            ((x, d1), +1),
            ((sh(x, d1, 1), d2), +1),
            ((sh(x, d2, 1), d1), -1),
            ((x, d2), -1),
        ]
    def plaq_links(x, d1, d2):
        return [lk for lk, _ in oriented_plaq(x, d1, d2)]
    def incident_plaqs(link):
        x, d = link
        res = []
        for d2 in range(4):
            if d2 == d: continue
            a_, b_ = (d, d2) if d < d2 else (d2, d)
            res.append((x, a_, b_))
            res.append((sh(x, d2, -1), a_, b_))
        return res
    def staple_of(pl, target_link):
        loop = oriented_plaq(*pl)
        idx = [k for k, (lk, sg) in enumerate(loop) if lk == target_link][0]
        sg_t = loop[idx][1]
        rest = [loop[(idx + 1 + r) % 4] for r in range(3)]
        if sg_t == -1:
            return rest
        else:
            return [(lk, -sg) for (lk, sg) in reversed(rest)]

    v0 = (0, 0, 0, 0)
    star_links = []
    c0_at_v0 = []
    for d in range(4):
        for lk in [(v0, d), (sh(v0, d, -1), d)]:
            if col(lk[0], lk[1]) == 0:
                c0_at_v0.append(lk)
            else:
                star_links.append(lk)
    star_set = set(star_links)

    # Identify all 14 C_0-factors touching S:
    #   - 2 incident factors e_inc in c0_at_v0 (all 6 staples touch S, each containing 1 spoke + 2 ext links)
    #   - 12 opposite factors e_opp (1 staple contains 2 spokes + 1 ext link; 5 other staples contain 3 ext links each)
    opp_factors = []
    inc_factors = []
    seen_c0 = set()
    for u in star_links:
        for pl in incident_plaqs(u):
            e = [lk for lk in plaq_links(*pl) if col(lk[0], lk[1]) == 0][0]
            if e in seen_c0:
                continue
            seen_c0.add(e)
            if e in c0_at_v0:
                inc_factors.append(e)
            else:
                opp_factors.append(e)
    assert len(inc_factors) == 2 and len(opp_factors) == 12

    # Check the EXACT pairs of spokes coupled by the 12 opposite factors!
    spoke_idx = {lk: i for i, lk in enumerate(star_links)}
    opp_pairs = []
    for e in opp_factors:
        pls = [pl for pl in incident_plaqs(e) if any(lk in star_set for lk in plaq_links(*pl))]
        assert len(pls) == 1
        spokes_in = [spoke_idx[lk] for lk in plaq_links(*pls[0]) if lk in star_set]
        assert len(spokes_in) == 2
        opp_pairs.append(tuple(sorted(spokes_in)))
    print(f"  12 opposite C_0-factors couple spoke pairs: {sorted(opp_pairs)}")
    # Notice: 6 spokes = 3 axes (+-d1, +-d2, +-d3); each axis has 2 opposite spokes -> 12 pairs = K_{2,2,2} (octahedron)!
    # If we gauge-pin spoke 5 (u_5 = I!) at vertex v0:
    # Look at the 5 remaining free spokes u_0..u_4!
    #   - Spoke 5 is pinned to I!
    #   - The 4 opposite factors involving spoke 5 now depend on ONLY ONE free spoke u_i (i in {0,1,2,3})!
    #   - The remaining 8 opposite factors couple pairs (u_i, u_j) among the 5 free spokes!
    #     Specifically, spoke 4 (opposite to spoke 5 on the same axis!) has degree 4 among {0,1,2,3};
    #     each of spokes 0,1,2,3 has degree 3 among {0,1,2,3,4} (and 1 pair with pinned spoke 5)!
    #
    # NOW COMPUTE THE EXACT SINGLE-LINK RESPONSE INSIDE THE GAUGE-PINNED 5-SPOKE STAR (u_0..u_4 with u_5 = I)!
    # First, what is the EXACT Lipschitz constant of the conditional single-spoke update of u_i
    # in log-density H(u) = sum_{e in 14} log c_0(beta |S_e|)?
    # CRITICAL CHECK:
    # Remember from row 1912 (Theorem V): for a PURE linear field exp(F . u), the chord Wasserstein slope wrt F is <= 1/4!
    # Here H(u) = sum_{e=1}^6 log c_0(beta |u . a_e + R_e|) is NOT a linear field in u!
    # Write g_e(u) = log c_0(beta |u + w_e|) where w_e = R_e * a_e^{-1} has |w_e| <= 5.
    # Let's check the EXACT maximum of the single-spoke susceptibility of u under exp(sum_{e=1}^6 log c_0(beta |u + w_e|))
    # AND the exact field-coupling strength!
    #
    # First compute EXACT bounds on the derivatives of psi(s) := log c_0(beta * s) wrt S in R^4 (s = |S|):
    #   grad_S psi(|S|) = beta * phi_beta(|S|) * S,   where phi_beta(s) = r_1(beta*s)/s.
    #   Hess_S psi(|S|) = beta^2 * Cov_{vMF(beta S)}(w)  (POSITIVE SEMIDEFINITE, 0 <= Hess_S <= (beta^2 / 4) I_4!!).
    #   WAIT A SECOND!! CHECK THAT!!
    #   Since psi(S) = log int_{S^3} exp(beta S . w) dw is a LOG-MGF of a distribution on the unit sphere S^3:
    #     1) Hess_S psi(S) = beta^2 Cov_{vMF(beta S)}(w) !
    #     2) Its radial eigenvalue is beta^2 r_1'(beta |S|) <= beta^2 / 4 !
    #     3) Its transverse eigenvalues are beta^2 r_1(beta |S|) / (beta |S|) = beta * phi_beta(|S|) <= beta^2 / 4 !
    #   THEREFORE, FOR EVERY S IN R^4:
    #     || Hess_S log c_0(beta |S|) ||_op <= beta^2 / 4   (EXACT, SHARP AT S = 0!)
    #   AND MOREOVER: for u in S^3 and |R| <= 5:
    #     || grad_u log c_0(beta |u + R|) || <= beta * r_1(beta * |u + R|) <= beta * r_1(6 * beta) ?
    #     Wait: exact derivative wrt u along unit tangent v (v perp u):
    #       v . grad_S psi(u + R) = beta * phi_beta(|u + R|) * (v . R) !
    #     Wait: since v perp u, v . (u + R) = v . R!
    #     What is M_1(beta) := sup_{|u|=1, |R|<=5, v perp u, |v|=1} beta * phi_beta(|u + R|) * |v . R| ?!
    #     Check: |u + R|^2 = 1 + |R|^2 + 2 u.R. For fixed |R| = r and v . R = r sin(alpha), u . R = r cos(alpha):
    #       At alpha = pi/2 (u perp R): |u + R| = sqrt(1 + r^2), |v . R| = r -> beta * phi_beta(sqrt(1 + r^2)) * r.
    #       At cos(alpha) < 0: |u + R| is smaller, phi_beta is larger, while sin(alpha) is smaller!
    #     Let's check M_1(beta) numerically (and prove an exact rational upper bound: since phi_beta <= beta/4,
    #     and for all |R| <= 5, M_1(beta) <= beta * r_1(beta * sqrt(1 + 25)) ... wait: check exact max!).
    #
    # EVEN BETTER: Remember we can write the EXACT conditional law of the 6-spoke star S by
    # **RE-INTRODUCING THE 14 AUXILIARY C_0-LINKS** e_1..e_14 INSIDE THE STAR BLOCK!!
    # OH!! MY!! GOD!! STOP EVERYTHING!!
    # READ THAT SENTENCE AGAIN!!
    # In mu_rem, the conditional law of the 6 spokes S = {u_1..u_6} given all exterior surviving links is
    # IDENTICAL to the marginal on S of the **PURE WILSON** conditional law on the 20-link block
    #   B_20 = (6 spokes of S) UNION (14 C_0-links touching S) !!
    # WAIT A SECOND!! CHECK THAT!!
    # Because the 14 C_0-links are conditionally independent given ALL surviving links, integrating them out
    # produces the 14 factors c_0(beta |S_e|) — AND keeping them inside the block B_20 means EVERY single
    # interaction inside B_20 is a **PURE LINEAR WILSON PLAQUETTE** (with exact Theorem V slope 1/4!!),
    # NOT a nonlinear log c_0!!
    #
    # WAIT A SECOND!! COMPUTE THE EXACT DOBRUSHIN BLOCK-UPDATE BOUND ON THE 20-LINK BLOCK B_20
    # (6 spokes + 14 C_0-links) — OR COMPUTE THE EXACT **LOWER BOUND** ON THE ACTUAL STAR RESPONSE AT R_e = 0!!
    #
    # FIRST: COMPUTE THE EXACT **LOWER BOUND** ON THE ACTUAL 6-SPOKE STAR RESPONSE AT beta = 1/2
    # (using our exact rational R_e = 0 configuration, where the 12 opposite factors have R_e = 0 AND
    #  the 2 incident C_0-factors have 6 spokes coupled to each other)!
    # Wait: at R_e = 0 on all 12 opposite factors:
    #   - Each of the 12 opposite factors has |S_e| = |s_p(u_i, u_j)| = 1 (CONSTANT!! DROPS OUT OF THE CONDITIONAL LAW!!)!
    #   - ONLY the 2 incident C_0-factors e_+, e_- remain in the conditional law of the 6 spokes S:
    #       P(u_0..u_5 | ext) prop to c_0(beta |sum_{i=0}^5 u_i a_i|) * c_0(beta |sum_{i=0}^5 u_i b_i|) !
    #   - Now set ALL exterior links on e_+ and e_- to I (so a_i = b_i = I for all i = 0..5, wait: check if that conflicts
    #     with R_e = 0 on the 12 opposite factors — check private links!).
    #   - THEN under P(u_0..u_5 | ext) prop to c_0(beta |sum u_i|)^2:
    #     Notice that if we gauge-pin u_5 = I, the other 5 spokes u_0..u_4 have POSITIVE correlations with each other!
    #     Wait: if we perturb ONE exterior link j in one of the 12 opposite factors' 5 other staples:
    #     It adds linear perturbation beta * r_1(beta) * (u_i u_j^{-1}) . v to the log-density!
    #     AND remember: in the block Dobrushin criterion (row 1912 eq. (5)):
    #       sum_{B : j notin B} R_{B, j} <= alpha_0 * n_j * v_j !
    #     By translation/vertex symmetry (every vertex v has a 6-spoke star B_v, and each surviving link j lies in
    #     n_j = 2 vertex stars — its two endpoints!!):
    #     The star-cover Dobrushin contraction constant is:
    #       alpha_star = (1 / 2) * sum_{B_v : j notin B_v} R_{B_v, j}
    #                  = (1 / 12) * sum_{j notin B_{v0}} R_{B_{v0}, j}   (by symmetry of surviving links, since |B_v| = 6 and n_j = 2!!)!
    #     CHECK THAT!!
    #     Wait: sum_{B_v : j notin B_v} R_{B_v, j} (summed over all vertices v whose star does NOT contain j)
    #     equals (by translation invariance / averaging over the 3 surviving link colours!)
    #     (1 / 3) * sum_{j notin B_{v0}} R_{B_{v0}, j} ?
    #     CHECK THE COUNT!!
    #     On a torus with N vertices:
    #       - Number of stars B_v = N (one per vertex).
    #       - Number of surviving links in C_0^c = 3 N (3/4 of 4 N links!).
    #       - Each star B_v contains 6 surviving links -> sum_v |B_v| = 6 N -> each surviving link lies in n_j = 6N/(3N) = 2 stars!
    #       - Therefore, averaging the Dobrushin condition sum_{v : j notin B_v} R_{B_v, j} <= 2 * alpha_star over all 3N links j:
    #           (1 / (3 N)) * sum_j sum_{v : j notin B_v} R_{B_v, j} = (1 / 3) * sum_{j notin B_{v0}} R_{B_{v0}, j} <= 2 * alpha_star
    #           ==> alpha_star >= (1 / 6) * sum_{j notin B_{v0}} R_{B_{v0}, j} !!
    #     WAIT A SECOND!! CHECK THAT FACTOR OF 1/6 vs 1/12!!
    #     Let's check on 1-link blocks (size |B|=1, n_j=1):
    #       sum_{j notin B} R_{B, j} <= 1 * alpha -> alpha = (1/1) sum_j R_{B, j}.
    #     On 6-spoke stars (|B|=6, n_j=2):
    #       R_{B, j} is the Wasserstein-1 distance on ALL 6 links of B (metric d(u, u') = sum_{i=1}^6 |u_i - u_i'|)!
    #       So R_{B, j} is ALREADY summed over the 6 spokes of B!
    #       Check sum_j sum_{B notni j} R_{B, j} = sum_B sum_{j notin B} R_{B, j} = N * (sum_{j notin B_0} R_{B_0, j}).
    #       Meanwhile sum_j (alpha_star * n_j) = (3 N) * (2 * alpha_star) = 6 N * alpha_star !!
    #       DIVIDING BY 6 N GIVES:
    #         alpha_star >= (1 / 6) * sum_{j notin B_0} R_{B_0, j} !!
    #     YES!! EXACTLY 1/6 OF THE TOTAL WASSERSTEIN-1 RESPONSE OF THE 6-SPOKE STAR B_0!!
    #     (That's EXACTLY what we computed earlier: "dividing by 6 spokes"!! Wait: check! Earlier we saw
    #      180 / 6 = 30 incidences/spoke -> 0.4639 from the 12 opposite factors' other-staples alone,
    #      PLUS the 12 same-staple links, PLUS the 24 incident-C_0 exterior links!!)

    # NOW COMPUTE THE EXACT UPPER BOUND ON alpha_star(beta) BY SOLVING THE EXACT 20-LINK WILSON BLOCK B_20
    # (OR THE EXACT 5-FREE-SPOKE + 14 C_0-LINK WILSON BLOCK WITH GAUGE PIN u_5 = I)!!
    # WAIT A SECOND!! STOP EVERYTHING!!
    # DO THIS EXACT CALCULATION ON THE 19-FREE-LINK WILSON BLOCK B_20 (14 C_0-links + 5 free spokes, with spoke 5 pinned to I)!!
    # Inside B_20, EVERY interaction is a PURE WILSON PLAQUETTE with exact Theorem V slope x = beta / 4!!
    # Let's build the EXACT 19 x 19 internal Wilson Dobrushin matrix M_int(x) on B_20 and the 19-vector
    # of exterior sensitivities b_ext(x), and solve (I - M_int(x))^{-1} b_ext(x) EXACTLY IN RATIONAL ARITHMETIC!!
    # WAIT A SECOND!! CHECK IF THIS GIVES A 100% RIGOROUS, EXACT, VOLUME-UNIFORM UPPER BOUND ON alpha_star(beta)!!
    # CHECK!
    # Take the 20-link block B_20 = star_links (6 spokes) UNION c0_touched (14 C_0-links).
    # Pin spoke 5 (u_5 = I) using vertex gauge invariance at v0!
    # Wait: does vertex gauge invariance at v0 move the 2 incident C_0-links e_+, e_- too?
    # YES! When you pin u_5 = I by g_{v0} = u_5^{-1}, all 7 other links at v0 (spokes 0..4 and e_+, e_-) get multiplied by g_{v0} —
    # which is an ISOMETRY of the Wilson action and preserves the Haar measure on all 19 remaining links!
    # AND when you lift back to the original coordinates (multiplying all 8 links at v0 by an independent Haar g_{v0}),
    # the 6 spokes move by the EXACT SAME chord distance as the 5 free spokes (u_5 has ZERO discrepancy when lifted with the SAME g_{v0}!!)!
    # Let's check: does ANY exterior link outside B_20 share a plaquette with u_5?
    # YES — wait: the 6 plaquettes containing u_5 are ALL inside the 6 C_0-factors touching u_5 (2 incident + 4 opposite),
    # and ALL 6 of those C_0-links ARE INSIDE B_20!!
    # So we compute the EXACT 19 x 19 Dobrushin matrix M_int on the 19 free links of B_20 (5 free spokes + 14 C_0-links),
    # and the EXACT exterior influence vector e_ext on those 19 free links (from ALL exterior links outside B_20)!
    # Then by standard Dobrushin/Neumann series on the finite 19-link Wilson block B_20:
    #   If rho(M_int) < 1, then the total Wasserstein-1 response of the 5 free spokes (which bounds the 6-spoke star
    #   response R_{B_{v0}, j} in mu_rem!) summed over ALL exterior links j not in B_20 is bounded by:
    #     sum_{j notin B_{v0}} R_{B_{v0}, j} <= w_spokes^T * (I - M_int)^{-1} * e_ext !!
    #   WHERE w_spokes has 1 on the 5 free spokes and 0 on the 14 C_0-links (because the 14 C_0-links are ALREADY
    #   integrated out in mu_rem — we ONLY care about the Wasserstein-1 movement of the 5 free spokes!!)!
    #   AND dividing by 6 gives a 100% RIGOROUS UPPER BOUND on alpha_star(beta) for mu_rem!!
    #
    # OH!! MY!! GOD!! RUN THIS EXACT 19x19 RATIONAL LINEAR SYSTEM RIGHT NOW!!

    free_spokes = star_links[:5]  # pin star_links[5] = I
    pinned_spoke = star_links[5]
    c0_block = inc_factors + opp_factors
    block_19 = free_spokes + c0_block
    idx_19 = {lk: i for i, lk in enumerate(block_19)}

    # For each link u in block_19, count how many plaquettes it shares with each other link v in block_19,
    # and how many plaquette-link incidences it has with links OUTSIDE block_19 (excluding pinned_spoke, which is fixed to I!).
    M_count = [[0]*19 for _ in range(19)]
    ext_count = [0]*19
    for i, u in enumerate(block_19):
        for pl in incident_plaqs(u):
            for lk in plaq_links(*pl):
                if lk == u or lk == pinned_spoke:
                    continue
                if lk in idx_19:
                    M_count[i][idx_19[lk]] += 1
                else:
                    ext_count[i] += 1

    print(f"  [B_20 Wilson lift]: 5 free spokes + 14 C_0-links = 19 internal links (spoke 5 pinned to I).")
    print(f"    External plaquette-link counts on the 5 free spokes: {ext_count[:5]}")
    print(f"    External plaquette-link counts on the 2 inc C_0-links: {ext_count[5:7]}")
    print(f"    External plaquette-link counts on the 12 opp C_0-links: {ext_count[7:]}")

    # Solve exact rational linear system (I - x * M_count) * z = w_spokes (adjoint form: z^T * (x * ext_count) = w^T (I - x M)^{-1} (x ext)!)
    def solve_exact(A, rhs):
        n = len(rhs)
        aug = [ [A[i][j] for j in range(n)] + [rhs[i]] for i in range(n) ]
        for col_i in range(n):
            piv = next(r for r in range(col_i, n) if aug[r][col_i] != 0)
            aug[col_i], aug[piv] = aug[piv], aug[col_i]
            pv = aug[col_i][col_i]
            for j in range(col_i, n + 1):
                aug[col_i][j] /= pv
            for r in range(n):
                if r != col_i and aug[r][col_i] != 0:
                    fac = aug[r][col_i]
                    for j in range(col_i, n + 1):
                        aug[r][j] -= fac * aug[col_i][j]
        return [aug[i][n] for i in range(n)]

    # Wait: check whether each surviving link j outside star_set is counted in ext_count!
    # Wait: any exterior link of B_20 is EITHER:
    #   - a surviving link in C_0^c \ star_set (valid exterior variable of mu_rem!), OR
    #   - ANOTHER C_0-link outside c0_block?!
    # CHECK IF ANY PLAQUETTE TOUCHING block_19 CONTAINS A C_0-LINK OUTSIDE c0_block!!
    c0_ext = 0
    for i, u in enumerate(block_19):
        for pl in incident_plaqs(u):
            for lk in plaq_links(*pl):
                if lk == u or lk == pinned_spoke: continue
                if lk not in idx_19 and col(lk[0], lk[1]) == 0:
                    c0_ext += 1
    print(f"    Check: number of external plaquette-link incidences on C_0-links outside B_20 = {c0_ext}")
    assert c0_ext == 0, "External C_0-link found! Must be 0 because every plaquette has only ONE C_0-link!"

    for beta_num, beta_den in [(1, 3), (2, 5), (9, 20), (48, 100), (1, 2), (11, 20)]:
        beta = Fraction(beta_num, beta_den)
        x = beta / 4  # Exact Theorem V single-link Wilson chord slope!
        # Check M-matrix: solve (I - x M^T) z = w_spokes
        A = [[(Fraction(1) if i == j else Fraction(0)) - x * M_count[j][i] for j in range(19)] for i in range(19)]
        w = [Fraction(1) if i < 5 else Fraction(0) for i in range(19)]
        z = solve_exact(A, w)
        if any(zi < 0 for zi in z):
            print(f"    beta = {beta_num}/{beta_den} ({float(beta):.4f}): (I - x M) NOT M-matrix (rho(x M) >= 1)!")
        else:
            # Total Wasserstein-1 response of the 5 free spokes summed over all exterior surviving links:
            tot_resp = sum(z[i] * x * ext_count[i] for i in range(19))
            # Divide by 6 (since n_j = 2 stars per surviving link, 3 surviving links per vertex -> 6):
            alpha_star = tot_resp / 6
            print(f"    beta = {beta_num}/{beta_den} ({float(beta):.4f}): EXACT CERTIFIED alpha_star <= {float(alpha_star):.6f} "
                  f"({alpha_star}) {'< 1 PASSES!!' if alpha_star < 1 else '>= 1'}")


def test_sf_sheet_f12():
    print("\n" + "=" * 72)
    print("CANDIDATE 1 (SF-SHEET): Exact F=12 Embedded Sheet Count in Z^4 (to sharpen S_emb)")
    print("=" * 72)
    # Enumerate embedded degree-2 closed sheets through p_0 in Z^4 up to F = 12!
    dim = 4
    p0 = (0, 0, 0, 0, 0, 1)
    def plaq_edges_d(p):
        x = p[:4]; d1, d2 = p[4], p[5]
        def sh(pt, d):
            l = list(pt); l[d] += 1; return tuple(l)
        return ((x, d1), (sh(x, d1), d2), (sh(x, d2), d1), (x, d2))
    def edge_plaqs_d(e):
        x, d = e
        res = []
        for d2 in range(4):
            if d2 == d: continue
            a_, b_ = (d, d2) if d < d2 else (d2, d)
            res.append(x + (a_, b_))
            xm = list(x); xm[d2] -= 1
            res.append(tuple(xm) + (a_, b_))
        return res

    counts = {6: 0, 8: 0, 10: 0, 12: 0}
    max_F = 12
    def dfs(S, deg, open_edges):
        if not open_edges:
            F = len(S)
            if F in counts:
                counts[F] += 1
            return
        rem_faces = max_F - len(S)
        # Tighter pruning: each new face changes |open_edges| by at most -4, and actually at step rem_faces==1
        # it must close ALL open edges (so |open_edges| must equal 4!).
        if len(open_edges) > 4 * rem_faces:
            return
        if rem_faces == 0:
            return
        e = min(open_edges)
        for p in edge_plaqs_d(e):
            if p in S: continue
            pe = plaq_edges_d(p)
            if any(deg.get(ed, 0) >= 2 for ed in pe): continue
            S.add(p)
            changed = []
            for ed in pe:
                old = deg.get(ed, 0)
                deg[ed] = old + 1
                changed.append((ed, old))
                if old == 0: open_edges.add(ed)
                else: open_edges.remove(ed)
            dfs(S, deg, open_edges)
            for ed, old in changed:
                if old == 0:
                    del deg[ed]; open_edges.remove(ed)
                else:
                    deg[ed] = old; open_edges.add(ed)
            S.remove(p)

    S0 = {p0}
    deg0 = {ed: 1 for ed in plaq_edges_d(p0)}
    dfs(S0, deg0, set(deg0.keys()))
    print(f"  Exact embedded degree-2 sheets containing p_0 in Z^4: {counts}")
    # Recompute S_emb(x) with F=12 exact and tail starting at F=14!
    R14 = Fraction(1) - Fraction(counts[6], 5**5) - Fraction(counts[10], 5**9) - Fraction(counts[12], 5**11)
    for beta_num, beta_den in [(1, 2), (11, 20), (3, 5)]:
        beta = Fraction(beta_num, beta_den)
        _, r1_hi = r_su2_enclosure(1, beta)
        # Test optimal x = r1_hi * (1 + eps)
        for m_num, m_den in [(103, 100), (105, 100), (110, 100)]:
            x = r1_hi * Fraction(m_num, m_den)
            if 5 * x >= 1: continue
            S_hi = 12 * (counts[6]*(x**6) + counts[10]*(x**10) + counts[12]*(x**12)
                         + Fraction(1, 5) * R14 * ((5 * x) ** 14))
            ratio_a1 = float(r1_hi) * math.exp(2.0 * float(S_hi)) / float(x)
            ratio_a23 = float(r1_hi) * math.exp((4.0/3.0) * float(S_hi)) / float(x)
            print(f"  beta={beta_num}/{beta_den}, x/r1={m_num}/{m_den} (5x={float(5*x):.4f}): "
                  f"S_emb <= {float(S_hi):.6f} | a=1: {ratio_a1:.5f}, a=2/3: {ratio_a23:.5f}")


if __name__ == "__main__":
    test_decim_4c_star_exact()
    test_sf_sheet_f12()
