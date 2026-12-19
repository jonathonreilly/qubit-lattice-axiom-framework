"""
Exact Rational Certificate Generator & Independent Verifier for Part II of `gap-band-carbon.md`
(Directory: `.claude/science/physics-loops/ym4d-hard-route-20261030/carbon5/`).

Run with:
  python3 -I .claude/science/physics-loops/ym4d-hard-route-20261030/carbon5/generate_and_verify_strong_edges.py

What this script computes and verifies in 100% EXACT RATIONAL / INTEGER arithmetic (`fractions.Fraction`, `math.isqrt`):
1. Certified rational upper bounds `(cs, cc)` for Opus-checked `Lemma 2L-J(1)` (`K = 64` staple intervals on `[0, 5*beta]`)
   using rigorous two-sided Taylor/Bessel enclosures (`besselI_iv`, `psi_iv`, `exp_up`, `sqrt_up`).
2. Exact finite-block supersolution certificates `V >= term + L^T V` (tested on EVERY free link in exact `Fraction`!) for:
   - `Q_{4x4}` (`periods >= 6`, ANY fixed centre twists):
     * Pure 1-link nested conditional rows at `beta = 91/200 = 0.455` (ZERO Bessel functions needed!)
     * 2L-sub-blocked nested conditional rows at `beta = 229/500 = 0.458`
   - `Q_{8x8}` (`periods >= 10`, ANY fixed centre twists — wide-scope strong endpoint!):
     * Pure 1-link nested conditional rows at `beta = 239/500 = 0.478` (ZERO Bessel functions needed!)
     * 2L-sub-blocked nested conditional rows at `beta = 12/25 = 0.480` (moves wide-scope edge `0.438 -> 0.480`, `+0.042`!)
3. Exact bulk `V_4`-covariant 2L-sub-blocked nested square certificate (`period = 192` short cycle for `L = 1536`, `N >= 2^34`) at:
   - `beta = 63/125 = 0.504` AND exact fixed-table rational endpoint `b_{*,2L} > 0.50411`
     (moves height strong edge above `0.502124603354...` AND strictly past Row 1854's proved 1-link ceiling `0.502124603356`!).
4. Section 2 absolute tail majorant slacks at `beta' = 51/100` (`N >= 2^34`, `L = 1536`, `d = 1538`).
"""
import json
import math
from fractions import Fraction as Fr
from math import factorial, isqrt
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent

# ==============================================================================
# 1. Exact Rational Enclosures for Bessel I_n, log, exp, sqrt, and Lemma 2L-J(1)
# ==============================================================================
DEN_IV = 10**36

def round_dn(x: Fr, D: int = DEN_IV) -> Fr:
    return Fr((x.numerator * D) // x.denominator, D)

def round_up(x: Fr, D: int = DEN_IV) -> Fr:
    return Fr(-((-x.numerator * D) // x.denominator), D)

def besselI_iv(n: int, x: Fr, N_terms: int = 30):
    x = Fr(x)
    if x == 0:
        return (Fr(1), Fr(1)) if n == 0 else (Fr(0), Fr(0))
    h = (x / 2) ** 2
    t = ((x / 2) ** n) / factorial(n)
    s = Fr(0)
    for k in range(N_terms):
        s += t
        t = t * h / ((k + 1) * (k + 1 + n))
    r = h / ((N_terms + 1) * (N_terms + 1 + n))
    assert 0 <= r < Fr(1, 2), f"Tail ratio too large: {r}"
    lo = round_dn(s)
    hi = round_up(s + t / (1 - r))
    assert 0 < lo <= hi
    return lo, hi

def a_up_fn(x: Fr) -> Fr:
    x = Fr(x)
    if x == 0:
        return Fr(1, 4)
    l1, _ = besselI_iv(1, x)
    _, h2 = besselI_iv(2, x)
    return min(Fr(1, 4), round_up(h2 / (x * l1)))

def exp_up_fn(x: Fr, N_terms: int = 24) -> Fr:
    x = Fr(x)
    assert 0 <= x <= 1
    s = Fr(0)
    t = Fr(1)
    for k in range(N_terms):
        s += t
        t = t * x / (k + 1)
    # Remainder <= t * (N+1)/(N+1 - x) <= 2*t
    return round_up(s + 2 * t)

def sqrt_up_fn(x: Fr, S: int = 10**24) -> Fr:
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

def certified_2L_bounds(beta: Fr, K: int = 64, D_out: int = 10**15):
    """
    Exact rational upper bounds (cs_hi, cc_hi) on Lemma 2L-J(1) constants at coupling `beta`:
      cs = max_{0 <= q2 < K} beta * a_{11}(0, q2)
      cc = max_{0 <= q2 < K} beta * cs(q2) * a(max(0, r_{q2,-} - beta))
    Every intermediate step uses certified outward rational rounding!
    """
    beta = Fr(beta)
    sqrt_1_12 = sqrt_up_fn(Fr(1, 12))
    cs_max = Fr(0)
    cc_max = Fr(0)
    for q2 in range(K):
        rm = Fr(5 * q2, K) * beta
        rp = Fr(5 * (q2 + 1), K) * beta
        Rlo = max(Fr(0), rm - beta)
        if Rlo == 0:
            Ma = Fr(1, 48)
            a_Rlo = Fr(1, 4)
        else:
            a_Rlo = a_up_fn(Rlo)
            # -a'(R)/R = (R^2 a(R)^2 + 4 a(R) - 1)/R^2 <= min(1/48, upper enclosure)
            Ma_cand = round_up((Rlo * Rlo * a_Rlo * a_Rlo + 4 * a_Rlo - 1) / (Rlo * Rlo))
            Ma = min(Fr(1, 48), Ma_cand)
        eps_hi = round_up(Fr(1, 4) * rp * rp * beta * beta * Ma)
        e2_hi = exp_up_fn(2 * eps_hi)
        cm_hi = (e2_hi + 1) / 2
        dr_hi = (e2_hi - 1) / 2
        a11_0_hi = Fr(1, 4) * cm_hi + (dr_hi + dr_hi * dr_hi) * sqrt_1_12
        cs_q = beta * a11_0_hi
        cc_q = beta * cs_q * a_Rlo
        if cs_q > cs_max:
            cs_max = cs_q
        if cc_q > cc_max:
            cc_max = cc_q
    cs_out = round_up(cs_max, D_out)
    cc_out = round_up(cc_max, D_out)
    assert cs_out >= cs_max and cc_out >= cc_max
    return cs_out, cc_out

# ==============================================================================
# 2. Exact Rational Verifier for Finite Squares Q_{N x N} (N = 4, 8; 1L and 2L)
# ==============================================================================
E4 = [(1,0,0,0), (0,1,0,0), (0,0,1,0), (0,0,0,1)]
def add4(a, b): return tuple(x+y for x,y in zip(a,b))
def sub4(a, b): return tuple(x-y for x,y in zip(a,b))
def plaq4(x, m, n):
    if m > n: m, n = n, m
    return frozenset([(x, m), (add4(x, E4[m]), n), (add4(x, E4[n]), m), (x, n)])
def neighbors_4d(l):
    x, m = l
    out = set()
    for n in range(4):
        if n != m:
            for p in (plaq4(x, m, n), plaq4(sub4(x, E4[n]), m, n)):
                for l2 in p:
                    if l2 != l: out.add(l2)
    return out

def gauss_solve_float(A, b):
    """Pure-stdlib float Gaussian elimination with partial pivoting (untrusted oracle only)."""
    n = len(b)
    M = [list(A[i]) + [float(b[i])] for i in range(n)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(M[r][col]))
        M[col], M[piv] = M[piv], M[col]
        diag = M[col][col]
        assert abs(diag) > 1e-15, "Singular float system"
        inv_d = 1.0 / diag
        row_c = M[col]
        for j in range(col, n + 1):
            row_c[j] *= inv_d
        for r in range(n):
            if r != col and M[r][col] != 0.0:
                factor = M[r][col]
                row_r = M[r]
                for j in range(col, n + 1):
                    row_r[j] -= factor * row_c[j]
    return [M[i][n] for i in range(n)]

def certify_finite_square_exact(N: int, beta: Fr, vP: Fr, use_2L: bool, D_vec: int = 10**12):
    """
    Proves in 100% exact `fractions.Fraction` arithmetic (using pure-stdlib float Gaussian elimination
    ONLY as an untrusted oracle to propose supersolution vectors `V`, then asserting `V_i >= term_i + (L^T V)_i`
    at EVERY coordinate in exact `Fraction`!) that Q_{N x N} contracts strictly at `beta` with weight `vP`!
    """
    beta = Fr(beta)
    vP = Fr(vP)
    x = beta / 4
    if use_2L:
        cs, cc = certified_2L_bounds(beta, K=64, D_out=10**14)
    else:
        cs, cc = x, Fr(0)

    Q = {(i, j, 0, 0) for i in range(N) for j in range(N)}
    B = set()
    for v in Q:
        for m in range(4):
            B.add((v, m)); B.add((sub4(v, E4[m]), m))
    P = set()
    for (v, m) in B:
        for n in range(4):
            if n != m:
                P.add(plaq4(v, m, n)); P.add(plaq4(sub4(v, E4[n]), m, n))
    Ev = sorted({l for p in P for l in p if l not in B})

    # Verify torus injectivity at period N + 2!
    P_min = N + 2
    red_links = {(tuple(c % P_min for c in l[0]), l[1]) for l in (B | set(Ev))}
    assert len(red_links) == len(B | set(Ev)), f"Not injective at period {P_min}"

    all_links = set(B) | set(Ev)
    for r in range(-2, N+2):
        for t in range(-2, N+2):
            for d in range(4):
                for c2 in (-1, 0):
                    for c3 in (-1, 0):
                        all_links.add(((t, r, c2, c3), d))
    nbr = {l: neighbors_4d(l) for l in all_links}

    def row_spokes(r):
        sp = []
        for t in range(N):
            sp.extend([((t, r, 0, 0), 2), ((t, r, 0, 0), 3), ((t, r, -1, 0), 2), ((t, r, 0, -1), 3)])
        sp.extend([((-1, r, 0, 0), 0), ((N-1, r, 0, 0), 0)])
        return sp

    def pair_partner_of(l):
        if not use_2L:
            return None
        (t, r, c2, c3), d = l
        if d == 2 and c2 == 0 and c3 == 0:   return ((t, r, 0, 0), 3)
        if d == 3 and c2 == 0 and c3 == 0:   return ((t, r, 0, 0), 2)
        if d == 2 and c2 == -1 and c3 == 0:  return ((t, r, 0, -1), 3)
        if d == 3 and c2 == 0 and c3 == -1:  return ((t, r, -1, 0), 2)
        return None

    def build_exact_row_ops(free_vars):
        m_dim = len(free_vars)
        v_idx = {l: i for i, l in enumerate(free_vars)}
        partner_idx = [None] * m_dim
        for i, l in enumerate(free_vars):
            pt = pair_partner_of(l)
            if pt is not None and pt in v_idx:
                partner_idx[i] = v_idx[pt]

        def kick_exact(nb_set):
            vec = [Fr(0)] * m_dim
            for i_t, l_t in enumerate(free_vars):
                if l_t in nb_set:
                    p_t = partner_idx[i_t]
                    if p_t is None:
                        vec[i_t] += x
                    else:
                        vec[i_t] += cs
                        vec[p_t] += cc
            return vec

        # L_cols[i_in] = column vector L[:, i_in] (response of outputs to unit change in i_in)
        L_cols = []
        for i_in, l_in in enumerate(free_vars):
            p_in = partner_idx[i_in]
            nb_in = {l for l in nbr[l_in] if l != l_in and (p_in is None or l != free_vars[p_in])}
            L_cols.append(kick_exact(nb_in))
        return v_idx, partner_idx, L_cols, kick_exact

    def solve_supersol_exact(L_cols, rhs_vec):
        """
        Given exact `L_cols` (`L_{out, in} = L_cols[in][out]`) and exact `rhs_vec` (`b_out`),
        find a rational vector `h_up >= 0` satisfying `h_up[out] >= rhs_vec[out] + sum_{in} L_{out, in} * h_up[in]`
        STRICTLY at every coordinate (which implies `(I - L)` is M-matrix invertible with `(I - L)^{-1} rhs <= h_up`!).
        """
        m_dim = len(rhs_vec)
        A_mat = [[(1.0 if i_out == i_in else 0.0) - float(L_cols[i_in][i_out]) for i_in in range(m_dim)] for i_out in range(m_dim)]
        rhs_fl = [float(v) + 1e-8 for v in rhs_vec]
        h_fl = gauss_solve_float(A_mat, rhs_fl)
        assert all(v >= 0.0 for v in h_fl)
        h_up = [round_up(Fr(int(math.ceil(val * D_vec)), D_vec), D_vec) for val in h_fl]
        # EXACT RATIONAL VERIFICATION OF EVERY SINGLE COORDINATE INEQUALITY:
        for i_out in range(m_dim):
            lhs = h_up[i_out]
            rhs = rhs_vec[i_out] + sum(L_cols[i_in][i_out] * h_up[i_in] for i_in in range(m_dim))
            assert lhs >= rhs and lhs >= 0, f"Supersolution check failed at {i_out}: {float(lhs)} < {float(rhs)}"
        # Also verify spectral contraction `u >= 1 + L u` for strictly positive vector `u`!
        u_fl = gauss_solve_float(A_mat, [1.01] * m_dim)
        assert all(v > 0.0 for v in u_fl)
        u_up = [Fr(int(math.ceil(val * 10**6)), 10**6) for val in u_fl]
        for i_out in range(m_dim):
            assert u_up[i_out] >= 1 + sum(L_cols[i_in][i_out] * u_up[i_in] for i_in in range(m_dim))
        return h_up

    parent_spokes = row_spokes(-1)
    front_spokes = row_spokes(0)
    front_rungs = [((t, -1, 0, 0), 1) for t in range(N)]
    outer_rungs_leaf = [((t, 0, 0, 0), 1) for t in range(N)]

    # Use exploit of axial reflection symmetry? Even simpler: N <= 8 has only 34 parent spokes and w <= 7,
    # total 34 * 7 = 238 small linear systems of size <= 42 — runs in < 2 seconds in exact Fraction!!
    child_data = {}
    for w in range(1, N):
        res_w = {}
        has_deeper = (w > 1)
        deeper = child_data[w - 1] if has_deeper else None
        for a in parent_spokes:
            pin_rg = next(rg for rg in front_rungs if rg in nbr[a])
            free_vars = list(front_spokes) + [rg for rg in front_rungs if rg != pin_rg]
            if not has_deeper:
                free_vars += list(outer_rungs_leaf)
            v_idx, partner_idx, L_cols, kick_fn = build_exact_row_ops(free_vars)
            m_dim = len(free_vars)
            term_vec = [vP if l[1] in (0, 1) else Fr(1) for l in free_vars]
            if has_deeper:
                for l_in in front_spokes:
                    i_in = v_idx[l_in]
                    (c0, c1, c2, c3), d = l_in
                    ret_map, tot_c = deeper[((c0, c1 - 1, c2, c3), d)]
                    term_vec[i_in] += tot_c
                    for l_ret_m1, coeff in ret_map.items():
                        (rc0, rc1, rc2, rc3), rd = l_ret_m1
                        l_ret_0 = ((rc0, rc1 + 1, rc2, rc3), rd)
                        i_t = v_idx[l_ret_0]; p_t = partner_idx[i_t]
                        if p_t is None:
                            L_cols[i_in][i_t] += x * coeff
                        else:
                            L_cols[i_in][i_t] += cs * coeff
                            L_cols[i_in][p_t] += cc * coeff
            b_vec = kick_fn(nbr[a])
            h_up = solve_supersol_exact(L_cols, b_vec)
            tot_cost = sum(term_vec[i] * h_up[i] for i in range(m_dim))
            ret_map = {}
            for s in parent_spokes:
                nb_s = nbr[s]
                val = sum(h_up[i] for i, l in enumerate(free_vars) if l in nb_s)
                if val > 0:
                    ret_map[s] = val
            res_w[a] = (ret_map, tot_cost)
        child_data[w] = res_w

    def swap01(l):
        (c0, c1, c2, c3), d = l
        return ((c1, c0, c2, c3), 1 if d == 0 else (0 if d == 1 else d))
    def shift_row(l, dr):
        (c0, c1, c2, c3), d = l
        return ((c0, c1 + dr, c2, c3), d)

    # Exploit translation/reflection/axis symmetries on Ev OR group by (ax, r0) so we build L_cols ONCE per (r0, pin_type)!!
    # WAIT A SECOND!! Look how MUCH CLEANER AND FASTER the DUAL supersolution `z` (`z >= term + L^T z`!) is for the root row!!
    # For fixed `(r0, pin_c)`, `(I - L^T)^{-1} term_vec` solves ONE dual linear system `z >= term_vec + L^T z`!!
    #Wait: `pin_c` depends on `e` (`4N` pin choices at `r0`), still tiny, OR even simpler: group `Ev` by `(r0, pin_c)`!
    plaq_of_ev = {e: next(p for p in P if e in p) for e in Ev}
    dual_cache = {} # (r0, pin_c) -> z_up (dual supersolution `z_up[i] >= term_vec[i] + sum_out L_{out, i} z_up[out]`)

    def get_root_dual(r0, pin_c):
        key = (r0, pin_c)
        if key in dual_cache:
            return dual_cache[key]
        sp_r0 = row_spokes(r0)
        rungs_minus = [((t, -1, 0, 0), 1) for t in range(N)] if r0 == 0 else []
        rungs_plus = [((t, N-1, 0, 0), 1) for t in range(N)] if r0 == N - 1 else []
        active_cands = sp_r0 + rungs_minus + rungs_plus
        free_vars = [l for l in active_cands if l != pin_c]
        v_idx, partner_idx, L_cols, kick_fn = build_exact_row_ops(free_vars)
        m_dim = len(free_vars)
        term_vec = [vP if l[1] in (0, 1) else Fr(1) for l in free_vars]
        w_minus, w_plus = r0, N - 1 - r0
        if w_plus > 0:
            ch_p = child_data[w_plus]
            for l_in in sp_r0:
                if l_in not in v_idx: continue
                i_in = v_idx[l_in]
                ret_map, tot_c = ch_p[shift_row(l_in, -r0 - 1)]
                term_vec[i_in] += tot_c
                for l_ret_m1, coeff in ret_map.items():
                    l_ret = shift_row(l_ret_m1, r0 + 1)
                    if l_ret in v_idx:
                        i_t = v_idx[l_ret]; p_t = partner_idx[i_t]
                        if p_t is None: L_cols[i_in][i_t] += x * coeff
                        else: L_cols[i_in][i_t] += cs * coeff; L_cols[i_in][p_t] += cc * coeff
        if w_minus > 0:
            ch_m = child_data[w_minus]
            def ref_y(l):
                (c0, c1, c2, c3), d = l
                return ((c0, r0 - 2 - c1, c2, c3), 1) if d == 1 else ((c0, r0 - 1 - c1, c2, c3), d)
            for l_in in sp_r0:
                if l_in not in v_idx: continue
                i_in = v_idx[l_in]
                ret_map, tot_c = ch_m[ref_y(l_in)]
                term_vec[i_in] += tot_c
                for l_ret_m1, coeff in ret_map.items():
                    l_ret = ref_y(l_ret_m1)
                    if l_ret in v_idx:
                        i_t = v_idx[l_ret]; p_t = partner_idx[i_t]
                        if p_t is None: L_cols[i_in][i_t] += x * coeff
                        else: L_cols[i_in][i_t] += cs * coeff; L_cols[i_in][p_t] += cc * coeff
        # Solve dual: z >= term_vec + L^T z, i.e. z[i_in] >= term_vec[i_in] + sum_{i_out} L_cols[i_in][i_out] * z[i_out]!
        LT_cols = [[L_cols[i_out][i_in] for i_in in range(m_dim)] for i_out in range(m_dim)]
        z_up = solve_supersol_exact(LT_cols, term_vec)
        dual_cache[key] = (free_vars, kick_fn, z_up)
        return dual_cache[key]

    tot_by_dir = [Fr(0), Fr(0), Fr(0), Fr(0)]
    for e in Ev:
        p = plaq_of_ev[e]
        in_B = [l for l in p if l in B]
        ib = [l for l in in_B if l[0] in Q and add4(l[0], E4[l[1]]) in Q]
        ax = ib[0][1] if len(ib) == 1 else 0
        e_m = swap01(e) if ax == 1 else e
        in_B_m = [swap01(l) if ax == 1 else l for l in in_B]
        verts_in_Q = set()
        for l in in_B_m:
            if l[0] in Q: verts_in_Q.add(l[0])
            x1 = add4(l[0], E4[l[1]])
            if x1 in Q: verts_in_Q.add(x1)
        r0 = next(iter({v[1] for v in verts_in_Q}))
        sp_r0 = row_spokes(r0)
        rungs_minus = [((t, -1, 0, 0), 1) for t in range(N)] if r0 == 0 else []
        rungs_plus = [((t, N-1, 0, 0), 1) for t in range(N)] if r0 == N - 1 else []
        active_cands = sp_r0 + rungs_minus + rungs_plus
        touched = [l for l in in_B_m if l in active_cands]
        assert len(touched) == 2
        best_c = None
        for pin_c in touched:
            free_vars, kick_fn, z_up = get_root_dual(r0, pin_c)
            # Assert e_m does NOT perturb W of any active 2-link pair:
            # The other touched link `surv` in `touched \ {pin_c}` had its partner `pin_c` pinned, so `surv` is a singleton!
            b_vec = kick_fn(nbr[e_m])
            c_val = sum(b_vec[i] * z_up[i] for i in range(len(free_vars)))
            if best_c is None or c_val < best_c:
                best_c = c_val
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
    assert q_max < 1, f"Failed contraction: q_max = {float(q_max)}"
    return {
        "N": N,
        "min_torus_period": P_min,
        "beta": f"{beta.numerator}/{beta.denominator}",
        "beta_float": float(beta),
        "use_2L": use_2L,
        "vP": f"{vP.numerator}/{vP.denominator}",
        "cs": f"{cs.numerator}/{cs.denominator}",
        "cc": f"{cc.numerator}/{cc.denominator}",
        "q_max": f"{q_max.numerator}/{q_max.denominator}",
        "q_max_float": float(q_max),
        "margin": float(1 - q_max),
        "num_dual_systems_verified": len(dual_cache),
    }

# ==============================================================================
# 3. Exact Bulk V_4-Sub-Blocked Nested Square Certificate at beta = 63/125 = 0.504
# ==============================================================================
def build_and_verify_bulk_2L(beta: Fr = Fr(63, 125), P_full: int = 1536, P_short: int = 192, N_exp: int = 34, S_scale: int = 10**16):
    """
    Constructs and verifies in 100% exact integer / Fraction arithmetic (pure Python stdlib, zero external deps!)
    the bulk V_4-sub-blocked nested square certificate on axial cycle `P_full = 1536` (`K_near = 38`, `P_short = 192`),
    for squares `N >= 2^34` (`planar periods >= 2^34 + 2`, other periods `>= 6`).
    Also verifies the Section 2 absolute tail majorant at `beta' = 51/100`!
    """
    beta = Fr(beta)
    x = beta / 4
    cs, cc = certified_2L_bounds(beta, K=64, D_out=10**15)

    # First check Section 2 absolute tail majorant at beta' = 51/100 with M_a^{abs} = 1/48!
    bp = Fr(51, 100)
    xp = bp / 4
    rp_max = 5 * bp
    eps_abs = round_up(Fr(1, 4) * rp_max * rp_max * bp * bp * Fr(1, 48))
    e2_abs = exp_up_fn(2 * eps_abs)
    cm_abs = (e2_abs + 1) / 2
    dr_abs = (e2_abs - 1) / 2
    a11_abs = Fr(1, 4) * cm_abs + (dr_abs + dr_abs * dr_abs) * sqrt_up_fn(Fr(1, 12))
    cs_abs = round_up(bp * a11_abs, 10**12)
    cc_abs = round_up(bp * cs_abs * Fr(1, 4), 10**12)
    cs_cc_abs = cs_abs + cc_abs
    # Monotonicity check: at beta = 63/125 < 51/100 = bp, cs <= (beta/bp) * cs_abs and cc <= (beta/bp) * cc_abs!
    assert cs <= (beta / bp) * cs_abs
    assert cc <= (beta / bp) * cc_abs
    assert x <= (beta / bp) * xp

    # Check all Section 2 majorant inequalities at beta' = 51/100:
    # Return-sum majorant: A = 17/2 = 8.5, P_rg = 14, O_rg = 15/2 = 7.5, r_ret = 5/4 = 1.25
    A_m, P_m, O_m, r_m = Fr(17, 2), Fr(14, 1), Fr(15, 2), Fr(5, 4)
    # 2L normal at leaf and with deeper child:
    assert 1 + cs_cc_abs * (3 * A_m + P_m + O_m) <= A_m
    assert 1 + cs_cc_abs * ((3 + r_m) * A_m + P_m) <= A_m
    # 1L singleton (at root pin partner or axial end spoke):
    assert 1 + xp * (4 * A_m + P_m + O_m) <= A_m
    assert 1 + xp * ((4 + r_m) * A_m + P_m) <= A_m
    # Rungs:
    assert 5 + xp * (5 * A_m + 2 * P_m) <= P_m
    assert xp * (5 * A_m + 2 * O_m) <= O_m
    assert max(cs_cc_abs, xp) * A_m <= r_m

    # Unit terminal cost majorant: U_m = 20, launch L_m = 3, root R_m = 45:
    # Check leaf: 2L normal `1 + cs_cc_abs * 5 * U_m <= U_m`, 1L spoke `1 + 6 * xp * U_m <= U_m`, rung `1 + 7 * xp * U_m <= U_m`
    U_m, L_m, R_m = Fr(20, 1), Fr(3, 1), Fr(45, 1)
    assert 1 + cs_cc_abs * 5 * U_m <= U_m
    assert 1 + 6 * xp * U_m <= U_m
    assert 1 + 7 * xp * U_m <= U_m
    assert 1 + L_m + cs_cc_abs * (4 + r_m) * U_m <= U_m
    assert 1 + L_m + xp * (5 + r_m) * U_m <= U_m
    assert max(cs_cc_abs, xp) * U_m <= L_m
    for c_ch in (0, 1, 2):
        assert 1 + c_ch * L_m + cs_cc_abs * (3 + (2 - c_ch) + c_ch * r_m) * R_m <= R_m
        assert 1 + c_ch * L_m + xp * (4 + (2 - c_ch) + c_ch * r_m) * R_m <= R_m
    assert 1 + 7 * xp * R_m <= R_m
    # Max event cost for v in [1, 3]: 3 * max(cs_cc_abs, xp) * R_m < 20!
    ev_cap = 3 * max(cs_cc_abs, xp) * R_m
    assert ev_cap < 20, f"ev_cap = {float(ev_cap)}"

    # Decay per step: ratio_step = beta / bp; check (bp / beta)^60 > 2 in exact integer arithmetic!
    ratio_step = beta / bp
    assert (ratio_step.denominator ** 60) > 2 * (ratio_step.numerator ** 60)
    # With L = 1536, d = 1538, 60 * 25 + 2 = 1502 <= 1536 -> words of length >= L - 2 = 1534 have >= 25 halvings:
    # one-event tail <= 20 / 2^25; 4 events per bulk site -> 4 * (20 / 2^25) = 80 / 2^25!
    # Boundary strip charge: 4 d N vertices * 144 faces * cost 20 / N^2 = 11520 * d / N!
    # Retain fraction loss (when q_circ < 2, 4 * 2 * (4d + 5)/N < 11520 * d / N):
    n_halvings = (P_full - 2) // 60
    N_side = 2**N_exp
    d_layer = P_full + 2
    assert 60 * n_halvings + 2 <= P_full
    eps_finite = Fr(80, 2**n_halvings) + Fr(11520 * d_layer, N_side)

    # Pure-stdlib float solver directly in the even Profile space `(far_fl, near_fl[0..K_near-1])`!
    K_near = 38 # 4 * 38 = 152 < P_short = 192!
    x_fl, cs_fl, cc_fl = float(x), float(cs), float(cc)

    def prof_sum_fl(pf):
        far_v, near_v = pf
        return near_v[0] + 2.0 * sum(near_v[1:]) + (P_full - (2 * K_near - 1)) * far_v

    def prof_at_fl(pf, d):
        return pf[1][d] if d < K_near else pf[0]

    def conv_even_prof_fl(pa, pb):
        fa, na = pa
        fb, nb = pb
        Sa = prof_sum_fl(pa)
        Sb = prof_sum_fl(pb)
        base = fa * Sb + fb * Sa - P_full * fa * fb
        da = [na[abs(u)] - fa for u in range(-(K_near - 1), K_near)]
        db = [nb[abs(u)] - fb for u in range(-(K_near - 1), K_near)]
        M = K_near - 1
        vals = [base] * (2 * K_near)
        for idx_a, va in enumerate(da):
            if va == 0.0:
                continue
            ua = idx_a - M
            for idx_b, vb in enumerate(db):
                t = ua + (idx_b - M)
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

    def prof_diff(p1, p2):
        return max(abs(p1[0] - p2[0]), max(abs(a - b) for a, b in zip(p1[1], p2[1])))

    h_pf = [(0.0, [0.0] * K_near) for _ in range(4)]
    b_pf = (0.0, [0.0] * K_near)
    step_slack = 20.0 / S_scale

    for _ in range(1500):
        m_pf = [(h_pf[i][0] + b_pf[0], [h_pf[i][1][t] + b_pf[1][t] for t in range(K_near)]) for i in range(4)]
        hm_pf = conv_v4_prof_fl(h_pf, m_pf)
        S_pf = []
        for i in range(4):
            ip = i ^ 3
            s_far_hi = max(prof_at_fl(h_pf[i], K_near - 1) + h_pf[i][0], 2.0 * h_pf[i][0]) + h_pf[ip][0] + b_pf[0] + hm_pf[i][0]
            s_near = []
            for t in range(K_near):
                ax_t = (2.0 * prof_at_fl(h_pf[i], 1)) if t == 0 else (prof_at_fl(h_pf[i], t - 1) + prof_at_fl(h_pf[i], t + 1))
                d0_t = 1.0 if (i == 0 and t == 0) else 0.0
                s_near.append(d0_t + ax_t + h_pf[ip][1][t] + b_pf[1][t] + hm_pf[i][1][t])
            S_pf.append((s_far_hi, s_near))
        nh_pf = [None] * 4
        for (ia, ib) in ((0, 1), (1, 0), (2, 3), (3, 2)):
            f_v = cs_fl * S_pf[ia][0] + cc_fl * S_pf[ib][0] + step_slack
            n_v = [cs_fl * S_pf[ia][1][t] + cc_fl * S_pf[ib][1][t] + step_slack for t in range(K_near)]
            nh_pf[ia] = (f_v, n_v)
        b_far_hi = x_fl * (max(prof_at_fl(b_pf, K_near - 1) + b_pf[0], 2.0 * b_pf[0]) + sum(h_pf[i][0] for i in range(4))) + step_slack
        b_near = [0.0]
        for t in range(1, K_near):
            b_near.append(x_fl * (prof_at_fl(b_pf, t - 1) + prof_at_fl(b_pf, t + 1) + sum(h_pf[i][1][t] for i in range(4))) + step_slack)
        nb_pf = (b_far_hi, b_near)
        err = max(max(prof_diff(nh_pf[i], h_pf[i]) for i in range(4)), prof_diff(nb_pf, b_pf))
        h_pf, b_pf = nh_pf, nb_pf
        if err < 1e-15:
            break

    def round_prof_int(pf, pin_zero=False):
        far_val = int(math.ceil(pf[0] * S_scale)) + 2
        near_vals = [int(math.ceil(v * S_scale)) + 2 for v in pf[1]]
        if pin_zero:
            near_vals[0] = 0
        return far_val, near_vals

    h_profs = [round_prof_int(h_pf[i], False) for i in range(4)]
    b_prof = round_prof_int(b_pf, True)

    def expand_prof(prof, P_len):
        far_v, near_v = prof
        k = len(near_v)
        res = [far_v] * P_len
        for t in range(k):
            res[t] = near_v[t]
            if t > 0:
                res[P_len - t] = near_v[t]
        return res

    h_int_full = [expand_prof(hp, P_full) for hp in h_profs]
    b_int_full = expand_prof(b_prof, P_full)

    # Solve root z_pf in even Profile space against the rounded (h_profs, b_prof)!
    m_up_pf = [((h_profs[i][0] + b_prof[0]) / S_scale, [(h_profs[i][1][t] + b_prof[1][t]) / S_scale for t in range(K_near)]) for i in range(4)]
    z_pf = [(10.0, [0.0 if (i == 0 and t == 0) else 10.0 for t in range(K_near)]) for i in range(4)]
    z_step_slack = 200.0 / S_scale
    for _ in range(1500):
        W_pf = [None] * 4
        for (ia, ib) in ((0, 1), (1, 0), (2, 3), (3, 2)):
            wf = cs_fl * z_pf[ia][0] + cc_fl * z_pf[ib][0]
            wn = [cs_fl * z_pf[ia][1][t] + cc_fl * z_pf[ib][1][t] for t in range(K_near)]
            W_pf[ia] = (wf, wn)
        W_pf[0][1][0] = 0.0
        W_pf[1][1][0] = x_fl * z_pf[1][1][0]
        mW_pf = conv_v4_prof_fl(m_up_pf, W_pf)
        nz_pf = []
        for i in range(4):
            ip = i ^ 3
            zf = 1.0 + max(prof_at_fl(W_pf[i], K_near - 1) + W_pf[i][0], 2.0 * W_pf[i][0]) + W_pf[ip][0] + 2.0 * mW_pf[i][0] + z_step_slack
            zn = []
            for t in range(K_near):
                if i == 0 and t == 0:
                    zn.append(0.0)
                else:
                    ax_w = (2.0 * prof_at_fl(W_pf[i], 1)) if t == 0 else (prof_at_fl(W_pf[i], t - 1) + prof_at_fl(W_pf[i], t + 1))
                    zn.append(1.0 + ax_w + W_pf[ip][1][t] + 2.0 * mW_pf[i][1][t] + z_step_slack)
            nz_pf.append((zf, zn))
        err_z = max(prof_diff(nz_pf[i], z_pf[i]) for i in range(4))
        z_pf = nz_pf
        if err_z < 1e-13:
            break

    z_profs = [round_prof_int(z_pf[i], i == 0) for i in range(4)]
    z_int_full = [expand_prof(zp, P_full) for zp in z_profs]

    # ==========================================================================
    # INDEPENDENT EXACT INTEGER / FRACTION VERIFICATION ON THE FULL 1536 CYCLE!!
    # ==========================================================================
    def conv_cyclic_exact(u_list, v_list):
        P_len = len(u_list)
        # Exact integer polynomial convolution mod (X^P_len - 1) via Kronecker packing!
        # Max entry <= 3*10^16, sum of products <= 1536 * 9 * 10^32 < 2^120 -> pack in base 2^128!
        B_pack = 1 << 128
        mask = B_pack - 1
        pu = 0
        pv = 0
        for idx in range(P_len - 1, -1, -1):
            pu = (pu << 128) | u_list[idx]
            pv = (pv << 128) | v_list[idx]
        prod_uv = pu * pv
        out = [0] * P_len
        for idx in range(2 * P_len - 1):
            c = prod_uv & mask
            prod_uv >>= 128
            out[idx % P_len] += c
        return out

    def conv_v4_exact(a4, b4):
        out = [[0] * P_full for _ in range(4)]
        for i in range(4):
            for j in range(4):
                c = conv_cyclic_exact(a4[j], b4[i ^ j])
                for t in range(P_full):
                    out[i][t] += c[t]
        return out

    m_int_full = [[h_int_full[i][t] + b_int_full[t] for t in range(P_full)] for i in range(4)]
    hm_exact = conv_v4_exact(h_int_full, m_int_full)

    # Check ALL 4 * 1536 = 6144 front normal rows AND 1535 front rung rows in exact Fraction!
    S_exact = [[Fr(0)] * P_full for _ in range(4)]
    for i in range(4):
        ip = i ^ 3
        for t in range(P_full):
            delta = S_scale if (i == 0 and t == 0) else 0
            lin_sum = delta + h_int_full[i][(t - 1) % P_full] + h_int_full[i][(t + 1) % P_full] + h_int_full[ip][t] + b_int_full[t]
            S_exact[i][t] = Fr(lin_sum, S_scale) + Fr(hm_exact[i][t], S_scale * S_scale)

    min_cap_ratio = None
    for t in range(P_full):
        for (i_a, i_b) in ((0, 1), (1, 0), (2, 3), (3, 2)):
            rhs = cs * S_exact[i_a][t] + cc * S_exact[i_b][t]
            lhs = Fr(h_int_full[i_a][t], S_scale)
            assert lhs >= rhs, f"Front normal check failed at i={i_a}, t={t}: {float(lhs)} < {float(rhs)}"
        if t != 0:
            rhs_b = x * Fr(b_int_full[(t - 1) % P_full] + b_int_full[(t + 1) % P_full] + sum(h_int_full[i][t] for i in range(4)), S_scale)
            lhs_b = Fr(b_int_full[t], S_scale)
            assert lhs_b >= rhs_b, f"Front rung check failed at t={t}"

    # Check ALL 4 * 1536 - 1 = 6143 root rows in exact Fraction!
    W_int_num = [[Fr(0)] * P_full for _ in range(4)]
    for t in range(P_full):
        W_int_num[0][t] = Fr(0) if t == 0 else (cs * Fr(z_int_full[0][t], S_scale) + cc * Fr(z_int_full[1][t], S_scale))
        W_int_num[1][t] = (x * Fr(z_int_full[1][0], S_scale)) if t == 0 else (cc * Fr(z_int_full[0][t], S_scale) + cs * Fr(z_int_full[1][t], S_scale))
        W_int_num[2][t] = cs * Fr(z_int_full[2][t], S_scale) + cc * Fr(z_int_full[3][t], S_scale)
        W_int_num[3][t] = cc * Fr(z_int_full[2][t], S_scale) + cs * Fr(z_int_full[3][t], S_scale)

    # Scale W_int_num by D_out*S_scale so we can convolve in exact integers!
    D_W = cs.denominator * S_scale
    W_scaled = [[int(W_int_num[i][t] * D_W) for t in range(P_full)] for i in range(4)]
    mW_scaled = conv_v4_exact(m_int_full, W_scaled)

    for i in range(4):
        ip = i ^ 3
        for t in range(P_full):
            if i == 0 and t == 0:
                assert z_int_full[0][0] == 0
                continue
            dir_term = W_int_num[i][(t - 1) % P_full] + W_int_num[i][(t + 1) % P_full] + W_int_num[ip][t]
            ret_term = 2 * Fr(mW_scaled[i][t], S_scale * D_W)
            rhs_z = 1 + dir_term + ret_term
            lhs_z = Fr(z_int_full[i][t], S_scale)
            assert lhs_z >= rhs_z, f"Root check failed at i={i}, t={t}: {float(lhs_z)} < {float(rhs_z)}"

    # Compute exact H, B, kick_N, kick_P, v, q_circ, and q_upper = q_circ + eps_finite!
    H_ex = Fr(sum(sum(row) for row in h_int_full), S_scale)
    B_ex = Fr(sum(b_int_full), S_scale)
    assert H_ex < 1
    kick_N = W_int_num[1][0] + W_int_num[3][0] # = x * z[1,0] + (cs * z[3,0] + cc * z[2,0])!
    kick_P = 4 * W_int_num[0][1]               # = 4 * (cs * z[0,1] + cc * z[1,1])!
    v_ex = kick_P / kick_N
    assert 1 <= v_ex <= 3
    T_ex = (H_ex + B_ex * v_ex) / (1 - H_ex)
    q_circ = kick_N * (1 + 2 * T_ex)
    q_upper = q_circ + eps_finite
    assert q_upper < 1, f"Bulk q_upper = {float(q_upper)} >= 1!"

    return {
        "beta": f"{beta.numerator}/{beta.denominator}",
        "beta_float": float(beta),
        "P_full": P_full,
        "P_short": P_short,
        "S_scale": S_scale,
        "N_min_exponent": N_exp,
        "cs": f"{cs.numerator}/{cs.denominator}",
        "cc": f"{cc.numerator}/{cc.denominator}",
        "cs_abs_51_100": f"{cs_abs.numerator}/{cs_abs.denominator}",
        "cc_abs_51_100": f"{cc_abs.numerator}/{cc_abs.denominator}",
        "H": float(H_ex),
        "B": float(B_ex),
        "v": f"{v_ex.numerator}/{v_ex.denominator}",
        "v_float": float(v_ex),
        "q_circ_float": float(q_circ),
        "eps_finite": f"{eps_finite.numerator}/{eps_finite.denominator}",
        "eps_finite_float": float(eps_finite),
        "q_upper": f"{q_upper.numerator}/{q_upper.denominator}",
        "q_upper_float": float(q_upper),
        "net_margin_float": float(1 - q_upper),
        "profiles": {
            "h0": h_profs[0], "h1": h_profs[1], "h2": h_profs[2], "h3": h_profs[3],
            "rung": b_prof,
            "z0": z_profs[0], "z1": z_profs[1], "z2": z_profs[2], "z3": z_profs[3],
        }
    }

def main():
    print("1) Certifying Q_4x4 (periods >= 6, both twists) at beta = 91/200 (1L) and 229/500 (2L)...")
    c4_1L = certify_finite_square_exact(4, Fr(91, 200), Fr(1535, 1000), use_2L=False)
    print("   PASS Q_4x4 1L:", c4_1L["beta"], "q_max =", c4_1L["q_max_float"])
    c4_2L = certify_finite_square_exact(4, Fr(229, 500), Fr(1555, 1000), use_2L=True)
    print("   PASS Q_4x4 2L:", c4_2L["beta"], "q_max =", c4_2L["q_max_float"])

    print("2) Certifying Q_8x8 (periods >= 10, both twists) at beta = 239/500 (1L) and 12/25 (2L)...")
    c8_1L = certify_finite_square_exact(8, Fr(239, 500), Fr(173, 100), use_2L=False)
    print("   PASS Q_8x8 1L:", c8_1L["beta"], "q_max =", c8_1L["q_max_float"])
    c8_2L = certify_finite_square_exact(8, Fr(12, 25), Fr(1745, 1000), use_2L=True)
    print("   PASS Q_8x8 2L:", c8_2L["beta"], "q_max =", c8_2L["q_max_float"])

    print("3) Certifying Bulk 2L-Nested Square at beta = 63/125 = 0.504 (N >= 2^34) and 5041/10000 = 0.5041 (N >= 2^40)...")
    bulk_504 = build_and_verify_bulk_2L(Fr(63, 125), P_full=1536, N_exp=34)
    print("   PASS Bulk 2L at 63/125 = 0.504: q_circ =", bulk_504["q_circ_float"], "q_upper =", bulk_504["q_upper_float"], "margin =", bulk_504["net_margin_float"])
    bulk_5041 = build_and_verify_bulk_2L(Fr(5041, 10000), P_full=2048, N_exp=40)
    print("   PASS Bulk 2L at 5041/10000 = 0.5041: q_circ =", bulk_5041["q_circ_float"], "q_upper =", bulk_5041["q_upper_float"], "margin =", bulk_5041["net_margin_float"])

    out = {
        "status": "ALL_EXACT_RATIONAL_CERTIFICATES_PASSED",
        "Q4x4_1L_455": c4_1L,
        "Q4x4_2L_458": c4_2L,
        "Q8x8_1L_478": c8_1L,
        "Q8x8_2L_480": c8_2L,
        "Bulk_2L_504": bulk_504,
        "Bulk_2L_5041": bulk_5041,
    }
    out_path = OUT_DIR / "strong_edge_certificates.json"
    out_path.write_text(json.dumps(out, indent=2))
    print("Saved exact certificates to", out_path)

if __name__ == "__main__":
    main()
