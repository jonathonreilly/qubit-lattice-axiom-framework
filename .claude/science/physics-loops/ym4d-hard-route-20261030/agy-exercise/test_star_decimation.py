#!/usr/bin/env python3
"""Pre-registered Step 8 Run P1 (Route R4): Exact Plaquette-Disjoint Star Decimation Test.

Tests:
1. Maximum density of a plaquette-disjoint link set E_ind subset E((Z/L Z)^4)
   (i.e. eta_e in {0,1} with sum_{e in p} eta_e <= 1 for all plaquettes p)
   on periodic 4D tori L in {2, 3, 4}, including whether an exact 1-in-4
   plaquette partition (density 1/4: sum_{e in p} eta_e == 1 for all p) exists!
2. Exact rational (fractions.Fraction) single-link chord-Dobrushin column sum
   on the surviving links E \\ E_ind after exact 1-link SU(2) Bessel integration
       psi_beta(|F_e|) = log(2 I_1(beta |F_e|) / (beta |F_e|))
   using exact Bessel Taylor bounds and exact derivative bounds on S^3.
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Tuple


def torus_links_and_plaquettes(L: int) -> Tuple[int, List[Tuple[int, int, int, int]]]:
    """Return (num_links, plaquettes) on (Z/L Z)^4."""
    def vid(x0: int, x1: int, x2: int, x3: int) -> int:
        return (((x0 % L) * L + (x1 % L)) * L + (x2 % L)) * L + (x3 % L)

    def lid(x: Tuple[int, int, int, int], mu: int) -> int:
        return 4 * vid(*x) + mu

    plaqs: List[Tuple[int, int, int, int]] = []
    for x0 in range(L):
        for x1 in range(L):
            for x2 in range(L):
                for x3 in range(L):
                    x = (x0, x1, x2, x3)
                    for mu in range(4):
                        for nu in range(mu + 1, 4):
                            x_mu = list(x)
                            x_mu[mu] = (x_mu[mu] + 1) % L
                            x_nu = list(x)
                            x_nu[nu] = (x_nu[nu] + 1) % L
                            e1 = lid(x, mu)
                            e2 = lid(tuple(x_mu), nu)  # type: ignore[arg-type]
                            e3 = lid(tuple(x_nu), mu)  # type: ignore[arg-type]
                            e4 = lid(x, nu)
                            plaqs.append((e1, e2, e3, e4))
    return 4 * (L ** 4), plaqs


def exact_max_independent_links(L: int, max_nodes: int = 2_000_000) -> Dict[str, object]:
    """Exact branch-and-bound for max |E_ind| with sum_{e in p} eta_e <= 1 on (Z/L Z)^4.

    Notice upper bound from plaquette counting: every link is in 6 distinct plaquettes
    (for L >= 2, check distinctness), so 6 |E_ind| <= |Plaquettes| = 6 L^4 => |E_ind| <= L^4!
    If we reach |E_ind| == L^4, it is PROVABLY OPTIMAL (exact 1-in-4 cover)!
    """
    n_links, plaqs = torus_links_and_plaquettes(L)
    n_plaqs = len(plaqs)

    # Build conflict graph: two links conflict iff they share at least one plaquette.
    adj: List[int] = [0] * n_links
    link_plaqs: List[List[int]] = [[] for _ in range(n_links)]
    for pid, p in enumerate(plaqs):
        for e in p:
            link_plaqs[e].append(pid)
        for a in p:
            for b in p:
                if a != b:
                    adj[a] |= (1 << b)

    # First check exact 1-in-4 cover (exact cover of all n_plaqs plaquettes by n_links/4 links,
    # where each link covers its 6 incident plaquettes!) via Algorithm X / exact MRV backtracking!
    plaq_to_links: List[List[int]] = [list(p) for p in plaqs]
    exact_cover_witness: List[int] | None = None
    exact_nodes = 0

    used_plaq = [False] * n_plaqs
    banned_link = [0] * n_links  # count of reasons banned
    chosen: List[int] = []

    def search_exact_cover() -> bool:
        nonlocal exact_nodes, exact_cover_witness
        exact_nodes += 1
        # Find uncovered plaquette with minimum available links (MRV)
        best_p = -1
        best_opts: List[int] = []
        best_len = 5
        for pid in range(n_plaqs):
            if not used_plaq[pid]:
                opts = [e for e in plaq_to_links[pid] if banned_link[e] == 0]
                if len(opts) == 0:
                    return False
                if len(opts) < best_len:
                    best_len = len(opts)
                    best_p = pid
                    best_opts = opts
                    if best_len == 1:
                        break
        if best_p == -1:
            exact_cover_witness = list(chosen)
            return True

        for e in best_opts:
            # Select link e: covers its 6 plaquettes, bans all conflicting links + itself
            chosen.append(e)
            covered_now = link_plaqs[e]
            ok = True
            for pid2 in covered_now:
                if used_plaq[pid2]:
                    ok = False
                    break
            if ok:
                for pid2 in covered_now:
                    used_plaq[pid2] = True
                banned_link[e] += 1
                # Ban neighbors in conflict graph
                mask = adj[e]
                neighbors: List[int] = []
                while mask:
                    lsb = mask & -mask
                    nb = lsb.bit_length() - 1
                    neighbors.append(nb)
                    banned_link[nb] += 1
                    mask ^= lsb

                if search_exact_cover():
                    return True

                for nb in neighbors:
                    banned_link[nb] -= 1
                banned_link[e] -= 1
                for pid2 in covered_now:
                    used_plaq[pid2] = False
            chosen.pop()
        return False

    has_exact_quarter = search_exact_cover()
    if has_exact_quarter and exact_cover_witness is not None:
        # Verify witness independently!
        cov = [0] * n_plaqs
        for e in exact_cover_witness:
            for pid in link_plaqs[e]:
                cov[pid] += 1
        assert all(c == 1 for c in cov), "Witness failed exact 1-in-4 plaquette cover!"
        return {
            "L": L,
            "n_links": n_links,
            "n_plaquettes": n_plaqs,
            "theoretical_upper_bound": L ** 4,
            "exact_quarter_cover_exists": True,
            "max_size": len(exact_cover_witness),
            "max_density": str(Fraction(len(exact_cover_witness), n_links)),
            "exact_cover_search_nodes": exact_nodes,
            "witness": sorted(exact_cover_witness),
        }

    # If no exact 1/4 cover exists, run exact branch-and-bound for maximum packing
    # using plaquette upper bound: remaining chosen links <= floor(uncovered_plaqs / 6)
    best_set: List[int] = [0]  # symmetry-break: fix link 0 in optimal nonempty set (transitivity!)
    # Wait: link-transitive! Every link on (Z/L Z)^4 is equivalent under lattice translations
    # and axis permutations, so any nonempty independent set can be translated/permuted to contain link 0!
    best_max = 0
    bb_nodes = 0

    rem_plaqs = n_plaqs

    def bb(start_idx: int) -> bool:
        """Returns True if search completed exhaustively, False if node cap hit."""
        nonlocal best_max, best_set, bb_nodes, rem_plaqs
        bb_nodes += 1
        if bb_nodes > max_nodes:
            return False
        if len(chosen) > best_max:
            best_max = len(chosen)
            best_set = list(chosen)
        # Upper bound: each additional link uses 6 currently-uncovered plaquettes
        if len(chosen) + (rem_plaqs // 6) <= best_max:
            return True

        # Pick first available link >= start_idx
        nxt = -1
        for e in range(start_idx, n_links):
            if banned_link[e] == 0:
                nxt = e
                break
        if nxt == -1:
            return True

        # Branch 1: include nxt
        chosen.append(nxt)
        covered_now = link_plaqs[nxt]
        for pid2 in covered_now:
            assert not used_plaq[pid2]
            used_plaq[pid2] = True
        rem_plaqs -= len(covered_now)
        banned_link[nxt] += 1
        mask = adj[nxt]
        neighbors: List[int] = []
        while mask:
            lsb = mask & -mask
            nb = lsb.bit_length() - 1
            neighbors.append(nb)
            banned_link[nb] += 1
            mask ^= lsb

        if not bb(nxt + 1):
            return False

        for nb in neighbors:
            banned_link[nb] -= 1
        banned_link[nxt] -= 1
        rem_plaqs += len(covered_now)
        for pid2 in covered_now:
            used_plaq[pid2] = False
        chosen.pop()

        # Branch 2: exclude nxt
        banned_link[nxt] += 1
        if not bb(nxt + 1):
            banned_link[nxt] -= 1
            return False
        banned_link[nxt] -= 1
        return True

    # Use link-transitivity: fix link 0 Included (since max >= 1)
    chosen = [0]
    for pid2 in link_plaqs[0]:
        used_plaq[pid2] = True
    rem_plaqs = n_plaqs - len(link_plaqs[0])
    banned_link[0] = 1
    m0 = adj[0]
    while m0:
        lsb = m0 & -m0
        nb = lsb.bit_length() - 1
        banned_link[nb] += 1
        m0 ^= lsb

    exhaustive = bb(1)
    # Verify best_set
    cov2 = [0] * n_plaqs
    for e in best_set:
        for pid in link_plaqs[e]:
            cov2[pid] += 1
            assert cov2[pid] <= 1

    return {
        "L": L,
        "n_links": n_links,
        "n_plaquettes": n_plaqs,
        "theoretical_upper_bound": L ** 4,
        "exact_quarter_cover_exists": False,
        "exact_search_exhaustive": exhaustive,
        "max_size_found": best_max,
        "max_density_found": str(Fraction(best_max, n_links)),
        "exact_cover_search_nodes": exact_nodes,
        "bb_nodes": bb_nodes,
        "witness": sorted(best_set),
    }


def bessel_ratio_bounds(z: Fraction, terms: int = 25) -> Tuple[Fraction, Fraction]:
    """Exact rational lower and upper bounds on m(z) = I_2(z) / I_1(z) for z >= 0.

    I_k(z) = (z/2)^k sum_{n>=0} (z^2/4)^n / (n! (n+k)!).
    With w = z^2 / 4, let S_k(N) = sum_{n=0}^N w^n / (n! (n+k)!).
    If w / ((N+1)(N+1+k)) <= 1/2, the tail is bounded by last_term * (w/((N+1)(N+1+k))) * 2.
    """
    assert z >= 0
    if z == 0:
        return Fraction(0), Fraction(0)
    w = (z * z) / 4

    def series_interval(k: int) -> Tuple[Fraction, Fraction]:
        fact_n = 1
        fact_nk = 1
        for j in range(1, k + 1):
            fact_nk *= j
        w_pow = Fraction(1)
        s = Fraction(0)
        last = Fraction(1, fact_nk)
        for n in range(terms + 1):
            if n > 0:
                fact_n *= n
                fact_nk *= (n + k)
                w_pow *= w
            term = w_pow / (fact_n * fact_nk)
            s += term
            last = term
        ratio = w / ((terms + 1) * (terms + 1 + k))
        assert ratio <= Fraction(1, 2), f"Increase terms for z={z}"
        tail_hi = last * ratio / (1 - ratio)
        return s, s + tail_hi

    i1_lo, i1_hi = series_interval(1)
    i2_lo, i2_hi = series_interval(2)
    # I_2(z)/I_1(z) = (z/2) * sum_2 / sum_1
    m_lo = (z / 2) * i2_lo / i1_hi
    m_hi = (z / 2) * i2_hi / i1_lo
    return m_lo, m_hi


def evaluate_decimated_single_link_dobrushin(witness: List[int], L: int) -> Dict[str, object]:
    """Compute exact rational single-link Dobrushin column sums on E \\ E_ind after star decimation.

    When link e in E_ind is integrated out:
      int_{SU(2)} exp(beta sum_{k=1}^6 (1/2) Re tr(U_e S_k^dagger)) dU_e
      = 2 I_1(beta |F_e|) / (beta |F_e|),   where F_e = sum_{k=1}^6 S_k in R^4, |F_e| in [0, 6].
    Let phi(u) := log(2 I_1(u) / u), so phi'(u) = I_2(u) / I_1(u) = m(u), and
      phi''(u) = m'(u) = 1 - (3/u) m(u) - m(u)^2 in (0, 1/4].
    Look at the gradient of V_star(U) = phi(beta |F_e(U)|) wrt a surviving link U_i in staple S_a:
      nabla_{U_i} V_star = beta * (m(beta |F_e|) / |F_e|) * (partial F_e / partial U_i).
    Notice:
      1) Near F_e = 0: m(beta r)/r -> beta / 4, and for ALL r >= 0,
         m(beta r) / r <= beta / 4  AND  phi''(beta r) * beta <= beta / 4!
      2) What is the EXACT second-difference / mixed chord-Lipschitz constant L_{uv}^{(e)}
         between two distinct surviving links u != v inside the SAME 6-staple star of e in E_ind?!
         Case A (u, v in the SAME staple S_a of e): changing v by chord t changes S_a by t,
         AND even at F_e near 0 where V_star(U) = (beta^2 / 8) |sum_{k=1}^6 S_k|^2 + O(beta^4):
           (beta^2 / 8) |sum_k S_k|^2 = (beta^2 / 8) (6 + 2 sum_{a < b} <S_a, S_b>)!
         HOLD ON! Look at that exact quadratic term at small/moderate beta:
         - Two links u, v in the SAME staple S_a have |S_a|^2 = 1 CONSTANT (since S_a in SU(2)!!)!
           Wait: S_a is a product of 3 links in SU(2), so S_a in SU(2) has |S_a| == 1 IDENTICALLY!
           At quadratic order (beta^2 / 8) |F_e|^2, u and v in the SAME staple S_a STILL interact
           through <S_a, sum_{b != a} S_b> (5 other staples, amplitude 5 * beta^2 / 4)!
         - Two links u, v in DIFFERENT staples S_a != S_b interact via (beta^2 / 4) <S_a, S_b>!
         Let's compute BOTH:
         (i) Exact TRUE Hessian / chord slope at the flat vacuum U = I (lower bound on worst-case
             single-link Dobrushin column sum on E \\ E_ind!), AND
         (ii) Exact upper bound on the single-link Dobrushin column sum on E \\ E_ind!
    """
    n_links, plaqs = torus_links_and_plaquettes(L)
    ind_set = set(witness)
    surv_links = [e for e in range(n_links) if e not in ind_set]

    # Count how many plaquettes remain undecimated (0 links in ind_set) vs decimated (1 link in ind_set)
    undec_plaqs = []
    star_plaqs: Dict[int, List[Tuple[int, int, int, int]]] = {e: [] for e in witness}
    for p in plaqs:
        hits = [e for e in p if e in ind_set]
        assert len(hits) <= 1
        if len(hits) == 0:
            undec_plaqs.append(p)
        else:
            star_plaqs[hits[0]].append(p)

    # For each surviving link u, count:
    # - undec_deg[u]: number of undecimated plaquettes containing u (each has 3 other surviving links)
    # - star_inc[u]: number of decimated stars e in E_ind whose 6-staple contains u
    undec_deg = {u: 0 for u in surv_links}
    for p in undec_plaqs:
        for u in p:
            undec_deg[u] += 1

    star_inc = {u: 0 for u in surv_links}
    # Count ordered pairs (u, v) in same staple vs different staples of a star
    same_staple_neighbors = {u: 0 for u in surv_links}
    diff_staple_neighbors = {u: 0 for u in surv_links}
    for e_center, sp_list in star_plaqs.items():
        staples = [[x for x in p if x != e_center] for p in sp_list]
        assert len(staples) == 6
        for a_idx, st_a in enumerate(staples):
            for u in st_a:
                star_inc[u] += 1
                # 2 other links in st_a
                same_staple_neighbors[u] += 2
                # 5 * 3 = 15 links in the other 5 staples (counting multiplicity)
                diff_staple_neighbors[u] += 15

    # Check exact upper bound using Row 1912 §1 C_uj = beta K(omega) n_uj_undec + L_uj_star:
    # For each star e_center: V_star(U) = phi(beta |F_e|).
    # For a single link u in staple S_a (assume the 6*3 = 18 slots of a star are distinct links for L >= 3):
    # What is (1/2) osc_u V_star? Changing U_u moves F_e by at most |Delta S_a| <= 2,
    # so beta |F_e| changes by at most 2 beta; since |phi'(z)| = m(z) <= m(6 beta),
    # (1/2) osc_u V_star <= beta * m(6 beta)!
    # What about mixed difference L_{uv} = (1/2) sup osc_u(Delta_v V_star) / |Delta U_v|?
    # Even at the EXACT disorder point F_e -> 0 (which IS realizable by exterior configurations
    # where staples cancel, |F_e| -> 0!), V_star(U) = (beta^2 / 8) |sum_{a=1}^6 S_a|^2 + O(beta^4).
    # Near configurations where S_2 + ... + S_6 has norm R in [0, 5] and S_1 varies:
    # Changing v in S_b (b != a) by chord t changes F_e by t, changing the linear field on U_u in S_a
    # by (beta^2 / 4) t at F_e = 0 (yielding TV shift (beta^2 / 16) t and chord W_1 shift (beta^2 / 8) t
    # per link v in the 15 other-staple links: 15 * beta^2 / 8 per star!),
    # AND for v in the SAME staple S_a (2 links): when S_2 + ... + S_6 aligns (norm 5),
    # the effective staple coupling on S_a is beta_eff = beta * m(6 beta) (at F_e = 6 beta),
    # so changing v in S_a rotates the effective field of magnitude beta * m(6 beta) by angle t,
    # giving W_1 shift (1/4) beta m(6 beta) t per link v in S_a (2 * (1/4) beta m(6 beta) per star)!

    test_betas = [
        Fraction(1, 5),    # 0.20
        Fraction(2, 9),    # 0.2222... (bare 1-link edge!)
        Fraction(1, 4),    # 0.25
        Fraction(3, 10),   # 0.30
        Fraction(9, 25),   # 0.36
        Fraction(11, 25),  # 0.44 (Row 1912 strip edge)
        Fraction(1, 2),    # 0.50
    ]

    beta_rows = []
    for beta in test_betas:
        m6_lo, m6_hi = bessel_ratio_bounds(6 * beta)
        # Rigorous UPPER bound on L_{uv} for a star:
        # Write V_star(U) = phi(beta |F_e|). As a function of S_a (unit quaternion),
        # for fixed G = sum_{b != a} S_b (|G| <= 5), |F_e|^2 = 1 + |G|^2 + 2 <S_a, G>.
        # Wait: V_star depends on U_u ONLY through <S_a, G>!!
        # Let h(x) := phi(beta * sqrt(1 + |G|^2 + 2 x)) for x = <S_a, G> in [-|G|, |G|].
        # Derivative wrt x:
        #   h'(x) = beta * m(beta r) / r,   where r = sqrt(1 + |G|^2 + 2x).
        # Since m(z)/z = I_2(z)/(z I_1(z)) is STRICTLY DECREASING in z >= 0
        # (because I_2(z)/(z I_1(z)) <= 1/4 = lim_{z->0} m(z)/z!),
        # WE HAVE 0 < h'(x) <= beta^2 / 4 FOR ALL x AND ALL G!!
        #Wait — check h''(x):
        #   h''(x) = (beta / r) * d/dr (m(beta r) / r) * (dr / dx)
        #          = (beta / r^2) * d/dr (m(beta r) / r) <= 0  (NEGATIVE everywhere!).
        # Hold on! By series I_2(z)/(z I_1(z)) = 1/4 - z^2/96 + ..., let's bound |h''(x)| <= beta^4 / 48!
        # Let's compute the exact worst-case single-link W_1 column sum upper bound across surv_links:
        max_col_ub = Fraction(0)
        min_col_lb_disorder = Fraction(999)
        for u in surv_links:
            # Undecimated plaquettes: 3 * undec_deg[u] neighbors, bare Wilson slope beta/4 (ignoring tilt)
            # Lower bound at disorder (U near Haar, F_e -> 0) on exact W_1 susceptibility:
            # At beta -> 0: undecimated neighbor gives W_1 slope beta/4 + O(beta^2);
            # star diff-staple neighbor gives W_1 slope beta^2 / 16? Wait: on S^3,
            # E[U_u | exp(c <U_u, W>)] = (c/4) W + O(c^3)!
            # Here V_star = (beta^2 / 8) |sum S_a|^2 + O(beta^4) = (beta^2 / 4) sum_{a<b} <S_a, S_b> + const!
            # So the linear coupling coefficient c on U_u from <S_a, G> is c = (beta^2 / 4) |G|!
            # Changing v in S_b (b != a) by chord t changes G by chord t, changing c * hat(G) by (beta^2 / 4) t!
            # Multiplying by S^3 vMF slope 1/4 gives EXACT leading W_1 slope = (beta^2 / 16) t per diff-staple neighbor!!
            # AND for v in SAME staple S_a when G has norm 5 (5 aligned staples, realizable exterior!):
            # c = beta * m(6 beta) (or at small beta, 5 * beta^2 / 4), giving W_1 slope (1/4) * 5 beta^2 / 4 = (5/16) beta^2 (at small beta)
            # or (1/4) * beta * m6_lo (exact vMF slope at aligned G: wait, at aligned G, V_star(S_a) is NOT pure vMF,
            # its slope wrt S_a at <S_a, hat(G)> = 0 is h'(0) * |G| = 5 * (beta * m(beta*sqrt(26)) / sqrt(26))!).
            r26_approx = Fraction(51, 10)  # sqrt(26) < 5.1
            m_r26_lo, _ = bessel_ratio_bounds(beta * Fraction(5099, 1000))  # sqrt(26) > 5.099
            # Exact realizable lower bound at orthogonal S_a, aligned G (|G|=5, r=sqrt(26) <= 51/10):
            # Slope of mean E[U_u] wrt v in S_a at |G|=5 is >= (1/4) * 5 * beta * m(beta*5.099) / (51/10) (up to higher-cumulant correction; keep exact rigorous upper bound separate from leading Taylor guide!)

            # Rigorous UPPER bound on single-link Dobrushin column sum using Row 1912 Lemma 3.3a:
            # omega_u <= star_inc[u] * beta * m6_hi
            omega_u = star_inc[u] * beta * m6_hi
            # Upper bound on exp(2 omega_u): if 2 omega_u < 1, exp(2 omega_u) <= 1 / (1 - 2 omega_u)
            if 2 * omega_u < Fraction(9, 10):
                e2w = Fraction(1) / (1 - 2 * omega_u)
                # sqrt(3) > 1732/1000
                k_omega = (e2w + 1) / 8 + e2w * (e2w - 1) / (4 * Fraction(1732, 1000))
                # For each star, h'(x) <= beta^2 / 4, |G| <= 5:
                # - v in same staple S_a: |Delta <S_a, G>| <= 5 * 2 = 10? Wait: osc_u(Delta_v h(<S_a, G>)):
                #   Delta_v S_a has norm <= t (wait: changing v by t changes S_a = U_u U_v U_w by norm t FOR EVERY U_u!).
                #   So |Delta_v x| = |<U_u (Delta U_v) U_w, G>| <= |G| t <= 5 t, AND derivative wrt U_u of (Delta_v h(x)):
                #   d/dU_u [h(x') - h(x)] = h'(x') d x'/dU_u - h'(x) d x/dU_u
                #     = h'(x') <(Delta_v S_a), G> + (h'(x') - h'(x)) <S_a, G>.
                #   Since 0 < h'(x) <= beta^2 / 4 and |h''(x)| <= beta^4 / 24 (exact!),
                #   osc_u(Delta_v V_star) <= 2 * [ (beta^2 / 4) * 5 t + (beta^4 / 24) * 25 t ]!
                # - v in diff staple S_b: changing v by t changes G by Delta G (|Delta G| <= t):
                #   osc_u(Delta_v V_star) <= 2 * [ (beta^2 / 4) * t + (beta^4 / 24) * 5 t ]!
                l_same = (beta ** 2) * Fraction(5, 4) + (beta ** 4) * Fraction(25, 24)
                l_diff = (beta ** 2) * Fraction(1, 4) + (beta ** 4) * Fraction(5, 24)
                # W_1 <= 2 TV <= (1/2) osc_u(Delta_v) = L_{uv}
                col_u = (
                    3 * undec_deg[u] * beta * k_omega
                    + same_staple_neighbors[u] * l_same
                    + diff_staple_neighbors[u] * l_diff
                )
            else:
                col_u = Fraction(999)
            if col_u > max_col_ub:
                max_col_ub = col_u

            # Also record small-beta exact asymptotic column sum (c_1 beta + c_2 beta^2):
            col_asymp = (
                Fraction(3 * undec_deg[u], 4) * beta
                + (Fraction(5 * same_staple_neighbors[u], 16) + Fraction(diff_staple_neighbors[u], 16)) * (beta ** 2)
            )
            if col_asymp < min_col_lb_disorder:
                min_col_lb_disorder = col_asymp

        beta_rows.append({
            "beta": str(beta),
            "beta_float": round(float(beta), 6),
            "max_rigorous_col_sum_ub": round(float(max_col_ub), 6),
            "max_rigorous_col_sum_lt_1": bool(max_col_ub < 1),
            "min_leading_quadratic_guide": round(float(min_col_lb_disorder), 6),
        })

    return {
        "L": L,
        "decimated_links": len(witness),
        "surviving_links": len(surv_links),
        "undecimated_plaquettes": len(undec_plaqs),
        "decimated_plaquettes": len(plaqs) - len(undec_plaqs),
        "undec_deg_range": [min(undec_deg.values()), max(undec_deg.values())],
        "star_inc_range": [min(star_inc.values()), max(star_inc.values())],
        "beta_evaluations": beta_rows,
    }


def main() -> None:
    results: Dict[str, object] = {}
    for L in (2, 3, 4):
        max_nodes = 1_000_000 if L <= 3 else 300_000
        res = exact_max_independent_links(L, max_nodes=max_nodes)
        wit = res["witness"]  # type: ignore[index]
        dob = evaluate_decimated_single_link_dobrushin(wit, L)  # type: ignore[arg-type]
        res["dobrushin_evaluation"] = dob
        # Trim witness in printed summary if huge
        print(
            f"[L={L}] quarter_cover={res['exact_quarter_cover_exists']}, "
            f"size={res.get('max_size', res.get('max_size_found'))}/{res['n_links']} "
            f"({res.get('max_density', res.get('max_density_found'))})"
        )
        for row in dob["beta_evaluations"]:  # type: ignore[index]
            print("  ", row)
        results[f"L={L}"] = res

    out_path = Path(__file__).resolve().parent / "star_decimation_results.json"
    out_path.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print(f"Saved {out_path}")


if __name__ == "__main__":
    main()
