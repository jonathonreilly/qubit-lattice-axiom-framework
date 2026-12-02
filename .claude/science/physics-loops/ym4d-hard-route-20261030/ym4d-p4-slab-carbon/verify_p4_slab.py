"""Exact rational certificates for FINISH row 2068 (library/gap-p4-slab-carbon.md).

Runs under `python3 -I` using only Python standard-library `fractions.Fraction`.
No floating-point approximations, no external packages, and no sample arrays.
"""

from fractions import Fraction as Q


# ---------------------------------------------------------------------------
# Linear algebra and truncated E-jet utilities over Q
# ---------------------------------------------------------------------------

def solve_q(mat, rhs):
    """Exact rational Gauss-Jordan solver for mat * X = rhs."""
    n = len(mat)
    rows = [[Q(x) for x in mat[i]] + [Q(x) for x in rhs[i]] for i in range(n)]
    for i in range(n):
        piv = next((j for j in range(i, n) if rows[j][i] != 0), None)
        if piv is None:
            raise ZeroDivisionError("singular rational matrix")
        rows[i], rows[piv] = rows[piv], rows[i]
        d = rows[i][i]
        rows[i] = [x / d for x in rows[i]]
        ri = rows[i]
        for j in range(n):
            if j != i and rows[j][i] != 0:
                f = rows[j][i]
                rj = rows[j]
                rows[j] = [rj[c] - f * ri[c] for c in range(len(ri))]
    return [r[n:] for r in rows]


def logdet_hessian_q(m0, m1, m2):
    """Exact d^2/dE^2|_{E=0} of (1/2) log det(m0 + E m1 + (E^2/2) m2)."""
    n = len(m0)
    if n == 0:
        return Q(0), Q(0), Q(0)
    inv_m1 = solve_q(m0, m1)
    inv_m2 = solve_q(m0, m2)
    tr2 = sum(inv_m2[i][i] for i in range(n))
    tr11 = sum(inv_m1[i][j] * inv_m1[j][i] for i in range(n) for j in range(n))
    # Return (total = (tr2 - tr11)/2, direct = tr2/2, variance = tr11/2)
    return (tr2 - tr11) / 2, tr2 / 2, tr11 / 2


# Quaternion multiplication table on basis (1, i, j, k) -> indices (0, 1, 2, 3)
QMUL = [
    [(0, 1), (1, 1), (2, 1), (3, 1)],
    [(1, 1), (0, -1), (3, 1), (2, -1)],
    [(2, 1), (3, -1), (0, -1), (1, 1)],
    [(3, 1), (2, 1), (1, -1), (0, -1)],
]


def quat_mul_vec(a, b):
    out = [Q(0), Q(0), Q(0), Q(0)]
    for idx_a in range(4):
        if a[idx_a] == 0:
            continue
        for idx_b in range(4):
            if b[idx_b] == 0:
                continue
            k, sgn = QMUL[idx_a][idx_b]
            out[k] += sgn * a[idx_a] * b[idx_b]
    return out


def jet_mul(a, b):
    """Truncated multiplication over Q[E, x]/(E^3, deg_x > 2) with quaternion values."""
    out = {}
    for (de1, vt1), q1 in a.items():
        for (de2, vt2), q2 in b.items():
            if de1 + de2 > 2 or len(vt1) + len(vt2) > 2:
                continue
            key = (de1 + de2, tuple(sorted(vt1 + vt2)))
            prod = quat_mul_vec(q1, q2)
            acc = out.get(key)
            if acc is None:
                out[key] = prod
            else:
                for idx in range(4):
                    acc[idx] += prod[idx]
    return out


def exp_var(var_id, sign_v):
    d = {(0, ()): [Q(1), Q(0), Q(0), Q(0)]}
    if var_id is None:
        return d
    for a in (1, 2, 3):
        v = (var_id, a)
        q_lin = [Q(0), Q(0), Q(0), Q(0)]
        q_lin[a] = Q(sign_v)
        d[(0, (v,))] = q_lin
        d[(0, (v, v))] = [Q(-1, 2), Q(0), Q(0), Q(0)]
    return d


def exp_bg(b_coeff):
    b = Q(b_coeff)
    return {
        (0, ()): [Q(1), Q(0), Q(0), Q(0)],
        (1, ()): [Q(0), b, Q(0), Q(0)],
        (2, ()): [-b * b / 2, Q(0), Q(0), Q(0)],
    }


# ---------------------------------------------------------------------------
# Check 1: Weyl flat-connection collapse (Proposition 2.1)
# ---------------------------------------------------------------------------

def check_weyl_collapse():
    # Verify w_H * H * w_H^{-1} = -H for H = i = (0,1,0,0) and w_H = j = (0,0,1,0)
    h_vec = [Q(0), Q(1), Q(0), Q(0)]
    w_vec = [Q(0), Q(0), Q(1), Q(0)]
    w_inv = [Q(0), Q(0), Q(-1), Q(0)]
    unit = quat_mul_vec(w_vec, w_inv)
    conj_h = quat_mul_vec(quat_mul_vec(w_vec, h_vec), w_inv)
    if unit != [Q(1), Q(0), Q(0), Q(0)]:
        raise AssertionError(f"w_H * w_H^-1 != 1: {unit}")
    if conj_h != [Q(0), Q(-1), Q(0), Q(0)]:
        raise AssertionError(f"Ad_{{w_H}}(H) != -H: {conj_h}")

    # Verify top-layer temporal s-plaquette w_H * exp(+c E H) * w_H^{-1} * exp(+c E H) = 1 through O(E^2)
    w_jet = {(0, ()): w_vec}
    winv_jet = {(0, ()): w_inv}
    top_plaq = jet_mul(jet_mul(w_jet, exp_bg(Q(1, 2))), jet_mul(winv_jet, exp_bg(Q(1, 2))))
    for deg_e in (0, 1, 2):
        val = top_plaq.get((deg_e, ()), [Q(0)] * 4)
        expected = [Q(1), Q(0), Q(0), Q(0)] if deg_e == 0 else [Q(0)] * 4
        if val != expected:
            raise AssertionError(f"Weyl plaquette non-flat at E^{deg_e}: {val}")
    return "PASS:Check1_WeylCollapse"


# ---------------------------------------------------------------------------
# Check 2: Anchor start bound P3 & exact 4D SU(2) 1-loop stiffness (Theorem 2.2)
# ---------------------------------------------------------------------------

def build_nx2_mode_matrices(nt, phases, keep_iface_slices=()):
    """Build exact quadratic matrices M(E) = M0 + E M1 + (E^2/2) M2 at momentum phases on T_2^3.

    Uses exact partial temporal gauge V(0)=...=V(nt-2)=1 (Haar Jacobian 1, zero ghosts).
    Returns (M0, M1, M2, dim_U) with retained interface slice variables ordered first.
    """
    iface_set = set(keep_iface_slices)
    u_lids = []
    i_lids = []
    for t in range(1, nt):
        for mu in range(3):
            lid = (t - 1) * 3 + mu
            if t in iface_set:
                u_lids.append(lid)
            else:
                i_lids.append(lid)
    # V(nt - 1) is always integrated out (temporal link)
    i_lids.append(3 * (nt - 1))
    ordered_lids = u_lids + i_lids
    lid_pos = {lid: pos for pos, lid in enumerate(ordered_lids)}

    dim = 3 * len(ordered_lids)
    dim_u = 3 * len(u_lids)
    m0 = [[Q(0)] * dim for _ in range(dim)]
    m1 = [[Q(0)] * dim for _ in range(dim)]
    m2 = [[Q(0)] * dim for _ in range(dim)]

    def v_idx(lid, a):
        return 3 * lid_pos[lid] + (a - 1)

    def add_plaq(f1, f2, f3, f4):
        prod = jet_mul(jet_mul(f1, f2), jet_mul(f3, f4))
        for (de, vt), qv in prod.items():
            if len(vt) != 2:
                continue
            val = -qv[0]
            if val == 0:
                continue
            (l1, a1), (l2, a2) = vt
            i1, i2 = v_idx(l1, a1), v_idx(l2, a2)
            mult_e = 1 if de < 2 else 2
            target = m0 if de == 0 else (m1 if de == 1 else m2)
            if i1 == i2:
                target[i1][i1] += 2 * mult_e * val
            else:
                target[i1][i2] += mult_e * val
                target[i2][i1] += mult_e * val

    def u_factor(t, mu, ph, inv=False):
        b_val = Q(2 * t - nt, 2) if mu == 0 else Q(0)
        lid = (t - 1) * 3 + mu if (1 <= t <= nt - 1) else None
        sgn = (-1 if inv else 1) * ph
        if not inv:
            return jet_mul(exp_var(lid, sgn), exp_bg(b_val))
        return jet_mul(exp_bg(-b_val), exp_var(lid, sgn))

    def v_factor(t, ph, inv=False):
        lid = 3 * (nt - 1) if t == nt - 1 else None
        sgn = (-1 if inv else 1) * ph
        return exp_var(lid, sgn)

    for t in range(1, nt):
        for mu in range(3):
            for nu in range(mu + 1, 3):
                add_plaq(
                    u_factor(t, mu, 1, False),
                    u_factor(t, nu, phases[mu], False),
                    u_factor(t, mu, phases[nu], True),
                    u_factor(t, nu, 1, True),
                )
    for t in range(nt):
        for mu in range(3):
            add_plaq(
                v_factor(t, 1, False),
                u_factor(t + 1, mu, 1, False),
                v_factor(t, phases[mu], True),
                u_factor(t, mu, 1, True),
            )
    return m0, m1, m2, dim_u


def check_start_bound_and_1loop():
    # 1. Anchor sum identity sum_{j=0}^{Nt-1} (j + 1/2 - Nt/2)^2 = Nt*(Nt^2 - 1)/12
    for nt in range(1, 33):
        lhs = sum((Q(j) + Q(1, 2) - Q(nt, 2)) ** 2 for j in range(nt))
        rhs = Q(nt * (nt * nt - 1), 12)
        if lhs != rhs:
            raise AssertionError(f"anchor sum mismatch at Nt={nt}: {lhs} != {rhs}")
        # Check layer cancellation (vol - 2) + ((1 + d)^2 + (1 - d)^2) + 4*d^2 == vol + 6*d^2
        for j in range(nt):
            dj = Q(j) + Q(1, 2) - Q(nt, 2)
            vol = Q(17)
            layer = (vol - 2) + ((1 + dj) ** 2 + (1 - dj) ** 2) + 4 * (dj ** 2)
            if layer != vol + 6 * (dj ** 2):
                raise AssertionError("anchor layer algebra mismatch")

    # 2. Exact 4D SU(2) 1-loop stiffness on [0, nt] x T_2^3 for nt = 1, 2, 3, 4
    expected_per_ncl = {
        1: Q(-43, 96),
        2: Q(-1079, 1680),
        3: Q(-1021499, 1441440),
        4: Q(-28606381, 38784480),
    }
    # Closed-form check at nt = 1: neutral (-7/6) + charged (-2 * (3/4 + 3/8 + 1/12) = -29/12) = -43/12
    closed_nt1 = (Q(-7, 6) - 2 * (3 * Q(1, 4) + 3 * Q(1, 8) + Q(1, 12))) / 8
    if closed_nt1 != expected_per_ncl[1]:
        raise AssertionError("closed-form nt=1 mismatch")

    for nt, exp_val in expected_per_ncl.items():
        tot = Q(0)
        for ks in (0, 1):
            for ky1 in (0, 1):
                for ky2 in (0, 1):
                    if ks == 0 and ky1 == 0 and ky2 == 0:
                        continue
                    phases = [-1 if ks else 1, -1 if ky1 else 1, -1 if ky2 else 1]
                    m0, m1, m2, _ = build_nx2_mode_matrices(nt, phases)
                    h_val, _, _ = logdet_hessian_q(m0, m1, m2)
                    tot += h_val
        per_ncl = tot / (8 * nt)
        if per_ncl != exp_val:
            raise AssertionError(f"nt={nt} 1-loop mismatch: {per_ncl} != {exp_val}")
    return "PASS:Check2_StartBoundAnd1Loop"


# ---------------------------------------------------------------------------
# Check 3: Exact Schur step decomposition & L=2 parity collapse (Theorems 3.1-3.2)
# ---------------------------------------------------------------------------

def schur_jet_q(m0, m1, m2, dim_u):
    """Compute exact 2-jet S_UU(E) = S0 + E S1 + (E^2/2) S2 of Schur complement on U."""
    dim = len(m0)
    dim_i = dim - dim_u
    u_0 = [r[:dim_u] for r in m0[:dim_u]]
    ui_0 = [r[dim_u:] for r in m0[:dim_u]]
    iu_0 = [r[:dim_u] for r in m0[dim_u:]]
    ii_0 = [r[dim_u:] for r in m0[dim_u:]]

    u_1 = [r[:dim_u] for r in m1[:dim_u]]
    ui_1 = [r[dim_u:] for r in m1[:dim_u]]
    iu_1 = [r[:dim_u] for r in m1[dim_u:]]
    ii_1 = [r[dim_u:] for r in m1[dim_u:]]

    u_2 = [r[:dim_u] for r in m2[:dim_u]]
    ui_2 = [r[dim_u:] for r in m2[:dim_u]]
    iu_2 = [r[:dim_u] for r in m2[dim_u:]]
    ii_2 = [r[dim_u:] for r in m2[dim_u:]]

    # Let K = ii_0^{-1} iu_0
    k_mat = solve_q(ii_0, iu_0)
    # S(E) = M_UU(E) - M_UI(E) M_II(E)^{-1} M_IU(E)
    # Expand (ii_0 + E ii_1 + E^2/2 ii_2)^{-1} (iu_0 + E iu_1 + E^2/2 iu_2) = K + E K1 + E^2/2 K2:
    # ii_0 K1 = iu_1 - ii_1 K
    rhs_k1 = [[iu_1[r][c] - sum(ii_1[r][m] * k_mat[m][c] for m in range(dim_i))
               for c in range(dim_u)] for r in range(dim_i)]
    k1_mat = solve_q(ii_0, rhs_k1)
    # ii_0 (K2 / 2) = iu_2 / 2 - ii_1 K1 - (ii_2 / 2) K  => ii_0 K2 = iu_2 - 2 ii_1 K1 - ii_2 K
    rhs_k2 = [[iu_2[r][c]
               - 2 * sum(ii_1[r][m] * k1_mat[m][c] for m in range(dim_i))
               - sum(ii_2[r][m] * k_mat[m][c] for m in range(dim_i))
               for c in range(dim_u)] for r in range(dim_i)]
    k2_mat = solve_q(ii_0, rhs_k2)

    s0 = [[u_0[r][c] - sum(ui_0[r][m] * k_mat[m][c] for m in range(dim_i))
           for c in range(dim_u)] for r in range(dim_u)]
    s1 = [[u_1[r][c]
           - sum(ui_1[r][m] * k_mat[m][c] + ui_0[r][m] * k1_mat[m][c] for m in range(dim_i))
           for c in range(dim_u)] for r in range(dim_u)]
    s2 = [[u_2[r][c]
           - sum(ui_2[r][m] * k_mat[m][c]
                 + 2 * ui_1[r][m] * k1_mat[m][c]
                 + ui_0[r][m] * k2_mat[m][c] for m in range(dim_i))
           for c in range(dim_u)] for r in range(dim_u)]
    return s0, s1, s2, ii_0, ii_1, ii_2


def check_step_parity_and_fisher():
    # Build slice-local Coulomb-gauge matrices at momentum phases in {-1,+1}^3 \ {(1,1,1)} on [0, L] x T_2^3!
    # At phases = (ph0, ph1, ph2) != (1,1,1), the slice gauge variation at E=0 on slice t has
    # delta u_mu(t) = (1 - ph_mu) xi(t) (Wait: at B_s(t) = exp(b_t E i), on slice t = L/2 at L = 2, b_1 = 0 so B_s(1) = 1!).
    # Even better: use transverse Coulomb gauge (or at ky != (1,1), transverse; at ky = (1,1), ks = -1 so spatial Coulomb delta_s u_s = 0 sets u_s(t) = 0 in longitudinal gauge!).
    # Specifically, on each slice t = 1..L-1, pick the exact 2 orthogonal physical tangential basis vectors
    # e^{(1)}, e^{(2)} in Q^3 orthogonal to g_vec = (1 - ph0, 1 - ph1, 1 - ph2) != (0,0,0),
    # and keep ALL temporal links V(0), ..., V(L-1) in the interior I-block!
    # Wait: if B_s(t) != 1 (for L >= 3 where b_t != 0), slice gauge transformation xi(t) acts on U_s(t) = e^X B_s(t) as:
    # e^{xi} e^X B_s e^{-ph0 xi} = exp(X + xi - ph0 Ad_{B_s}(xi)) B_s!
    # To avoid any E-dependent slice-gauge Jacobian when b_t != 0, row 2064 fixes TRANSVERSE Coulomb gauge
    # using ONLY transverse links (mu = 1, 2, where B_mu(t) = 1 for ALL t and ALL E!!), valid for ALL modes with (ph1, ph2) != (1, 1)!
    basis_map = {
        (-1, 1): ([Q(1), Q(0), Q(0)], [Q(0), Q(0), Q(1)]),        # ph1=-1, ph2=+1 => g_y = (2, 0), perp in (s, y1, y2) is (1,0,0) and (0,0,1)
        (1, -1): ([Q(1), Q(0), Q(0)], [Q(0), Q(1), Q(0)]),        # ph1=+1, ph2=-1 => g_y = (0, 2), perp is (1,0,0) and (0,1,0)
        (-1, -1): ([Q(1), Q(0), Q(0)], [Q(0), Q(1), Q(-1)]),      # ph1=-1, ph2=-1 => g_y = (2, 2), perp is (1,0,0) and (0,1,-1)
    }

    def build_tc_slab_q(l_step, phases):
        b1, b2 = basis_map[(phases[1], phases[2])]
        # U variables: 2 physical tangential polarizations per slice t = 1..l_step-1, times 3 colours = 6*(l_step-1)
        # I variables: l_step temporal links V(0)..V(l_step-1), times 3 colours = 3*l_step
        n_pol = 2 * (l_step - 1)
        dim_u = 3 * n_pol
        dim_i = 3 * l_step
        dim = dim_u + dim_i
        m0 = [[Q(0)] * dim for _ in range(dim)]
        m1 = [[Q(0)] * dim for _ in range(dim)]
        m2 = [[Q(0)] * dim for _ in range(dim)]

        def exp_pol_u(t, mu, ph, inv=False):
            b_val = Q(2 * t - l_step, 2) if mu == 0 else Q(0)
            if t == 0 or t == l_step:
                return exp_bg(-b_val if inv else b_val)
            # X_mu(t) = c1 * pol1(t) + c2 * pol2(t)
            c1 = b1[mu]
            c2 = b2[mu]
            sgn = (-1 if inv else 1) * ph
            p1_id = 2 * (t - 1)
            p2_id = 2 * (t - 1) + 1
            # Build exp(sgn * (c1 * P1 + c2 * P2)) truncated to degree 2:
            d = {(0, ()): [Q(1), Q(0), Q(0), Q(0)]}
            for a in (1, 2, 3):
                v1 = (p1_id, a)
                v2 = (p2_id, a)
                if c1 != 0:
                    ql = [Q(0)] * 4
                    ql[a] = sgn * c1
                    d[(0, (v1,))] = ql
                    d[(0, (v1, v1))] = [-c1 * c1 / 2, Q(0), Q(0), Q(0)]
                if c2 != 0:
                    ql = [Q(0)] * 4
                    ql[a] = sgn * c2
                    d[(0, (v2,))] = ql
                    d[(0, (v2, v2))] = [-c2 * c2 / 2, Q(0), Q(0), Q(0)]
                if c1 != 0 and c2 != 0:
                    d[(0, tuple(sorted((v1, v2))))] = [-c1 * c2, Q(0), Q(0), Q(0)]
            if not inv:
                return jet_mul(d, exp_bg(b_val))
            return jet_mul(exp_bg(-b_val), d)

        def exp_v_link(t, ph, inv=False):
            vid = n_pol + t
            return exp_var(vid, (-1 if inv else 1) * ph)

        def v_idx(lid, a):
            return 3 * lid + (a - 1)

        def add_plaq(f1, f2, f3, f4):
            prod = jet_mul(jet_mul(f1, f2), jet_mul(f3, f4))
            for (de, vt), qv in prod.items():
                if len(vt) != 2:
                    continue
                val = -qv[0]
                if val == 0:
                    continue
                (l1, a1), (l2, a2) = vt
                i1, i2 = v_idx(l1, a1), v_idx(l2, a2)
                mult_e = 1 if de < 2 else 2
                target = m0 if de == 0 else (m1 if de == 1 else m2)
                if i1 == i2:
                    target[i1][i1] += 2 * mult_e * val
                else:
                    target[i1][i2] += mult_e * val
                    target[i2][i1] += mult_e * val

        for t in range(1, l_step):
            for mu in range(3):
                for nu in range(mu + 1, 3):
                    add_plaq(
                        exp_pol_u(t, mu, 1, False),
                        exp_pol_u(t, nu, phases[mu], False),
                        exp_pol_u(t, mu, phases[nu], True),
                        exp_pol_u(t, nu, 1, True),
                    )
        for t in range(l_step):
            for mu in range(3):
                add_plaq(
                    exp_v_link(t, 1, False),
                    exp_pol_u(t + 1, mu, 1, False),
                    exp_v_link(t, phases[mu], True),
                    exp_pol_u(t, mu, 1, True),
                )
        return m0, m1, m2, dim_u

    for l_step in (2, 3):
        fisher_sum = Q(0)
        concav_sum = Q(0)
        step_sum = Q(0)
        for ks in (0, 1):
            for ky1 in (0, 1):
                for ky2 in (0, 1):
                    if ky1 == 0 and ky2 == 0:
                        continue  # p != 0 pass band (row 2064)
                    phases = [-1 if ks else 1, -1 if ky1 else 1, -1 if ky2 else 1]
                    m0, m1, m2, dim_u = build_tc_slab_q(l_step, phases)
                    # Verify gauge invariance against temporal-gauge build_nx2_mode_matrices!
                    mt0, mt1, mt2, _ = build_nx2_mode_matrices(l_step, phases)
                    h_full, _, _ = logdet_hessian_q(m0, m1, m2)
                    h_temp, _, _ = logdet_hessian_q(mt0, mt1, mt2)
                    if h_full != h_temp:
                        raise AssertionError(f"gauge invariance mismatch: {h_full} != {h_temp}")

                    s0, s1, s2, ii0, ii1, ii2 = schur_jet_q(m0, m1, m2, dim_u)
                    h_pin, _, _ = logdet_hessian_q(ii0, ii1, ii2)
                    h_schur, d_schur, v_schur = logdet_hessian_q(s0, s1, s2)
                    if h_pin + h_schur != h_full:
                        raise AssertionError("Schur determinant Hessian split failed")
                    fisher_mode = v_schur
                    concav_mode = -d_schur
                    if l_step == 2 and fisher_mode != 0:
                        raise AssertionError(f"L=2 Fisher mode nonzero: {fisher_mode}")
                    fisher_sum += fisher_mode
                    concav_sum += concav_mode
                    step_sum += (h_pin - h_full)

        if step_sum != fisher_sum + concav_sum:
            raise AssertionError("total step != Fisher + Concav")
        if l_step == 2 and (fisher_sum != 0 or step_sum <= 0):
            raise AssertionError(f"L=2 parity collapse failed: fisher={fisher_sum}, step={step_sum}")
        if l_step == 3 and fisher_sum <= 0:
            raise AssertionError(f"L=3 Fisher sum not positive: {fisher_sum}")
    return "PASS:Check3_StepParityAndFisher"


# ---------------------------------------------------------------------------
# Check 4: Telescoping wall budget & L=2 sharpened margin (Theorem 3.3)
# ---------------------------------------------------------------------------

def check_wall_telescoping():
    # log 2 = 2 * sum_{k>=0} 1 / ((2k+1)*3^{2k+1}) > 2*(1/3 + 1/81) = 56/81
    log2_lb = 2 * (Q(1, 3) + Q(1, 81))
    if log2_lb != Q(56, 81):
        raise AssertionError("log2 lower bound arithmetic error")
    rel_loss_ub = Q(9, 44) / (2 * log2_lb)
    if rel_loss_ub != Q(729, 4928):
        raise AssertionError(f"unexpected relative loss bound {rel_loss_ub}")
    net_frac_lb = 1 - rel_loss_ub
    margin_lb = net_frac_lb - Q(2, 3)
    if net_frac_lb != Q(4199, 4928) or margin_lb != Q(2741, 14784):
        raise AssertionError("margin fraction mismatch")
    if not (margin_lb > Q(11, 60) > Q(17, 132)):
        raise AssertionError("margin ordering failed")

    for l_fac in (2, 3, 13):
        for j_steps in range(1, 13):
            geom = sum(Q(l_fac - 1) * (Q(l_fac) ** (m - 1 - j_steps)) for m in range(1, j_steps + 1))
            if geom != 1 - Q(1, l_fac ** j_steps):
                raise AssertionError(f"telescoping failed at L={l_fac}, J={j_steps}")
    return "PASS:Check4_WallTelescoping"


# ---------------------------------------------------------------------------
# Check 5: C12 & C15 consumer carry arithmetic into Theorem CUB (Theorem 4.1)
# ---------------------------------------------------------------------------

def carry_exponent(eta):
    return Q(4, 1) / (Q(2, 3) + eta) - 6


def check_consumer_carry():
    if 13 ** 3 != 2197 or 13 ** 3 < 256:
        raise AssertionError("admissible q = L^3 check failed")
    q_val = 2197
    if Q(q_val - 1, 162) + Q(q_val - 1, 162) != Q(q_val - 1, 81):
        raise AssertionError("C12 budget split failed")

    cases = [
        (Q(1, 3), Q(-2, 1)),
        (Q(2741, 14784), Q(-5482, 4199)),
        (Q(17, 132), Q(-34, 35)),
        (Q(5, 132), Q(-10, 31)),
    ]
    for eta, expected in cases:
        ce = carry_exponent(eta)
        formula = -(18 * eta) / (2 + 3 * eta)
        if ce != expected or ce != formula or ce >= 0:
            raise AssertionError(f"carry exponent failed at eta={eta}: {ce}")
    return "PASS:Check5_ConsumerCarry"


def main():
    checks = [
        check_weyl_collapse,
        check_start_bound_and_1loop,
        check_step_parity_and_fisher,
        check_wall_telescoping,
        check_consumer_carry,
    ]
    passed = 0
    for fn in checks:
        msg = fn()
        print(msg)
        passed += 1
    print(f"TOTAL: PASS={passed} FAIL=0")


if __name__ == "__main__":
    main()
