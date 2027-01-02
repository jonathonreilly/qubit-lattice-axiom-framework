#!/usr/bin/env python3
"""
Exact Rational Verifier & Certificate Generator for Section 2 of `library/gap-crux-agy.md`.

Run from repository root or ym4d folder with isolated stdlib Python:
  python3 -I -B .claude/science/physics-loops/ym4d-hard-route-20261030/agy-crux/verify_strong_edges_agy.py

All proof assertions use 100% exact integer / `fractions.Fraction` arithmetic (`math.isqrt`,
two-sided Taylor enclosures with certified geometric remainder bounds). Floating-point arithmetic
is used solely inside isolated untrusted proposal helpers (`_propose_*`), whose outputs are rounded
UPWARD to exact rationals and then verified coordinate-by-coordinate in exact `Fraction` arithmetic.

What this script proves and records:
1. Independent exact audit of Carbon-5 (`library/gap-band-carbon.md`, Row 1885):
   - Confirms Carbon-5's `Q_{8x8}` (`beta = 12/25 = 0.480`, periods >= 10, both center twists) and
     `Bulk` (`beta = 5041/10000 = 0.5041`, untwisted large squares) certificates HOLD.
2. New strong-coupling endpoints via Theorem 2.1 (`Universal Coupling Duality` + exact `K = 64`
   Pareto `S_2` envelope + verified `Delta W == 0` rung/end-spoke pairing + corner event axis choice):
   - `Q_{4x4}` (all periods >= 6, BOTH center-twist sectors):
     certified at `beta = 923/2000 = 0.4615` (`q_max < 0.9991 < 1`), up from Carbon-5's `0.458`.
   - `Q_{8x8}` (all periods >= 10, BOTH center-twist sectors — wide-scope strong endpoint):
     certified at `beta = 967/2000 = 0.4835` (`q_max < 0.9965 < 1`) and
     `beta = 2419/5000 = 0.4838` (`q_max < 0.9989 < 1`), moving wide-scope `0.438 -> 0.480 -> 0.4838`.
   - `Bulk` (`V_4`-covariant 2L nested square on symmetric odd cycle `P_full = 2049`, `N >= 2^40`,
     any fixed center twists for clustering/gap; untwisted for transfer/seed/purity):
     certified at `beta = 1013/2000 = 0.5065` (`q_upper < 0.9962 < 1`), moving height
     `0.50212 (Row 1854) -> 0.5041 (Carbon-5) -> 0.5065 (gap-crux-agy)`.
3. Emits `strong_edge_certificates_agy.json` and standalone zero-axiom Lean 4.36 certificate
   `StrongEdgeAgy.lean` (`import Init`, `by decide +kernel`, no `sorry`, no `native_decide`).
"""

import json
import math
from fractions import Fraction as Fr
from math import factorial, isqrt
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent

# ==============================================================================
# 1. Exact Rational Enclosures for Bessel I_n, exp, sqrt, and Lemma 2L-J(1) S_2
# ==============================================================================
DEN_IV = 10**36


def round_dn(x: Fr, D: int = DEN_IV) -> Fr:
    res = Fr((x.numerator * D) // x.denominator, D)
    assert res <= x
    return res


def round_up(x: Fr, D: int = DEN_IV) -> Fr:
    res = Fr(-((-x.numerator * D) // x.denominator), D)
    assert res >= x
    return res


def besselI_iv(n: int, x: Fr, n_terms: int = 32) -> tuple[Fr, Fr]:
    """Rigorous rational interval [lo, hi] enclosing I_n(x) for x >= 0."""
    x = Fr(x)
    assert x >= 0
    if x == 0:
        return (Fr(1), Fr(1)) if n == 0 else (Fr(0), Fr(0))
    h = (x / 2) ** 2
    t = ((x / 2) ** n) / factorial(n)
    s = Fr(0)
    for k in range(n_terms):
        s += t
        t = t * h / ((k + 1) * (k + 1 + n))
    r = h / ((n_terms + 1) * (n_terms + 1 + n))
    assert 0 <= r < Fr(1, 2), f"Tail ratio too large: {r}"
    lo = round_dn(s)
    hi = round_up(s + t / (1 - r))
    assert 0 < lo <= hi
    return lo, hi


def a_up_fn(x: Fr) -> Fr:
    """Rigorous rational upper bound on a(x) = I_2(x) / (x I_1(x)) <= 1/4."""
    x = Fr(x)
    if x == 0:
        return Fr(1, 4)
    l1, _ = besselI_iv(1, x)
    _, h2 = besselI_iv(2, x)
    return min(Fr(1, 4), round_up(h2 / (x * l1)))


def exp_up_fn(x: Fr, n_terms: int = 26) -> Fr:
    """Rigorous rational upper bound on exp(x) for 0 <= x <= 1."""
    x = Fr(x)
    assert 0 <= x <= 1
    s = Fr(0)
    t = Fr(1)
    for k in range(n_terms):
        s += t
        t = t * x / (k + 1)
    # Remainder sum_{k>=N} x^k/k! <= t * (1 + x/(N+1) + ...) <= 2*t since x <= 1 < (N+1)/2
    assert x * 2 <= n_terms + 1
    return round_up(s + 2 * t)


def sqrt_up_fn(x: Fr, S: int = 10**24) -> Fr:
    """Rigorous rational upper bound on sqrt(x) via integer isqrt."""
    x = Fr(x)
    assert x >= 0
    p, q = x.numerator, x.denominator
    val = p * q * S * S
    r = isqrt(val)
    if r * r < val:
        r += 1
    res = Fr(r, q * S)
    assert res * res >= x
    return res


def certified_S2_table(beta: Fr, K: int = 64, D_out: int = 10**15) -> list[tuple[Fr, Fr]]:
    """
    Exact certified rational upper-bound pairs `(cs_hi[q2], cc_hi[q2])` (`0 <= q2 < K`)
    for Opus-checked `Lemma 2L-J(1)` (`library/gap-strong-edge-neon-check-opus.md`, Row 1871 §3-§4)
    on `[0, 5*beta]` partitioned into `K` equal bins `[5*q2*beta/K, 5*(q2+1)*beta/K]`.
    """
    beta = Fr(beta)
    sqrt_1_12 = sqrt_up_fn(Fr(1, 12))
    table = []
    for q2 in range(K):
        rm = Fr(5 * q2, K) * beta
        rp = Fr(5 * (q2 + 1), K) * beta
        Rlo = max(Fr(0), rm - beta)
        if Rlo == 0:
            Ma = Fr(1, 48)
            a_Rlo = Fr(1, 4)
        else:
            a_Rlo = a_up_fn(Rlo)
            Ma_cand = round_up((Rlo * Rlo * a_Rlo * a_Rlo + 4 * a_Rlo - 1) / (Rlo * Rlo))
            Ma = min(Fr(1, 48), Ma_cand)
        eps_hi = round_up(Fr(1, 4) * rp * rp * beta * beta * Ma)
        e2_hi = exp_up_fn(2 * eps_hi)
        cm_hi = (e2_hi + 1) / 2
        dr_hi = (e2_hi - 1) / 2
        a11_0_hi = Fr(1, 4) * cm_hi + (dr_hi + dr_hi * dr_hi) * sqrt_1_12
        cs_q = round_up(beta * a11_0_hi, D_out)
        cc_q = round_up(beta * (beta * a11_0_hi) * a_Rlo, D_out)
        assert cs_q >= beta * a11_0_hi
        assert cc_q >= beta * (beta * a11_0_hi) * a_Rlo
        table.append((cs_q, cc_q))
    return table


# ==============================================================================
# 2. 4D Lattice Geometry & Verified Delta W == 0 Pair Builder
# ==============================================================================
E4 = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]


def add4(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub4(a, b):
    return tuple(x - y for x, y in zip(a, b))


def plaq4(x, m: int, n: int):
    if m > n:
        m, n = n, m
    return frozenset([(x, m), (add4(x, E4[m]), n), (add4(x, E4[n]), m), (x, n)])


def all_plaqs_of(l):
    x, m = l
    return [
        p
        for n in range(4)
        if n != m
        for p in (plaq4(x, m, n), plaq4(sub4(x, E4[n]), m, n))
    ]


def neighbors_4d(l):
    return {l2 for p in all_plaqs_of(l) for l2 in p if l2 != l}


def build_verified_deltaW0_pairs(
    free_vars: list,
    r_row: int,
    N: int,
    rung_rows: list[int],
    forbidden_W_links: set,
    corner_only: bool = False,
) -> dict:
    """
    Constructs a disjoint 2-link pairing `p_map` of `free_vars` and EXPLICITLY ASSERTS
    for every paired sub-block `{u, v}`:
      1. `{u, v}` belongs to a unique 4D plaquette `p_shared`;
      2. Both remaining links `W_links = p_shared - {u, v}` are STRICTLY DISJOINT from
         `free_vars` AND `forbidden_W_links` (all deeper child links and varied boundary/event links),
         so `Delta W == 0` holds identically on every transition and boundary perturbation!
      3. Each link in `{u, v}` has at most 5 external plaquettes (`|F_1|, |F_2| <= 5*beta`).
    """
    free_set = set(free_vars)
    p_map = {}

    def try_pair(u, v):
        if u not in free_set or v not in free_set or u in p_map or v in p_map:
            return
        shared = [p for p in all_plaqs_of(u) if v in p]
        assert len(shared) == 1, f"Non-unique shared plaquette for {u}, {v}"
        W_links = shared[0] - {u, v}
        assert len(W_links) == 2
        if (W_links & free_set) or (W_links & forbidden_W_links):
            return
        # Explicitly re-assert exact disjointness before registering:
        assert W_links.isdisjoint(free_set)
        assert W_links.isdisjoint(forbidden_W_links)
        assert len(all_plaqs_of(u)) - 1 == 5 and len(all_plaqs_of(v)) - 1 == 5
        p_map[u] = v
        p_map[v] = u

    # (a) Corner normal pairs:
    for l in free_vars:
        (t, r, c2, c3), d = l
        if d == 2 and c2 == 0 and c3 == 0:
            try_pair(l, ((t, r, 0, 0), 3))
        elif d == 2 and c2 == -1 and c3 == 0:
            try_pair(l, ((t, r, 0, -1), 3))

    if not corner_only:
        # (b) End-spoke + unpinned corner singleton at t in {0, N-1}:
        for l in free_vars:
            if l in p_map:
                continue
            (t, r, c2, c3), d = l
            if d in (2, 3) and r == r_row and t in (0, N - 1):
                end_sp = ((-1, r, 0, 0), 0) if t == 0 else ((N - 1, r, 0, 0), 0)
                try_pair(l, end_sp)
        # (c) Consecutive unpinned rungs sharing a (0,1)-plaquette with Delta W == 0:
        for r_g in rung_rows:
            for t in range(N - 1):
                try_pair(((t, r_g, 0, 0), 1), ((t + 1, r_g, 0, 0), 1))

    # Final global verification on every registered pair:
    for u, v in p_map.items():
        assert p_map[v] == u and u != v
        shared = [p for p in all_plaqs_of(u) if v in p]
        assert len(shared) == 1
        W_links = shared[0] - {u, v}
        assert W_links.isdisjoint(free_set) and W_links.isdisjoint(forbidden_W_links)
    return p_map


# ==============================================================================
# 3. Finite-Square Exact Rational Verifier (Carbon-5 Baseline + Theorem 2.1 Agy)
# ==============================================================================
def _propose_dual_float(
    m_dim: int,
    p_idx: list,
    adj: list[dict[int, float]],
    C_fl: list[float],
    xb_fl: float,
    s2_hull_fl: list[tuple[float, float]],
) -> list[float]:
    """Untrusted float fixed-point proposer; its output is verified in exact Fraction below."""
    z = [c + 1e-9 for c in C_fl]
    for _ in range(220):
        W = [
            xb_fl * z[i]
            if p_idx[i] is None
            else max(cs * z[i] + cc * z[p_idx[i]] for cs, cc in s2_hull_fl)
            for i in range(m_dim)
        ]
        nz = [
            C_fl[i] + sum(coeff * W[j] for j, coeff in adj[i].items()) + 2e-10
            for i in range(m_dim)
        ]
        if max(abs(nz[i] - z[i]) for i in range(m_dim)) < 1e-13:
            z = nz
            break
        z = nz
    return z


def certify_finite_square_exact(
    N: int,
    beta: Fr,
    vP: Fr,
    carbon5_mode: bool = False,
    D_vec: int = 10**11,
) -> dict:
    """
    Certifies strict weighted block contraction `q_max < 1` on `Q_{N x N}` for ALL 4D tori
    with periods `>= N + 2` and ANY fixed center-twist signs `sigma_p in {+1, -1}`.
    - `carbon5_mode=True`: reproduces Carbon-5's exact model (`cs_max, cc_max`, corner-only pairs,
      `ax=0` on corner events) to independently audit Carbon-5's `0.480` claim.
    - `carbon5_mode=False`: certifies Theorem 2.1 (`Universal Coupling Duality` + full `K = 64`
      Pareto `S_2` envelope + verified `Delta W == 0` rung/end-spoke pairing + `ax in {0, 1}`).
    """
    beta = Fr(beta)
    vP = Fr(vP)
    xb = beta / 4
    s2_exact = certified_S2_table(beta, K=64, D_out=10**15)
    if carbon5_mode:
        cs_max = max(c[0] for c in s2_exact)
        cc_max = max(c[1] for c in s2_exact)
        s2_active = [(cs_max, cc_max)]
    else:
        s2_active = s2_exact

    # Float hull ONLY for fast untrusted proposal; exact check tests ALL pairs in `s2_active`!
    pts_fl = sorted({(float(cs), float(cc)) for cs, cc in s2_active})
    s2_hull_fl = []
    for p in pts_fl:
        while len(s2_hull_fl) >= 2:
            x1, y1 = s2_hull_fl[-2]
            x2, y2 = s2_hull_fl[-1]
            x3, y3 = p
            if (y2 - y1) * (x3 - x2) <= (y3 - y2) * (x2 - x1):
                s2_hull_fl.pop()
            else:
                break
        s2_hull_fl.append(p)

    Q = {(i, j, 0, 0) for i in range(N) for j in range(N)}
    B = {l for v in Q for m in range(4) for l in ((v, m), (sub4(v, E4[m]), m))}
    P = {p for l in B for p in all_plaqs_of(l)}
    Ev = sorted({l for p in P for l in p if l not in B})

    # Assert torus injectivity of B u Ev at period N + 2, and uniqueness of plaquette in P per e in Ev:
    P_min = N + 2
    red_links = {(tuple(c % P_min for c in l[0]), l[1]) for l in (B | set(Ev))}
    assert len(red_links) == len(B | set(Ev)), f"Not injective at period {P_min}"
    plaqs_per_ev = {e: [p for p in P if e in p] for e in Ev}
    assert all(len(ps) == 1 for ps in plaqs_per_ev.values())
    plaq_of_ev = {e: ps[0] for e, ps in plaqs_per_ev.items()}

    # Assert exact admissible spanning tree size |T| = N^2 on N^2 + 1 vertices (Q_0 plus 1 outward endpoint):
    all_links = (
        set(B)
        | set(Ev)
        | {
            ((t, r, c2, c3), d)
            for r in range(-2, N + 2)
            for t in range(-2, N + 2)
            for d in range(4)
            for c2 in (-1, 0)
            for c3 in (-1, 0)
        }
    )
    nbr = {l: neighbors_4d(l) for l in all_links}

    def row_spokes(r: int):
        sp = []
        for t in range(N):
            sp.extend(
                [
                    ((t, r, 0, 0), 2),
                    ((t, r, 0, 0), 3),
                    ((t, r, -1, 0), 2),
                    ((t, r, 0, -1), 3),
                ]
            )
        sp.extend([((-1, r, 0, 0), 0), ((N - 1, r, 0, 0), 0)])
        return sp

    def exact_dual2(za: Fr, zb: Fr) -> Fr:
        """Exact rational maximum over ALL bins in `s2_active`."""
        return max(cs * za + cc * zb for cs, cc in s2_active)

    def certify_dual_system(free_vars: list, p_map: dict, extra_adj: dict, C_vec: list[Fr]):
        """
        Finds and CERTIFIES IN EXACT FRACTION ARITHMETIC:
          1. Strictly positive contraction witness `u_up > 0` with `u_up[i] >= 1 + sum_j A_{i,j} W_u[j]`;
          2. Dual Lyapunov vector `z_up >= 0` with `z_up[i] >= C_vec[i] + sum_j A_{i,j} W_z[j]`
             at EVERY coordinate `0 <= i < m_dim`, where `W_z[j] = exact_dual2(z_up[j], z_up[partner(j)])`!
        Returns `(v_idx, W_z)`.
        """
        m_dim = len(free_vars)
        v_idx = {l: i for i, l in enumerate(free_vars)}
        p_idx = [v_idx[p_map[l]] if l in p_map else None for l in free_vars]
        adj_ex = []
        adj_fl = []
        for i_in, l_in in enumerate(free_vars):
            pi = p_idx[i_in]
            d_ex = {}
            for l_t in nbr[l_in]:
                if l_t == l_in or (pi is not None and l_t == free_vars[pi]):
                    continue
                if l_t in v_idx:
                    idx_t = v_idx[l_t]
                    d_ex[idx_t] = d_ex.get(idx_t, Fr(0)) + Fr(1)
            if i_in in extra_adj:
                for idx_t, coeff in extra_adj[i_in].items():
                    if coeff > 0:
                        d_ex[idx_t] = d_ex.get(idx_t, Fr(0)) + coeff
            adj_ex.append(d_ex)
            adj_fl.append({k: float(v) for k, v in d_ex.items()})

        # 1) Propose & verify strict contraction witness u_up >= 1 + L_dual(u_up):
        u_fl = _propose_dual_float(m_dim, p_idx, adj_fl, [1.02] * m_dim, float(xb), s2_hull_fl)
        u_up = [Fr(int(math.ceil(val * 10**6)), 10**6) for val in u_fl]
        assert all(u > 0 for u in u_up)
        W_u = [
            xb * u_up[i] if p_idx[i] is None else exact_dual2(u_up[i], u_up[p_idx[i]])
            for i in range(m_dim)
        ]
        for i in range(m_dim):
            rhs_u = Fr(1) + sum(coeff * W_u[j] for j, coeff in adj_ex[i].items())
            assert u_up[i] >= rhs_u, f"Contraction check failed at {i}"

        # 2) Propose & verify exact dual Lyapunov supersolution z_up >= C_vec + L_dual(z_up):
        z_fl = _propose_dual_float(
            m_dim, p_idx, adj_fl, [float(c) for c in C_vec], float(xb), s2_hull_fl
        )
        z_up = [Fr(max(0, int(math.ceil(val * D_vec))), D_vec) for val in z_fl]
        W_z = [
            xb * z_up[i] if p_idx[i] is None else exact_dual2(z_up[i], z_up[p_idx[i]])
            for i in range(m_dim)
        ]
        for i in range(m_dim):
            rhs_z = C_vec[i] + sum(coeff * W_z[j] for j, coeff in adj_ex[i].items())
            assert z_up[i] >= C_vec[i] >= 0 and z_up[i] >= rhs_z, (
                f"Exact dual inequality failed at {i}: {float(z_up[i])} < {float(rhs_z)}"
            )
        return v_idx, W_z

    parent_spokes = row_spokes(-1)
    front_spokes = row_spokes(0)
    front_rungs = [((t, -1, 0, 0), 1) for t in range(N)]
    outer_rungs_leaf = [((t, 0, 0, 0), 1) for t in range(N)]

    child_data = {}
    child_W_links = {}
    for w in range(1, N):
        res_w = {}
        w_links_used = set()
        if w > 1:
            for (c0, c1, c2, c3), d0 in child_W_links[w - 1]:
                w_links_used.add(((c0, c1 + 1, c2, c3), d0))
        has_deeper = w > 1
        deeper = child_data[w - 1] if has_deeper else None
        deeper_links = (
            {
                ((t, r, c2, c3), d)
                for r in range(1, w)
                for t in range(-1, N + 1)
                for d in range(4)
                for c2 in (-1, 0)
                for c3 in (-1, 0)
            }
            if has_deeper
            else set()
        )
        for pin_rg in front_rungs:
            free_vars = (
                list(front_spokes)
                + [rg for rg in front_rungs if rg != pin_rg]
                + ([] if has_deeper else list(outer_rungs_leaf))
            )
            v_idx = {l: i for i, l in enumerate(free_vars)}
            p_map = build_verified_deltaW0_pairs(
                free_vars,
                0,
                N,
                [-1, 0],
                set(parent_spokes) | deeper_links,
                corner_only=carbon5_mode,
            )
            for u_p, v_p in p_map.items():
                sh_p = [pl for pl in all_plaqs_of(u_p) if v_p in pl]
                assert len(sh_p) == 1
                w_links_used |= set(sh_p[0] - {u_p, v_p})
            term_vec = [vP if l[1] in (0, 1) else Fr(1) for l in free_vars]
            extra_adj = {}
            if has_deeper:
                for l_in in front_spokes:
                    i_in = v_idx[l_in]
                    (c0, c1, c2, c3), d = l_in
                    ret_map, tot_c = deeper[((c0, c1 - 1, c2, c3), d)]
                    term_vec[i_in] += tot_c
                    extra_adj[i_in] = {
                        v_idx[((rc0, rc1 + 1, rc2, rc3), rd)]: coeff
                        for ((rc0, rc1, rc2, rc3), rd), coeff in ret_map.items()
                    }
            _, W_term = certify_dual_system(free_vars, p_map, extra_adj, term_vec)
            W_ret = {}
            for s in parent_spokes:
                C_s = [Fr(1) if l in nbr[s] else Fr(0) for l in free_vars]
                if any(c > 0 for c in C_s):
                    _, W_s = certify_dual_system(free_vars, p_map, extra_adj, C_s)
                    W_ret[s] = W_s
            for a in parent_spokes:
                if pin_rg not in nbr[a]:
                    continue
                kicks_a = [v_idx[l] for l in nbr[a] if l != pin_rg and l in v_idx]
                tot_c = sum((W_term[i] for i in kicks_a), Fr(0))
                rmap = {}
                for s, W_s in W_ret.items():
                    val = sum((W_s[i] for i in kicks_a), Fr(0))
                    if val > 0:
                        rmap[s] = val
                res_w[a] = (rmap, tot_c)
        child_data[w] = res_w
        child_W_links[w] = w_links_used

    def swap01(l):
        (c0, c1, c2, c3), d = l
        return ((c1, c0, c2, c3), 1 if d == 0 else (0 if d == 1 else d))

    def shift_row(l, dr: int):
        (c0, c1, c2, c3), d = l
        return ((c0, c1 + dr, c2, c3), d)

    root_cache = {}

    def get_certified_root(r0: int, pin_c, e_m):
        w_minus, w_plus = r0, N - 1 - r0
        # Explicitly verify that the exterior event link e_m is strictly disjoint from ALL
        # shifted/reflected W_links used inside every nested child block:
        if w_plus > 0:
            for l_cw in child_W_links[w_plus]:
                assert e_m != shift_row(l_cw, r0 + 1), f"e_m {e_m} collided with w_plus W_link!"
        if w_minus > 0:
            for (c0, c1, c2, c3), d0 in child_W_links[w_minus]:
                l_ref = (
                    ((c0, r0 - 2 - c1, c2, c3), 1)
                    if d0 == 1
                    else ((c0, r0 - 1 - c1, c2, c3), d0)
                )
                assert e_m != l_ref, f"e_m {e_m} collided with w_minus W_link!"
        sp_r0 = row_spokes(r0)
        rungs_minus = [((t, -1, 0, 0), 1) for t in range(N)] if r0 == 0 else []
        rungs_plus = [((t, N - 1, 0, 0), 1) for t in range(N)] if r0 == N - 1 else []
        free_vars = [l for l in (sp_r0 + rungs_minus + rungs_plus) if l != pin_c]
        v_idx = {l: i for i, l in enumerate(free_vars)}
        child_all = {
            ((t, r, c2, c3), d)
            for r in range(N)
            if r != r0
            for t in range(-1, N + 1)
            for d in range(4)
            for c2 in (-1, 0)
            for c3 in (-1, 0)
        } | {((t, r_g, 0, 0), 1) for r_g in range(N - 1) for t in range(N)}
        p_map = build_verified_deltaW0_pairs(
            free_vars,
            r0,
            N,
            [-1, N - 1],
            child_all | {e_m},
            corner_only=carbon5_mode,
        )
        key = (r0, pin_c, tuple(sorted(p_map.items())))
        if key in root_cache:
            return root_cache[key]

        term_vec = [vP if l[1] in (0, 1) else Fr(1) for l in free_vars]
        extra_adj = {}
        w_minus, w_plus = r0, N - 1 - r0
        if w_plus > 0:
            ch_p = child_data[w_plus]
            for l_in in sp_r0:
                if l_in not in v_idx:
                    continue
                i_in = v_idx[l_in]
                rmap, tot_c = ch_p[shift_row(l_in, -r0 - 1)]
                term_vec[i_in] += tot_c
                d = extra_adj.setdefault(i_in, {})
                for l_ret_m1, coeff in rmap.items():
                    l_ret = shift_row(l_ret_m1, r0 + 1)
                    if l_ret in v_idx:
                        idx_r = v_idx[l_ret]
                        d[idx_r] = d.get(idx_r, Fr(0)) + coeff
        if w_minus > 0:
            ch_m = child_data[w_minus]

            def ref_y(l):
                (c0, c1, c2, c3), d0 = l
                return (
                    ((c0, r0 - 2 - c1, c2, c3), 1)
                    if d0 == 1
                    else ((c0, r0 - 1 - c1, c2, c3), d0)
                )

            for l_in in sp_r0:
                if l_in not in v_idx:
                    continue
                i_in = v_idx[l_in]
                rmap, tot_c = ch_m[ref_y(l_in)]
                term_vec[i_in] += tot_c
                d = extra_adj.setdefault(i_in, {})
                for l_ret_m1, coeff in rmap.items():
                    l_ret = ref_y(l_ret_m1)
                    if l_ret in v_idx:
                        idx_r = v_idx[l_ret]
                        d[idx_r] = d.get(idx_r, Fr(0)) + coeff

        _, W_z = certify_dual_system(free_vars, p_map, extra_adj, term_vec)
        root_cache[key] = (v_idx, W_z)
        return v_idx, W_z

    tot_by_dir = [Fr(0), Fr(0), Fr(0), Fr(0)]
    for e in Ev:
        p = plaq_of_ev[e]
        in_B = [l for l in p if l in B]
        ib = [l for l in in_B if l[0] in Q and add4(l[0], E4[l[1]]) in Q]
        if len(ib) == 1:
            ax_cands = [ib[0][1]]
        else:
            ax_cands = [0] if carbon5_mode else [0, 1]
        best_c = None
        for ax in ax_cands:
            e_m = swap01(e) if ax == 1 else e
            in_B_m = [swap01(l) if ax == 1 else l for l in in_B]
            verts_in_Q = {
                v for l in in_B_m for v in (l[0], add4(l[0], E4[l[1]])) if v in Q
            }
            r0 = next(iter({v[1] for v in verts_in_Q}))
            sp_r0 = row_spokes(r0)
            rungs_minus = [((t, -1, 0, 0), 1) for t in range(N)] if r0 == 0 else []
            rungs_plus = [((t, N - 1, 0, 0), 1) for t in range(N)] if r0 == N - 1 else []
            active_cands = set(sp_r0 + rungs_minus + rungs_plus)
            rails = {((t, r, 0, 0), 0) for t in range(N - 1) for r in range(N)}
            # Assert every B-neighbor of e_m is accounted for (either pinned, in free_vars, or a gauge-fixed rail):
            b_nbrs = [l for l in nbr[e_m] if l in B]
            assert all(l in (active_cands | rails) for l in b_nbrs)
            touched = [l for l in in_B_m if l in active_cands]
            assert len(touched) == 2
            for pin_c in touched:
                v_idx, W_z = get_certified_root(r0, pin_c, e_m)
                c_val = sum((W_z[v_idx[l]] for l in b_nbrs if l != pin_c and l in v_idx), Fr(0))
                if best_c is None or c_val < best_c:
                    best_c = c_val
        assert best_c is not None
        tot_by_dir[e[1]] += best_c

    n_P = N * (N + 1)
    n_N = 2 * N * N
    ratios = [
        tot_by_dir[0] / (n_P * vP),
        tot_by_dir[1] / (n_P * vP),
        tot_by_dir[2] / n_N,
        tot_by_dir[3] / n_N,
    ]
    q_max = max(ratios)
    assert q_max < 1, f"Contraction failed: q_max = {float(q_max)}"
    return {
        "N": N,
        "period_min": P_min,
        "mode": "carbon5_audit" if carbon5_mode else "agy_thm2_1",
        "beta": f"{beta.numerator}/{beta.denominator}",
        "beta_float": float(beta),
        "vP": f"{vP.numerator}/{vP.denominator}",
        "q_max": f"{q_max.numerator}/{q_max.denominator}",
        "q_max_float": float(q_max),
        "margin_float": float(1 - q_max),
        "ratios_float": [float(r) for r in ratios],
    }


# ==============================================================================
# 4. Bulk Nested-Square Exact Integer / Rational Verifier + Lean 4 Emitter
# ==============================================================================
def conv_cyclic_int(u_list: list[int], v_list: list[int]) -> list[int]:
    """Exact cyclic convolution on Z / P Z via Kronecker integer packing."""
    P = len(u_list)
    assert len(v_list) == P
    max_u = max(u_list)
    max_v = max(v_list)
    bound = P * max_u * max_v + 1
    bits = max(64, bound.bit_length() + 8)
    mask = (1 << bits) - 1
    pu = 0
    pv = 0
    for idx in range(P - 1, -1, -1):
        pu = (pu << bits) | u_list[idx]
        pv = (pv << bits) | v_list[idx]
    prod = pu * pv
    out = [0] * P
    for k in range(2 * P - 1):
        coeff = prod & mask
        out[k % P] += coeff
        prod >>= bits
    return out


def certify_bulk_exact(
    beta: Fr,
    P_full: int = 2049,
    K_near: int = 45,
    N_exp: int = 40,
    S_scale: int = 10**12,
    carbon5_mode: bool = False,
) -> dict:
    """
    Certifies in 100% exact integer / Fraction arithmetic the bulk V_4-covariant 2L nested
    square contraction `q_upper = q_circ + eps_finite < 1` at `beta`:
      - `carbon5_mode=True`: reproduces Carbon-5 (`P_full = 2048`, 1-link rungs, `cs_max, cc_max`)
        to independently audit Carbon-5's `0.5041` claim.
      - `carbon5_mode=False`: certifies our upgraded `P_full = 2049` (`4 * 512 + 1`) symmetric
        interior rung pairing `(1,2), ..., (1023,1024)` and `(-1,-2), ..., (-1023,-1024)` around
        `t = 0` (`Delta W == 0` identically since both direction-0 rails lie in `T_a`), unscaled
        `c_sum` pair-sum profile `hs[t]`, `c_sum` opposite-normal `(2,3)` bound, and exact `K = 64`
        Pareto `S_2` root profile `z[0..3][t]`.
    """
    beta = Fr(beta)
    xb = beta / 4
    s2_exact = certified_S2_table(beta, K=64, D_out=10**15)
    cs_max = max(c[0] for c in s2_exact)
    cc_max = max(c[1] for c in s2_exact)
    c_sum = max(c[0] + c[1] for c in s2_exact)

    # 1) Verify absolute tail majorant at beta' = 51/100 (for both 1-link and 2-link rungs!):
    bp = Fr(51, 100)
    xp = bp / 4
    assert beta < bp
    rp_max = 5 * bp
    eps_abs = round_up(Fr(1, 4) * rp_max * rp_max * bp * bp * Fr(1, 48))
    e2_abs = exp_up_fn(2 * eps_abs)
    cm_abs = (e2_abs + 1) / 2
    dr_abs = (e2_abs - 1) / 2
    a11_abs = Fr(1, 4) * cm_abs + (dr_abs + dr_abs * dr_abs) * sqrt_up_fn(Fr(1, 12))
    cs_abs = round_up(bp * a11_abs + Fr(1, 10**11), 10**12)
    cc_abs = round_up(bp * bp * a11_abs * Fr(1, 4) + Fr(1, 10**11), 10**12)
    cs_cc_abs = cs_abs + cc_abs
    assert cs_max <= (beta / bp) * cs_abs
    # Crucial for 2-link paired rungs (`|Delta t| = 2` cross-rung jumps): verify `cc_max` carries
    # TWO powers `(beta / bp)^2` so `max(|Delta t|, |Delta r|) <= K_beta` holds on every walk step!
    assert cc_max <= ((beta / bp) ** 2) * cc_abs
    assert c_sum <= (beta / bp) * cs_cc_abs
    assert xb <= (beta / bp) * xp

    # Majorant constants at beta' = 51/100 (valid for BOTH 1-link rungs with coeff xp and <=2 axial
    # rung neighbors, AND 2-link rung pairs with coeff cs_cc_abs and <=1 external axial rung neighbor
    # in the interior / 0 external axial rung neighbors + 1 end spoke at t in {0, N-1}!):
    A_m, P_m, O_m, r_m = Fr(17, 2), Fr(14, 1), Fr(15, 2), Fr(5, 4)
    rg_coeff_abs = max(xp, cs_cc_abs)
    assert 1 + cs_cc_abs * (3 * A_m + P_m + O_m) <= A_m
    assert 1 + cs_cc_abs * ((3 + r_m) * A_m + P_m) <= A_m
    assert 1 + xp * (4 * A_m + P_m + O_m) <= A_m
    assert 1 + xp * ((4 + r_m) * A_m + P_m) <= A_m
    # 1-link rungs (xp, <=5 spokes + 2 rungs) AND 2-link rungs (cs_cc_abs, 4 spokes + 1 rung interior, 5 spokes + 0 rungs end):
    assert 5 + xp * (5 * A_m + 2 * P_m) <= P_m
    assert 5 + cs_cc_abs * (4 * A_m + P_m) <= P_m and 5 + cs_cc_abs * (5 * A_m) <= P_m
    assert xp * (5 * A_m + 2 * O_m) <= O_m
    assert cs_cc_abs * (4 * A_m + O_m) <= O_m and cs_cc_abs * (5 * A_m) <= O_m
    assert rg_coeff_abs * A_m <= r_m

    U_m, L_m, R_m = Fr(20, 1), Fr(3, 1), Fr(45, 1)
    assert 1 + cs_cc_abs * 5 * U_m <= U_m
    assert 1 + 6 * xp * U_m <= U_m
    assert 1 + 7 * xp * U_m <= U_m and 1 + 5 * cs_cc_abs * U_m <= U_m
    assert 1 + L_m + cs_cc_abs * (4 + r_m) * U_m <= U_m
    assert 1 + L_m + xp * (5 + r_m) * U_m <= U_m
    assert rg_coeff_abs * U_m <= L_m
    for c_ch in (0, 1, 2):
        assert 1 + c_ch * L_m + cs_cc_abs * (3 + (2 - c_ch) + c_ch * r_m) * R_m <= R_m
        assert 1 + c_ch * L_m + xp * (4 + (2 - c_ch) + c_ch * r_m) * R_m <= R_m
    assert 1 + 7 * xp * R_m <= R_m and 1 + 5 * cs_cc_abs * R_m <= R_m
    ev_cap = 3 * rg_coeff_abs * R_m
    assert ev_cap < 20

    # Find smallest step_half <= 120 with (bp / beta)^step_half > 2 in exact integer arithmetic:
    ratio_step = beta / bp
    step_half = next(
        k
        for k in range(1, 150)
        if (ratio_step.denominator ** k) > 2 * (ratio_step.numerator ** k)
    )
    n_halvings = (P_full - 3) // step_half
    assert n_halvings >= 18
    N_side = 2 ** N_exp
    d_layer = P_full + 2
    # 4 events per bulk site * (20 / 2^n_halvings) + boundary strip (4 d N * 144 * 20 / N^2):
    eps_finite = Fr(80, 2 ** n_halvings) + Fr(11520 * d_layer, N_side)

    # 2) Build even Profile proposals in float, then round UP to integers and verify on FULL P_full cycle!
    assert 4 * K_near < 192 < P_full
    if not carbon5_mode:
        assert P_full % 4 == 1  # Ensures 1..(P_full-1)/2 has even length M for symmetric rung pairing!
        assert K_near % 2 == 1  # So near indices 1..K_near-1 consist of complete rung pairs (1,2), ..., (K_near-2, K_near-1)!

    x_fl, cs_fl, cc_fl, csum_fl = float(xb), float(cs_max), float(cc_max), float(c_sum)
    s2_fl = [(float(cs), float(cc)) for cs, cc in s2_exact]

    def prof_sum_fl(pf):
        far_v, near_v = pf
        return near_v[0] + 2.0 * sum(near_v[1:]) + (P_full - (2 * K_near - 1)) * far_v

    def prof_at_fl(pf, d: int):
        return pf[1][d] if d < K_near else pf[0]

    def conv_even_prof_fl(pa, pb):
        fa, na = pa
        fb, nb = pb
        Sa = prof_sum_fl(pa)
        Sb = prof_sum_fl(pb)
        base = fa * Sb + fb * Sa - P_full * fa * fb
        da = [na[abs(u)] - fa for u in range(-(K_near - 1), K_near)]
        db = [nb[abs(u)] - fb for u in range(-(K_near - 1), K_near)]
        M0 = K_near - 1
        vals = [base] * (2 * K_near)
        for idx_a, va in enumerate(da):
            if va == 0.0:
                continue
            ua = idx_a - M0
            for idx_b, vb in enumerate(db):
                t = ua + (idx_b - M0)
                if 0 <= t < 2 * K_near:
                    vals[t] += va * vb
        return (max(vals[K_near:]), vals[:K_near])

    def conv_v4_prof_fl(a4, b4):
        out = []
        for i in range(4):
            far_acc = 0.0
            near_acc = [0.0] * K_near
            for j in range(4):
                fc, nc = conv_even_prof_fl(a4[j], b4[i ^ j])
                far_acc += fc
                for t in range(K_near):
                    near_acc[t] += nc[t]
            out.append((far_acc, near_acc))
        return out

    h_pf = [(0.0, [0.0] * K_near) for _ in range(4)]
    b_pf = (0.0, [0.0] * K_near)
    slack = 500.0 / S_scale

    for _ in range(1200):
        m_pf = [
            (h_pf[i][0] + b_pf[0], [h_pf[i][1][t] + b_pf[1][t] for t in range(K_near)])
            for i in range(4)
        ]
        hm_pf = conv_v4_prof_fl(h_pf, m_pf)
        S_pf = []
        for i in range(4):
            ip = i ^ 3
            sf = (
                max(prof_at_fl(h_pf[i], K_near - 1) + h_pf[i][0], 2.0 * h_pf[i][0])
                + h_pf[ip][0]
                + b_pf[0]
                + hm_pf[i][0]
            )
            sn = []
            for t in range(K_near):
                ax_t = (
                    2.0 * prof_at_fl(h_pf[i], 1)
                    if t == 0
                    else prof_at_fl(h_pf[i], t - 1) + prof_at_fl(h_pf[i], t + 1)
                )
                d0_t = 1.0 if (i == 0 and t == 0) else 0.0
                sn.append(d0_t + ax_t + h_pf[ip][1][t] + b_pf[1][t] + hm_pf[i][1][t])
            S_pf.append((sf, sn))
        nh_pf = [None] * 4
        for ia, ib in ((0, 1), (1, 0), (2, 3), (3, 2)):
            nh_pf[ia] = (
                cs_fl * S_pf[ia][0] + cc_fl * S_pf[ib][0] + slack,
                [cs_fl * S_pf[ia][1][t] + cc_fl * S_pf[ib][1][t] + slack for t in range(K_near)],
            )
        if carbon5_mode:
            bf = (
                x_fl
                * (
                    max(prof_at_fl(b_pf, K_near - 1) + b_pf[0], 2.0 * b_pf[0])
                    + sum(h_pf[i][0] for i in range(4))
                )
                + slack
            )
            bn = [0.0] + [
                x_fl
                * (
                    prof_at_fl(b_pf, t - 1)
                    + prof_at_fl(b_pf, t + 1)
                    + sum(h_pf[i][1][t] for i in range(4))
                )
                + slack
                for t in range(1, K_near)
            ]
        else:
            # Paired rungs (1,2), (3,4), ...: each rung in pair (k, k+1) has ONLY 1 external axial rung neighbor!
            Lb_far = max(prof_at_fl(b_pf, K_near - 1), b_pf[0]) + sum(
                h_pf[i][0] for i in range(4)
            )
            bf = (cs_fl + cc_fl) * Lb_far + slack
            Lb_near = [0.0] * K_near
            for k in range(1, K_near, 2):
                Lb_near[k] = prof_at_fl(b_pf, k - 1) + sum(h_pf[i][1][k] for i in range(4))
                Lb_near[k + 1] = prof_at_fl(b_pf, k + 2) + sum(
                    h_pf[i][1][k + 1] for i in range(4)
                )
            bn = [0.0] * K_near
            for k in range(1, K_near, 2):
                bn[k] = cs_fl * Lb_near[k] + cc_fl * Lb_near[k + 1] + slack
                bn[k + 1] = cs_fl * Lb_near[k + 1] + cc_fl * Lb_near[k] + slack
        h_pf, b_pf = nh_pf, (bf, bn)

    def round_prof_int(pf, pin_zero: bool = False):
        far_val = int(math.ceil(pf[0] * S_scale))
        near_vals = [int(math.ceil(v * S_scale)) for v in pf[1]]
        if pin_zero:
            near_vals[0] = 0
        return far_val, near_vals

    h_profs = [round_prof_int(h_pf[i], False) for i in range(4)]
    b_prof = round_prof_int(b_pf, True)

    # Also build exact unscaled pair-sum profile hs_prof (for H = sum_t hs[t] when not carbon5_mode):
    if not carbon5_mode:
        b_up_pf = (b_prof[0] / S_scale, [v / S_scale for v in b_prof[1]])
        hs_pf = (
            sum(h_profs[i][0] for i in range(4)) / S_scale,
            [sum(h_profs[i][1][t] for i in range(4)) / S_scale for t in range(K_near)],
        )
        for _ in range(1000):
            m_sum_pf = (
                hs_pf[0] + 4.0 * b_up_pf[0],
                [hs_pf[1][t] + 4.0 * b_up_pf[1][t] for t in range(K_near)],
            )
            conv_s = conv_even_prof_fl(hs_pf, m_sum_pf)
            hsf = (
                csum_fl
                * (
                    max(prof_at_fl(hs_pf, K_near - 1) + hs_pf[0], 2.0 * hs_pf[0])
                    + hs_pf[0]
                    + 4.0 * b_up_pf[0]
                    + conv_s[0]
                )
                + slack
            )
            hsn = []
            for t in range(K_near):
                ax_t = (
                    2.0 * prof_at_fl(hs_pf, 1)
                    if t == 0
                    else prof_at_fl(hs_pf, t - 1) + prof_at_fl(hs_pf, t + 1)
                )
                d0_t = 1.0 if t == 0 else 0.0
                hsn.append(
                    csum_fl * (d0_t + ax_t + hs_pf[1][t] + 4.0 * b_up_pf[1][t] + conv_s[1][t])
                    + slack
                )
            hs_pf = (hsf, hsn)
        hs_prof = round_prof_int(hs_pf, False)
    else:
        hs_prof = None

    # Solve root z_pf against rounded (h_profs, b_prof):
    m_up_pf = [
        (
            (h_profs[i][0] + b_prof[0]) / S_scale,
            [(h_profs[i][1][t] + b_prof[1][t]) / S_scale for t in range(K_near)],
        )
        for i in range(4)
    ]
    z_pf = [(10.0, [0.0 if (i == 0 and t == 0) else 10.0 for t in range(K_near)]) for i in range(4)]
    z_slack = 250.0 / S_scale

    def dual2_fl(za: float, zb: float) -> float:
        if carbon5_mode:
            return cs_fl * za + cc_fl * zb
        return max(cs * za + cc * zb for cs, cc in s2_fl)

    for _ in range(1200):
        W_pf = [None] * 4
        for ia, ib in ((0, 1), (1, 0), (2, 3), (3, 2)):
            wf = dual2_fl(z_pf[ia][0], z_pf[ib][0])
            wn = [dual2_fl(z_pf[ia][1][t], z_pf[ib][1][t]) for t in range(K_near)]
            W_pf[ia] = (wf, wn)
        W_pf[0][1][0] = 0.0
        W_pf[1][1][0] = x_fl * z_pf[1][1][0]
        mW_pf = conv_v4_prof_fl(m_up_pf, W_pf)
        nz_pf = []
        for i in range(4):
            ip = i ^ 3
            zf = (
                1.0
                + max(prof_at_fl(W_pf[i], K_near - 1) + W_pf[i][0], 2.0 * W_pf[i][0])
                + W_pf[ip][0]
                + 2.0 * mW_pf[i][0]
                + z_slack
            )
            zn = []
            for t in range(K_near):
                if i == 0 and t == 0:
                    zn.append(0.0)
                else:
                    ax_w = (
                        2.0 * prof_at_fl(W_pf[i], 1)
                        if t == 0
                        else prof_at_fl(W_pf[i], t - 1) + prof_at_fl(W_pf[i], t + 1)
                    )
                    zn.append(1.0 + ax_w + W_pf[ip][1][t] + 2.0 * mW_pf[i][1][t] + z_slack)
            nz_pf.append((zf, zn))
        z_pf = nz_pf

    z_profs = [round_prof_int(z_pf[i], i == 0) for i in range(4)]

    # ==========================================================================
    # 3) INDEPENDENT 100% EXACT INTEGER / RATIONAL CHECK ON FULL P_full CYCLE!
    # ==========================================================================
    def expand_prof(prof):
        far_v, near_v = prof
        res = [far_v] * P_full
        for t, val in enumerate(near_v):
            res[t] = val
            if t > 0:
                res[P_full - t] = val
        return res

    h_full = [expand_prof(hp) for hp in h_profs]
    b_full = expand_prof(b_prof)
    z_full = [expand_prof(zp) for zp in z_profs]
    assert b_full[0] == 0 and z_full[0][0] == 0

    m_full = [[h_full[i][t] + b_full[t] for t in range(P_full)] for i in range(4)]

    def conv_v4_int(A, B):
        out = [[0] * P_full for _ in range(4)]
        for i in range(4):
            for j in range(4):
                c = conv_cyclic_int(A[j], B[i ^ j])
                for t in range(P_full):
                    out[i][t] += c[t]
        return out

    hm_full = conv_v4_int(h_full, m_full)
    S_num = [[0] * P_full for _ in range(4)]
    for i in range(4):
        ip = i ^ 3
        for t in range(P_full):
            d0 = S_scale if (i == 0 and t == 0) else 0
            lin_s = (
                d0
                + h_full[i][(t - 1) % P_full]
                + h_full[i][(t + 1) % P_full]
                + h_full[ip][t]
                + b_full[t]
            )
            S_num[i][t] = lin_s * S_scale + hm_full[i][t]  # exact numerator over S_scale^2

    # Verify coordinatewise h_full[i][t] at EVERY (i, t) on the full P_full cycle!
    for t in range(P_full):
        for ia, ib in ((0, 1), (1, 0), (2, 3), (3, 2)):
            assert Fr(h_full[ia][t], S_scale) >= cs_max * Fr(
                S_num[ia][t], S_scale**2
            ) + cc_max * Fr(S_num[ib][t], S_scale**2)

    # Verify b_full[t] at EVERY t in 1..P_full-1:
    if carbon5_mode:
        for t in range(1, P_full):
            rhs_b = xb * Fr(
                b_full[(t - 1) % P_full]
                + b_full[(t + 1) % P_full]
                + sum(h_full[i][t] for i in range(4)),
                S_scale,
            )
            assert Fr(b_full[t], S_scale) >= rhs_b
    else:
        M_half = (P_full - 1) // 2
        assert M_half % 2 == 0
        rg_partner = [None] * P_full
        for k in range(1, M_half, 2):
            rg_partner[k] = k + 1
            rg_partner[k + 1] = k
            rg_partner[P_full - k] = P_full - (k + 1)
            rg_partner[P_full - (k + 1)] = P_full - k
        Lb_int = [0] * P_full
        for t in range(1, P_full):
            pt = rg_partner[t]
            assert pt is not None and pt != t and abs((t - pt) % P_full) in (1, P_full - 1)
            ax_b = (0 if (t - 1) % P_full == pt else b_full[(t - 1) % P_full]) + (
                0 if (t + 1) % P_full == pt else b_full[(t + 1) % P_full]
            )
            Lb_int[t] = ax_b + sum(h_full[i][t] for i in range(4))
        for t in range(1, P_full):
            pt = rg_partner[t]
            rhs_b = cs_max * Fr(Lb_int[t], S_scale) + cc_max * Fr(Lb_int[pt], S_scale)
            assert Fr(b_full[t], S_scale) >= rhs_b

    # Verify unscaled pair-sum hs_full[t] at EVERY t in 0..P_full-1 (when not carbon5_mode):
    if not carbon5_mode:
        hs_full = expand_prof(hs_prof)
        ms_full = [hs_full[t] + 4 * b_full[t] for t in range(P_full)]
        conv_hs = conv_cyclic_int(hs_full, ms_full)
        for t in range(P_full):
            d0 = S_scale if t == 0 else 0
            lin_hs = d0 + hs_full[(t - 1) % P_full] + hs_full[(t + 1) % P_full] + hs_full[t] + 4 * b_full[t]
            rhs_hs = c_sum * Fr(lin_hs * S_scale + conv_hs[t], S_scale**2)
            assert Fr(hs_full[t], S_scale) >= rhs_hs
        H_ex = Fr(sum(hs_full), S_scale)
    else:
        H_ex = Fr(sum(sum(r) for r in h_full), S_scale)

    B_ex = Fr(sum(b_full), S_scale)
    assert H_ex < 1

    # Verify root z_full[i][t] at EVERY (i, t) on the full P_full cycle!
    def exact_root_dual(za: Fr, zb: Fr) -> Fr:
        if carbon5_mode:
            return cs_max * za + cc_max * zb
        return max(cs * za + cc * zb for cs, cc in s2_exact)

    W_ex = [[Fr(0)] * P_full for _ in range(4)]
    for t in range(P_full):
        if t == 0:
            W_ex[0][0] = Fr(0)
            W_ex[1][0] = xb * Fr(z_full[1][0], S_scale)
        else:
            W_ex[0][t] = exact_root_dual(Fr(z_full[0][t], S_scale), Fr(z_full[1][t], S_scale))
            W_ex[1][t] = exact_root_dual(Fr(z_full[1][t], S_scale), Fr(z_full[0][t], S_scale))
        W_ex[2][t] = exact_root_dual(Fr(z_full[2][t], S_scale), Fr(z_full[3][t], S_scale))
        W_ex[3][t] = exact_root_dual(Fr(z_full[3][t], S_scale), Fr(z_full[2][t], S_scale))

    D_W = (cs_max.denominator * xb.denominator) * S_scale
    W_scaled = [[int(W_ex[i][t] * D_W) for t in range(P_full)] for i in range(4)]
    # Assert exact integer scaling with zero rounding loss:
    for i in range(4):
        for t in range(P_full):
            assert Fr(W_scaled[i][t], D_W) == W_ex[i][t]
    mW_scaled = conv_v4_int(m_full, W_scaled)

    for i in range(4):
        ip = i ^ 3
        for t in range(P_full):
            if i == 0 and t == 0:
                assert z_full[0][0] == 0
                continue
            rhs_z = (
                Fr(1)
                + W_ex[i][(t - 1) % P_full]
                + W_ex[i][(t + 1) % P_full]
                + W_ex[ip][t]
                + 2 * Fr(mW_scaled[i][t], S_scale * D_W)
            )
            assert Fr(z_full[i][t], S_scale) >= rhs_z, (
                f"Bulk root check failed at i={i}, t={t}"
            )

    kick_N = W_ex[1][0] + W_ex[3][0]
    kick_P = 4 * W_ex[0][1]
    v_ex = kick_P / kick_N
    assert 1 <= v_ex <= 3
    T_ex = (H_ex + B_ex * v_ex) / (1 - H_ex)
    q_circ = kick_N * (1 + 2 * T_ex)
    q_upper = q_circ + eps_finite
    assert q_upper < 1, f"Bulk contraction failed: q_upper = {float(q_upper)}"

    s2_den_int = 10**15
    s2_scaled_pairs = []
    for cs_q, cc_q in s2_exact:
        cs_sc = cs_q * s2_den_int
        cc_sc = cc_q * s2_den_int
        assert cs_sc.denominator == 1 and cc_sc.denominator == 1
        s2_scaled_pairs.append((cs_sc.numerator, cc_sc.numerator))
    cs_max_sc = cs_max * s2_den_int
    cc_max_sc = cc_max * s2_den_int
    c_sum_sc = c_sum * s2_den_int
    assert cs_max_sc.denominator == 1 and cc_max_sc.denominator == 1 and c_sum_sc.denominator == 1

    return {
        "mode": "carbon5_audit" if carbon5_mode else "agy_bulk_2L",
        "beta": f"{beta.numerator}/{beta.denominator}",
        "beta_float": float(beta),
        "P_full": P_full,
        "K_near": K_near,
        "S_scale": S_scale,
        "N_min_exponent": N_exp,
        "step_half": step_half,
        "n_halvings": n_halvings,
        "H_float": float(H_ex),
        "B_float": float(B_ex),
        "v_float": float(v_ex),
        "q_circ": f"{q_circ.numerator}/{q_circ.denominator}",
        "q_circ_float": float(q_circ),
        "eps_finite": f"{eps_finite.numerator}/{eps_finite.denominator}",
        "eps_finite_float": float(eps_finite),
        "q_upper": f"{q_upper.numerator}/{q_upper.denominator}",
        "q_upper_float": float(q_upper),
        "margin_float": float(1 - q_upper),
        "s2_table": s2_scaled_pairs,
        "s2_den": s2_den_int,
        "cs_max_num": cs_max_sc.numerator,
        "cc_max_num": cc_max_sc.numerator,
        "c_sum_num": c_sum_sc.numerator,
        "profiles": {
            "h0": h_profs[0],
            "h1": h_profs[1],
            "h2": h_profs[2],
            "h3": h_profs[3],
            "hs": hs_prof,
            "rung": b_prof,
            "z0": z_profs[0],
            "z1": z_profs[1],
            "z2": z_profs[2],
            "z3": z_profs[3],
        },
    }


def emit_lean_bulk_certificate(cert: dict, out_lean: Path) -> None:
    """
    Emits a self-contained, zero-axiom Lean 4.36.0 integer certificate (`import Init`,
    `by decide +kernel`, no `omit`, no `sorry`, no `native_decide`) verifying ALL short-cycle
    Kronecker-packed integer profile recurrences (`h0..h3`, `hs`, `rung`, `z0..z3`),
    Kronecker digit room (`roomOK`), finite-square tail budget (`FiniteBudget`), AND
    `q_upper < 1` (`bulk_05065_contraction`) for `beta = 1013/2000 = 0.5065`, and dual-simulates
    every Lean check in Python!
    """
    p_full = cert["P_full"]
    p_short = 193  # Odd short cycle: 4 * K_near = 180 < 193 < 2049, and (193 - 1)/2 = 96 is even!
    s_scale = cert["S_scale"]
    s2_den = cert["s2_den"]
    beta_fr = Fr(cert["beta"])
    b_num, b_den = beta_fr.numerator, beta_fr.denominator
    n_exp = cert["N_min_exponent"]
    step_half = cert["step_half"]
    n_halvings = cert["n_halvings"]
    eps_fr = Fr(cert["eps_finite"])
    pr = cert["profiles"]
    s2_pairs = cert["s2_table"]
    cs_max_n = cert["cs_max_num"]
    cc_max_n = cert["cc_max_num"]
    c_sum_n = cert["c_sum_num"]

    # Pre-verify in Python the exact Lean integer expressions on p_short = 193:
    def expand_short(pf):
        fv, nv = pf
        k = len(nv)
        mid = p_short + 1 - 2 * k
        return list(nv) + [fv] * mid + list(reversed(nv[1:]))

    assert len(expand_short(pr["h0"])) == p_short

    def py_dual_s2(za, zb):
        return max(cs_n * za + cc_n * zb for cs_n, cc_n in s2_pairs)

    # Construct Profile representations w0Prof..w3Prof of W numerators over (4 * b_den * s2_den):
    k_z = len(pr["z0"][1])
    w_profs = []
    for i in range(4):
        if i == 0:
            wf = 4 * b_den * py_dual_s2(pr["z0"][0], pr["z1"][0])
            wn = [
                0 if t == 0 else 4 * b_den * py_dual_s2(pr["z0"][1][t], pr["z1"][1][t])
                for t in range(k_z)
            ]
        elif i == 1:
            wf = 4 * b_den * py_dual_s2(pr["z1"][0], pr["z0"][0])
            wn = [
                b_num * s2_den * pr["z1"][1][0]
                if t == 0
                else 4 * b_den * py_dual_s2(pr["z1"][1][t], pr["z0"][1][t])
                for t in range(k_z)
            ]
        elif i == 2:
            wf = 4 * b_den * py_dual_s2(pr["z2"][0], pr["z3"][0])
            wn = [4 * b_den * py_dual_s2(pr["z2"][1][t], pr["z3"][1][t]) for t in range(k_z)]
        else:
            wf = 4 * b_den * py_dual_s2(pr["z3"][0], pr["z2"][0])
            wn = [4 * b_den * py_dual_s2(pr["z3"][1][t], pr["z2"][1][t]) for t in range(k_z)]
        w_profs.append((wf, wn))

    # Verify room bound < (2^64)^6 / 2 in Python AND mirror in Lean `roomOK`:
    max_prof_val = max(
        max(pf[0], max(pf[1]))
        for pf in (
            pr["h0"],
            pr["h1"],
            pr["h2"],
            pr["h3"],
            pr["hs"],
            pr["rung"],
            pr["z0"],
            pr["z1"],
            pr["z2"],
            pr["z3"],
        )
    )
    max_w_val = max(max(pf[0], max(pf[1])) for pf in w_profs)
    radix_val = (2**64) ** 6
    assert (4 * b_den * s2_den * s_scale + 1) * (32 * p_full + 64) * (max_prof_val + 1) * (max_w_val + 1) < radix_val // 2

    # Verify FiniteBudget in Python integers:
    assert step_half * n_halvings + 3 <= p_full
    assert 2 * ((100 * b_num) ** step_half) < ((51 * b_den) ** step_half)
    d_layer = p_full + 2
    side_val = 2**n_exp
    assert 2 * d_layer + 4 < side_val
    raw_err_num = 80 * side_val + 11520 * d_layer * (2**n_halvings)
    raw_err_den = (2**n_halvings) * side_val
    assert Fr(raw_err_num, raw_err_den) == eps_fr
    assert eps_fr.numerator < eps_fr.denominator

    # Verify exact Lean bulkStrictContraction inequality in Python integers:
    def py_prof_mass(pf):
        xs = expand_short(pf)
        return sum(xs) + (p_full - p_short) * pf[0]

    hs_tot = py_prof_mass(pr["hs"])
    b_tot = py_prof_mass(pr["rung"])
    w1_0 = w_profs[1][1][0]
    w3_0 = w_profs[3][1][0]
    w0_1 = w_profs[0][1][1]
    kick_n = w1_0 + w3_0
    kick_p = 4 * w0_1
    w_den = 4 * b_den * s2_den * s_scale
    assert hs_tot < s_scale
    assert kick_n <= kick_p <= 3 * kick_n
    lhs_strict = (kick_n * (s_scale + hs_tot) + 2 * kick_p * b_tot) * eps_fr.denominator + w_den * (
        s_scale - hs_tot
    ) * eps_fr.numerator
    rhs_strict = w_den * (s_scale - hs_tot) * eps_fr.denominator
    assert lhs_strict < rhs_strict

    def fmt_prof(pf) -> str:
        far_v, near_v = pf
        items = ", ".join(str(x) for x in near_v)
        return f"⟨{far_v}, [{items}]⟩"

    s2_pairs_str = ",\n    ".join(f"({cs_n}, {cc_n})" for cs_n, cc_n in s2_pairs)

    lean_src = f"""import Init

/-!
Standalone integer certificate for the `V_4`-covariant 2L-sub-blocked nested Wilson square
at `beta = {b_num}/{b_den} = {float(beta_fr):.4f}` (`library/gap-crux-agy.md` Section 2, generated by
`agy-crux/verify_strong_edges_agy.py`).

Uses the same Kronecker integer packing (`radix = (2^64)^6`), `roomOK` non-overflow guard,
`FiniteBudget` open-square tail verification, and `decide +kernel` reduction as
`lean/strongedge/BigBlockEdge.lean` (Lean 4.36.0 compatible: no `omit` parameter name,
no `sorry`, no `native_decide`, no external stdlib dependencies, zero axioms).
-/

namespace StrongEdge.AgyBulk5065

set_option maxRecDepth 8192
set_option maxHeartbeats 0

def radix : Nat := (2^64)^6
def place (n : Nat) : Nat := radix^n
def ones (n : Nat) : Nat := (place n - 1) / (radix - 1)

def indexD {{α : Type}} (fallback : α) : List α → Nat → α
  | [], _ => fallback
  | x :: _, 0 => x
  | _ :: xs, k + 1 => indexD fallback xs k

structure Profile where
  far : Nat
  near : List Nat

def profMax (v : Profile) : Nat :=
  v.near.foldl max v.far

def lowDigits (xs : List Nat) : Nat :=
  xs.foldr (fun a s => a + radix * s) 0

def pack (n : Nat) (v : Profile) : Nat :=
  let k := v.near.length
  let middle := n + 1 - 2 * k
  lowDigits v.near + v.far * ones middle * place k +
    lowDigits v.near.tail.reverse * place (n + 1 - k)

def digit (v t : Nat) : Nat := (v / place t) % radix
def mass (v : Nat) : Nat := v % (radix - 1)

def axial (n v : Nat) : Nat :=
  ((v * radix) % place n) + (v / place (n - 1)) +
    (v / radix) + (v % radix) * place (n - 1)

def foldCycle (n u : Nat) : Nat := u % place n + u / place n

def convScalar (n full u v farU farV : Nat) : Nat :=
  foldCycle n (u * v) + (full - n) * farU * farV * ones n

def digitsLE : Nat → Nat → Nat → Bool
  | 0, _, _ => true
  | n + 1, a, b => Nat.ble (a % radix) (b % radix) &&
      digitsLE n (a / radix) (b / radix)

def eachLE (n : Nat) (skipFirst : Bool) (a b : Nat) : Bool :=
  if skipFirst then digitsLE (n - 1) (a / radix) (b / radix) else digitsLE n a b

def pFull : Nat := {p_full}
def pShort : Nat := {p_short}
def kNear : Nat := {k_z}
def scale : Nat := {s_scale}
def s2Den : Nat := {s2_den}
def betaNum : Nat := {b_num}
def betaDen : Nat := {b_den}
def csMaxNum : Nat := {cs_max_n}
def ccMaxNum : Nat := {cc_max_n}
def cSumNum : Nat := {c_sum_n}
def stepHalf : Nat := {step_half}
def nHalvings : Nat := {n_halvings}
def sideExp : Nat := {n_exp}
def side : Nat := 2^sideExp
def layer : Nat := pFull + 2
def epsNum : Nat := {eps_fr.numerator}
def epsDen : Nat := {eps_fr.denominator}

def s2Table : List (Nat × Nat) := [
    {s2_pairs_str}
  ]

def h0Prof : Profile := {fmt_prof(pr["h0"])}
def h1Prof : Profile := {fmt_prof(pr["h1"])}
def h2Prof : Profile := {fmt_prof(pr["h2"])}
def h3Prof : Profile := {fmt_prof(pr["h3"])}
def hsProf : Profile := {fmt_prof(pr["hs"])}
def rungProf : Profile := {fmt_prof(pr["rung"])}
def z0Prof : Profile := {fmt_prof(pr["z0"])}
def z1Prof : Profile := {fmt_prof(pr["z1"])}
def z2Prof : Profile := {fmt_prof(pr["z2"])}
def z3Prof : Profile := {fmt_prof(pr["z3"])}
def w0Prof : Profile := {fmt_prof(w_profs[0])}
def w1Prof : Profile := {fmt_prof(w_profs[1])}
def w2Prof : Profile := {fmt_prof(w_profs[2])}
def w3Prof : Profile := {fmt_prof(w_profs[3])}

def dualS2Num (za zb : Nat) : Nat :=
  s2Table.foldl (fun acc pq => max acc (pq.1 * za + pq.2 * zb)) 0

def profAt (v : Profile) (t : Nat) : Nat :=
  if t < v.near.length then indexD v.far v.near t
  else if pShort - t < v.near.length then indexD v.far v.near (pShort - t)
  else v.far

def roomOK : Bool :=
  let allP := [h0Prof, h1Prof, h2Prof, h3Prof, hsProf, rungProf, z0Prof, z1Prof, z2Prof, z3Prof]
  let allW := [w0Prof, w1Prof, w2Prof, w3Prof]
  let lenOK := allP.all (fun p => p.near.length == kNear) && allW.all (fun p => p.near.length == kNear)
  let maxP := allP.foldl (fun acc p => max acc (profMax p)) 0
  let maxW := allW.foldl (fun acc p => max acc (profMax p)) 0
  lenOK &&
  Nat.ble (4 * kNear + 12) pShort &&
  Nat.ble pShort pFull &&
  Nat.ble ((4 * betaDen * s2Den * scale + 1) * (32 * pFull + 64) * (maxP + 1) * (maxW + 1)) (radix / 2)

def h0Pack : Nat := pack pShort h0Prof
def h1Pack : Nat := pack pShort h1Prof
def h2Pack : Nat := pack pShort h2Prof
def h3Pack : Nat := pack pShort h3Prof
def hsPack : Nat := pack pShort hsProf
def bPack : Nat := pack pShort rungProf
def z0Pack : Nat := pack pShort z0Prof
def z1Pack : Nat := pack pShort z1Prof
def z2Pack : Nat := pack pShort z2Prof
def z3Pack : Nat := pack pShort z3Prof
def w0Pack : Nat := pack pShort w0Prof
def w1Pack : Nat := pack pShort w1Prof
def w2Pack : Nat := pack pShort w2Prof
def w3Pack : Nat := pack pShort w3Prof

def mPack (hP : Nat) : Nat := hP + bPack
def mFar (hF : Nat) : Nat := hF + rungProf.far

def convV4 (i : Nat) (a0 a1 a2 a3 b0 b1 b2 b3 fa0 fa1 fa2 fa3 fb0 fb1 fb2 fb3 : Nat) : Nat :=
  match i % 4 with
  | 0 => convScalar pShort pFull a0 b0 fa0 fb0 + convScalar pShort pFull a1 b1 fa1 fb1 +
         convScalar pShort pFull a2 b2 fa2 fb2 + convScalar pShort pFull a3 b3 fa3 fb3
  | 1 => convScalar pShort pFull a0 b1 fa0 fb1 + convScalar pShort pFull a1 b0 fa1 fb0 +
         convScalar pShort pFull a2 b3 fa2 fb3 + convScalar pShort pFull a3 b2 fa3 fb2
  | 2 => convScalar pShort pFull a0 b2 fa0 fb2 + convScalar pShort pFull a1 b3 fa1 fb3 +
         convScalar pShort pFull a2 b0 fa2 fb0 + convScalar pShort pFull a3 b1 fa3 fb1
  | _ => convScalar pShort pFull a0 b3 fa0 fb3 + convScalar pShort pFull a1 b2 fa1 fb2 +
         convScalar pShort pFull a2 b1 fa2 fb1 + convScalar pShort pFull a3 b0 fa3 fb0

def sLoadNum (i : Nat) : Nat :=
  let hSelf := match i % 4 with | 0 => h0Pack | 1 => h1Pack | 2 => h2Pack | _ => h3Pack
  let hIp   := match i % 4 with | 0 => h3Pack | 1 => h2Pack | 2 => h1Pack | _ => h0Pack
  let d0    := if i % 4 == 0 then scale else 0
  let hm    := convV4 i h0Pack h1Pack h2Pack h3Pack
                 (mPack h0Pack) (mPack h1Pack) (mPack h2Pack) (mPack h3Pack)
                 h0Prof.far h1Prof.far h2Prof.far h3Prof.far
                 (mFar h0Prof.far) (mFar h1Prof.far) (mFar h2Prof.far) (mFar h3Prof.far)
  scale * (d0 + axial pShort hSelf + hIp + bPack) + hm

def hRowsOK : Bool :=
  let s0 := sLoadNum 0
  let s1 := sLoadNum 1
  let s2 := sLoadNum 2
  let s3 := sLoadNum 3
  let denom := scale * s2Den
  eachLE pShort false (csMaxNum * s0 + ccMaxNum * s1) (denom * h0Pack) &&
  eachLE pShort false (csMaxNum * s1 + ccMaxNum * s0) (denom * h1Pack) &&
  eachLE pShort false (csMaxNum * s2 + ccMaxNum * s3) (denom * h2Pack) &&
  eachLE pShort false (csMaxNum * s3 + ccMaxNum * s2) (denom * h3Pack)

def hsRowOK : Bool :=
  let msPack := hsPack + 4 * bPack
  let msFar  := hsProf.far + 4 * rungProf.far
  let convHs := convScalar pShort pFull hsPack msPack hsProf.far msFar
  let rhsNum := cSumNum * (scale * (scale + axial pShort hsPack + hsPack + 4 * bPack) + convHs)
  eachLE pShort false rhsNum (scale * s2Den * hsPack)

def rungPartnerShort (t : Nat) : Nat :=
  let mHalf := (pShort - 1) / 2
  if t == 0 then 0
  else if t ≤ mHalf then (if t % 2 == 1 then t + 1 else t - 1)
  else
    let u := pShort - t
    let pu := if u % 2 == 1 then u + 1 else u - 1
    pShort - pu

def rungLoadAt (t : Nat) : Nat :=
  let pt := rungPartnerShort t
  let prev := (t + pShort - 1) % pShort
  let next := (t + 1) % pShort
  let axB := (if prev == pt then 0 else profAt rungProf prev) +
             (if next == pt then 0 else profAt rungProf next)
  axB + profAt h0Prof t + profAt h1Prof t + profAt h2Prof t + profAt h3Prof t

def rungRowOK : Bool :=
  let rec go : Nat → Bool
    | 0 => digit bPack 0 == 0
    | t + 1 =>
      let u := t + 1
      let pu := rungPartnerShort u
      Nat.ble (csMaxNum * rungLoadAt u + ccMaxNum * rungLoadAt pu) (s2Den * profAt rungProf u) &&
      go t
  go (pShort - 1)

-- W numerators over (4 * betaDen * s2Den) verified against w0Prof..w3Prof:
def wNumAt (i t : Nat) : Nat :=
  match i % 4 with
  | 0 => if t == 0 then 0 else 4 * betaDen * dualS2Num (profAt z0Prof t) (profAt z1Prof t)
  | 1 => if t == 0 then betaNum * s2Den * profAt z1Prof 0
         else 4 * betaDen * dualS2Num (profAt z1Prof t) (profAt z0Prof t)
  | 2 => 4 * betaDen * dualS2Num (profAt z2Prof t) (profAt z3Prof t)
  | _ => 4 * betaDen * dualS2Num (profAt z3Prof t) (profAt z2Prof t)

def wProfsOK : Bool :=
  let farOK :=
    (w0Prof.far == 4 * betaDen * dualS2Num z0Prof.far z1Prof.far) &&
    (w1Prof.far == 4 * betaDen * dualS2Num z1Prof.far z0Prof.far) &&
    (w2Prof.far == 4 * betaDen * dualS2Num z2Prof.far z3Prof.far) &&
    (w3Prof.far == 4 * betaDen * dualS2Num z3Prof.far z2Prof.far)
  let rec nearOK : Nat → Bool
    | 0 =>
      (profAt w0Prof 0 == wNumAt 0 0) && (profAt w1Prof 0 == wNumAt 1 0) &&
      (profAt w2Prof 0 == wNumAt 2 0) && (profAt w3Prof 0 == wNumAt 3 0)
    | t + 1 =>
      let u := t + 1
      (profAt w0Prof u == wNumAt 0 u) && (profAt w1Prof u == wNumAt 1 u) &&
      (profAt w2Prof u == wNumAt 2 u) && (profAt w3Prof u == wNumAt 3 u) &&
      nearOK t
  farOK && nearOK (kNear - 1)

def zRowsOK : Bool :=
  let m0 := mPack h0Pack; let m1 := mPack h1Pack; let m2 := mPack h2Pack; let m3 := mPack h3Pack
  let mf0 := mFar h0Prof.far; let mf1 := mFar h1Prof.far
  let mf2 := mFar h2Prof.far; let mf3 := mFar h3Prof.far
  let mw0 := convV4 0 m0 m1 m2 m3 w0Pack w1Pack w2Pack w3Pack mf0 mf1 mf2 mf3 w0Prof.far w1Prof.far w2Prof.far w3Prof.far
  let mw1 := convV4 1 m0 m1 m2 m3 w0Pack w1Pack w2Pack w3Pack mf0 mf1 mf2 mf3 w0Prof.far w1Prof.far w2Prof.far w3Prof.far
  let mw2 := convV4 2 m0 m1 m2 m3 w0Pack w1Pack w2Pack w3Pack mf0 mf1 mf2 mf3 w0Prof.far w1Prof.far w2Prof.far w3Prof.far
  let mw3 := convV4 3 m0 m1 m2 m3 w0Pack w1Pack w2Pack w3Pack mf0 mf1 mf2 mf3 w0Prof.far w1Prof.far w2Prof.far w3Prof.far
  let cDen := 4 * betaDen * s2Den * scale
  let baseOnes := cDen * scale * ones pShort
  wProfsOK &&
  (digit z0Pack 0 == 0) &&
  eachLE pShort true  (baseOnes + scale * (axial pShort w0Pack + w3Pack) + 2 * mw0) (cDen * z0Pack) &&
  eachLE pShort false (baseOnes + scale * (axial pShort w1Pack + w2Pack) + 2 * mw1) (cDen * z1Pack) &&
  eachLE pShort false (baseOnes + scale * (axial pShort w2Pack + w1Pack) + 2 * mw2) (cDen * z2Pack) &&
  eachLE pShort false (baseOnes + scale * (axial pShort w3Pack + w0Pack) + 2 * mw3) (cDen * z3Pack)

def profMass (v : Profile) : Nat :=
  mass (pack pShort v) + (pFull - pShort) * v.far

def hsTotal : Nat := profMass hsProf
def bTotal : Nat := profMass rungProf

def kickNNum : Nat := wNumAt 1 0 + wNumAt 3 0
def kickPNum : Nat := 4 * wNumAt 0 1
def wCommonDen : Nat := 4 * betaDen * s2Den * scale

structure FiniteBudget : Prop where
  cutoff : stepHalf * nHalvings + 3 ≤ pFull
  tail : 2 * (100 * betaNum)^stepHalf < (51 * betaDen)^stepHalf
  size : 2 * layer + 4 < side
  errExact : (80 * side + 11520 * layer * (2^nHalvings)) * epsDen = epsNum * ((2^nHalvings) * side)
  errSmall : epsNum < epsDen

theorem finiteBudget : FiniteBudget where
  cutoff := by decide +kernel
  tail := by decide +kernel
  size := by decide +kernel
  errExact := by decide +kernel
  errSmall := by decide +kernel

structure Bulk5065Certificate : Prop where
  room : roomOK = true
  frontRows : hRowsOK = true
  pairSumRow : hsRowOK = true
  rungRows : rungRowOK = true
  rootRows : zRowsOK = true
  massSubcritical : hsTotal < scale
  weightWindow : kickNNum ≤ kickPNum ∧ kickPNum ≤ 3 * kickNNum
  finiteBudgetOK : FiniteBudget
  strictContraction :
    (kickNNum * (scale + hsTotal) + 2 * kickPNum * bTotal) * epsDen +
      wCommonDen * (scale - hsTotal) * epsNum <
      wCommonDen * (scale - hsTotal) * epsDen

theorem bulk_05065_contraction : Bulk5065Certificate where
  room := by decide +kernel
  frontRows := by decide +kernel
  pairSumRow := by decide +kernel
  rungRows := by decide +kernel
  rootRows := by decide +kernel
  massSubcritical := by decide +kernel
  weightWindow := by decide +kernel
  finiteBudgetOK := finiteBudget
  strictContraction := by decide +kernel

theorem agy_bulk_5065_cert : Bulk5065Certificate := bulk_05065_contraction

end StrongEdge.AgyBulk5065

#print axioms StrongEdge.AgyBulk5065.bulk_05065_contraction
"""
    out_lean.write_text(lean_src)


def main():
    print("=" * 78)
    print("SECTION 2 EXACT RATIONAL AUDIT & NEW STRONG-COUPLING CERTIFICATES")
    print("=" * 78)

    print("\n[1/4] Auditing Carbon-5 (`gap-band-carbon.md`, Row 1885) in exact rationals...")
    c5_q8 = certify_finite_square_exact(8, Fr(12, 25), Fr(1745, 1000), carbon5_mode=True)
    print(
        f"  [PASS] Carbon-5 Q_8x8 at beta={c5_q8['beta']} (0.480): "
        f"q_max = {c5_q8['q_max_float']:.8f} < 1"
    )
    c5_bulk = certify_bulk_exact(Fr(5041, 10000), P_full=2048, K_near=38, N_exp=40, carbon5_mode=True)
    print(
        f"  [PASS] Carbon-5 Bulk at beta={c5_bulk['beta']} (0.5041): "
        f"q_upper = {c5_bulk['q_upper_float']:.8f} < 1"
    )

    print("\n[2/4] Certifying `gap-crux-agy` Q_4x4 (all periods >= 6, both center twists)...")
    agy_q4 = certify_finite_square_exact(4, Fr(923, 2000), Fr(309, 200), carbon5_mode=False)
    print(
        f"  [PASS] Agy Q_4x4 at beta={agy_q4['beta']} ({agy_q4['beta_float']:.4f}): "
        f"q_max = {agy_q4['q_max_float']:.8f} < 1 (margin {agy_q4['margin_float']:.6f})"
    )

    print("\n[3/4] Certifying `gap-crux-agy` Q_8x8 (all periods >= 10, both center twists)...")
    agy_q8_4835 = certify_finite_square_exact(8, Fr(967, 2000), Fr(43, 25), carbon5_mode=False)
    print(
        f"  [PASS] Agy Q_8x8 at beta={agy_q8_4835['beta']} ({agy_q8_4835['beta_float']:.4f}): "
        f"q_max = {agy_q8_4835['q_max_float']:.8f} < 1 (margin {agy_q8_4835['margin_float']:.6f})"
    )
    agy_q8_4838 = certify_finite_square_exact(8, Fr(2419, 5000), Fr(43, 25), carbon5_mode=False)
    print(
        f"  [PASS] Agy Q_8x8 at beta={agy_q8_4838['beta']} ({agy_q8_4838['beta_float']:.4f}): "
        f"q_max = {agy_q8_4838['q_max_float']:.8f} < 1 (margin {agy_q8_4838['margin_float']:.6f})"
    )

    print("\n[4/4] Certifying `gap-crux-agy` Bulk 2L-Square at beta = 1013/2000 = 0.5065...")
    agy_bulk_5065 = certify_bulk_exact(
        Fr(1013, 2000), P_full=2049, K_near=45, N_exp=40, carbon5_mode=False
    )
    print(
        f"  [PASS] Agy Bulk at beta={agy_bulk_5065['beta']} ({agy_bulk_5065['beta_float']:.4f}): "
        f"q_circ = {agy_bulk_5065['q_circ_float']:.8f}, "
        f"q_upper = {agy_bulk_5065['q_upper_float']:.8f} < 1 (margin {agy_bulk_5065['margin_float']:.6f})"
    )

    out_lean = OUT_DIR / "StrongEdgeAgy.lean"
    emit_lean_bulk_certificate(agy_bulk_5065, out_lean)
    print(f"  [EMIT] Wrote standalone Lean 4.36 certificate to {out_lean}")

    summary = {
        "status": "ALL_SECTION_2_EXACT_CERTIFICATES_PASSED",
        "carbon5_audit_Q8x8_480": c5_q8,
        "carbon5_audit_Bulk_5041": {
            k: v for k, v in c5_bulk.items() if k not in ("profiles", "s2_table")
        },
        "agy_Q4x4_4615": agy_q4,
        "agy_Q8x8_4835": agy_q8_4835,
        "agy_Q8x8_4838": agy_q8_4838,
        "agy_Bulk_5065": agy_bulk_5065,
    }
    out_json = OUT_DIR / "strong_edge_certificates_agy.json"
    out_json.write_text(json.dumps(summary, indent=2))
    print(f"  [SAVE] Saved exact rational certificates to {out_json}")
    print("\nALL SECTION 2 EXACT RATIONAL CHECKS PASSED.")


if __name__ == "__main__":
    main()
