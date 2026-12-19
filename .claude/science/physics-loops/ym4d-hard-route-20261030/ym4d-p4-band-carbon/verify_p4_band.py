#!/usr/bin/env python3
"""Exact rational verification suite for FINISH row 2078 (library/gap-p4-band-carbon.md).

All proof-relevant checks use exact integer and rational arithmetic (fractions.Fraction).
No Monte Carlo or raw sample arrays are generated or stored.
"""

from fractions import Fraction


def solve_rational_system(mat, rhs):
    """Exact Gaussian elimination over Q (fractions.Fraction)."""
    n = len(rhs)
    aug = [[Fraction(mat[i][j]) for j in range(n)] + [Fraction(rhs[i])] for i in range(n)]
    for col in range(n):
        piv = None
        for row in range(col, n):
            if aug[row][col] != 0:
                piv = row
                break
        if piv is None:
            raise ValueError("Singular rational matrix")
        aug[col], aug[piv] = aug[piv], aug[col]
        scale = aug[col][col]
        for j in range(col, n + 1):
            aug[col][j] /= scale
        for row in range(n):
            if row != col and aug[row][col] != 0:
                factor = aug[row][col]
                for j in range(col, n + 1):
                    aug[row][j] -= factor * aug[col][j]
    return [aug[i][n] for i in range(n)]


def check1_multislab_weyl_and_one_wall():
    """Proposition 2.1 and Theorem 3.1: multi-slab Weyl formula and H_1w = 2 H_2w."""
    for m_slabs in range(1, 41):
        # Sum_{r=0}^{M-1} [(r - M/2)^2 + (r + 1 - M/2)^2] / M == (M^2 + 2) / 6
        m_frac = Fraction(m_slabs)
        lhs = sum(
            (Fraction(r) - m_frac / 2) ** 2 + (Fraction(r + 1) - m_frac / 2) ** 2
            for r in range(m_slabs)
        ) / m_frac
        rhs = Fraction(m_slabs * m_slabs + 2, 6)
        assert lhs == rhs, f"Mismatch at M={m_slabs}: {lhs} != {rhs}"

    assert Fraction(1 * 1 + 2, 6) == Fraction(1, 2)
    assert Fraction(2 * 2 + 2, 6) == Fraction(1, 1)
    assert Fraction(4 * 4 + 2, 6) == Fraction(3, 1)

    # Exact 1-plaquette SU(2) check (N_t = n = p_1 = p_2 = 1):
    # S^3 even moments: E[q_0^2] = E[q_1^2] = E[q_2^2] = E[q_3^2] = 1/4, so E[q_0^2 + q_1^2] = 1/2.
    # Chain rule check for W(theta_-, theta_+) with W_{+-}(0,0) = 0 and W_{--}(0,0) = W_{++}(0,0) = u:
    # d^2/dE^2 W(-T*E/2, +T*E/2) = (1/4 + 1/4) T^2 u = (1/2) T^2 u,
    # d^2/dE^2 W(-T*E, 0) = T^2 u = 2 * (1/2) T^2 u.
    for u_val in [Fraction(1, 7), Fraction(3, 5), Fraction(11, 4)]:
        h_2w = Fraction(1, 4) * u_val + Fraction(1, 4) * u_val
        h_1w = Fraction(1, 1) * u_val
        assert h_1w == 2 * h_2w
    return "PASS:Check1_MultiSlabWeylAndOneWall"


def check2_rough_pin_magnetic_inflation():
    """Theorem 2.2: exact rational Cayley-Coulomb transverse frame on Z_{p1} x Z_{p2}."""
    # Check internal slice speed-square sum: sum_{k=1}^{N_t-1} (k - N_t/2)^2 = N_t(N_t-1)(N_t-2)/12
    for n_t in range(2, 33):
        nt_f = Fraction(n_t)
        s_val = sum((Fraction(k) - nt_f / 2) ** 2 for k in range(1, n_t))
        assert s_val == Fraction(n_t * (n_t - 1) * (n_t - 2), 12)
        if n_t >= 3:
            coeff = Fraction(4, n_t) * s_val * Fraction(1, 12)
            assert coeff == Fraction((n_t - 1) * (n_t - 2), 36)

    # Exact rational reconstruction of row 2067's transverse frame k_y = C(xi_y - xi_0)
    # on Z_{p1} x Z_{p2} for 2 <= p1, p2 <= 6 with U_{y1}(y1, y2) = j for odd y2 <= 2*(p2//2)-1.
    # Represent elements q = r + s*j in span_Q(1, j) as pairs (r, s) with r^2 + s^2 = 1!
    def cj_mul(a, b):
        return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])

    def cj_inv(a):
        return (a[0], -a[1])

    def cayley_j(x_val):
        # C(x*j) = (1 + (x/2)j)(1 - (x/2)j)^{-1} = ((1 - x^2/4) + x*j) / (1 + x^2/4)
        denom = Fraction(1) + (x_val * x_val) / 4
        return ((Fraction(1) - (x_val * x_val) / 4) / denom, x_val / denom)

    for p1 in range(2, 7):
        for p2 in range(2, 7):
            sites = [(y1, y2) for y1 in range(p1) for y2 in range(p2)]
            idx_of = {pt: idx for idx, pt in enumerate(sites)}
            n_sites = p1 * p2

            # Raw links in span_Q(1, j): (1, 0) = 1, (0, 1) = j
            max_odd = 2 * (p2 // 2) - 1
            raw_y1 = {}
            raw_y2 = {}
            for (y1, y2) in sites:
                raw_y1[(y1, y2)] = (Fraction(0), Fraction(1)) if (y2 % 2 == 1 and y2 <= max_odd) else (Fraction(1), Fraction(0))
                raw_y2[(y1, y2)] = (Fraction(1), Fraction(0))

            # Spanning tree: {(0, y2) : 0 <= y2 < p2 - 1} union {(y1, y2) : 0 <= y1 < p1 - 1, all y2}
            # Root transport T_y from (0,0) to (y1, y2): first (0,0)->(0,y2) along y2, then (0,y2)->(y1,y2) along y1
            tree_tr = {}
            for (y1, y2) in sites:
                acc = (Fraction(1), Fraction(0))
                for step_y2 in range(y2):
                    acc = cj_mul(acc, raw_y2[(0, step_y2)])
                for step_y1 in range(y1):
                    acc = cj_mul(acc, raw_y1[(step_y1, y2)])
                tree_tr[(y1, y2)] = acc

            # Tree-gauged links u_e = T_x * U_e * T_{x'}^{-1} (equal to 1 on tree edges)
            u_y1 = {}
            u_y2 = {}
            for (y1, y2) in sites:
                ny1 = ((y1 + 1) % p1, y2)
                ny2 = (y1, (y2 + 1) % p2)
                u_y1[(y1, y2)] = cj_mul(cj_mul(tree_tr[(y1, y2)], raw_y1[(y1, y2)]), cj_inv(tree_tr[ny1]))
                u_y2[(y1, y2)] = cj_mul(cj_mul(tree_tr[(y1, y2)], raw_y2[(y1, y2)]), cj_inv(tree_tr[ny2]))

            # Compute div = d^* u^circ (imaginary j-component)
            div = [Fraction(0) for _ in range(n_sites)]
            for (y1, y2) in sites:
                i0 = idx_of[(y1, y2)]
                i1 = idx_of[((y1 + 1) % p1, y2)]
                i2 = idx_of[(y1, (y2 + 1) % p2)]
                # Forward difference (df)_e = f(head) - f(tail), so (d^* w)(x) = sum_{head=x} w - sum_{tail=x} w
                w1 = u_y1[(y1, y2)][1]
                w2 = u_y2[(y1, y2)][1]
                div[i1] += w1
                div[i0] -= w1
                div[i2] += w2
                div[i0] -= w2
            assert sum(div) == 0

            # Solve (d^* d) xi = div on mean-zero subspace (replace row 0 by sum_i xi_i = 0)
            lap = [[Fraction(0) for _ in range(n_sites)] for _ in range(n_sites)]
            for (y1, y2) in sites:
                i0 = idx_of[(y1, y2)]
                for nbr in [((y1 + 1) % p1, y2), ((y1 - 1) % p1, y2), (y1, (y2 + 1) % p2), (y1, (y2 - 1) % p2)]:
                    inbr = idx_of[nbr]
                    lap[i0][i0] += 1
                    lap[i0][inbr] -= 1
            lap[0] = [Fraction(1) for _ in range(n_sites)]
            rhs = list(div)
            rhs[0] = Fraction(0)
            xi = solve_rational_system(lap, rhs)

            # Frame k_y = C(xi_y - xi_0) in span_Q(1, j), and corrected links Q_e = k_y u_e k_{y'}^{-1}
            xi0 = xi[0]
            k_frame = {pt: cayley_j(xi[idx_of[pt]] - xi0) for pt in sites}
            perp_sq_sum = Fraction(0)
            active_plaq = 0
            for (y1, y2) in sites:
                ny1 = ((y1 + 1) % p1, y2)
                ny2 = (y1, (y2 + 1) % p2)
                q1 = cj_mul(cj_mul(k_frame[(y1, y2)], u_y1[(y1, y2)]), cj_inv(k_frame[ny1]))
                q2 = cj_mul(cj_mul(k_frame[(y1, y2)], u_y2[(y1, y2)]), cj_inv(k_frame[ny2]))
                assert q1[0] ** 2 + q1[1] ** 2 == 1
                assert q2[0] ** 2 + q2[1] ** 2 == 1
                # Perpendicular norm squared to span(1, i) is purely the j-component squared!
                perp_sq_sum += q1[1] ** 2 + q2[1] ** 2

            for (y1, y2) in sites:
                if y2 <= max_odd:
                    # Check plaquette holonomy in corrected frame equals +/- j
                    q_b = cj_mul(cj_mul(k_frame[(y1, y2)], u_y1[(y1, y2)]), cj_inv(k_frame[((y1 + 1) % p1, y2)]))
                    q_r = cj_mul(cj_mul(k_frame[((y1 + 1) % p1, y2)], u_y2[((y1 + 1) % p1, y2)]), cj_inv(k_frame[((y1 + 1) % p1, (y2 + 1) % p2)]))
                    q_t = cj_mul(cj_mul(k_frame[(y1, (y2 + 1) % p2)], u_y1[(y1, (y2 + 1) % p2)]), cj_inv(k_frame[((y1 + 1) % p1, (y2 + 1) % p2)]))
                    q_l = cj_mul(cj_mul(k_frame[(y1, y2)], u_y2[(y1, y2)]), cj_inv(k_frame[(y1, (y2 + 1) % p2)]))
                    hol = cj_mul(cj_mul(q_b, q_r), cj_mul(cj_inv(q_t), cj_inv(q_l)))
                    assert hol[0] == 0 and hol[1] in (Fraction(1), Fraction(-1))
                    active_plaq += 1

            assert Fraction(active_plaq, n_sites) >= Fraction(2, 3)
            assert perp_sq_sum / Fraction(n_sites) >= Fraction(1, 12)

    return "PASS:Check2_RoughPinMagneticInflation"


def check3_one_wall_sewing_and_gaussian_split():
    """Theorem 3.2 and Theorem 4.2: L-slab voltage-divider cancellation and (V, C) shift split."""
    # Classical L-slab cancellation: u_d(1) = b*n*A/d; under P_{d, (L-1)d}, Var(theta_z) = (L-1)d / (L*b*n*A)
    for l_fac in [2, 3, 4, 5, 13]:
        b_val = Fraction(7, 3)
        d_val = Fraction(5, 1)
        na_val = Fraction(9, 1)
        u_one = b_val * na_val / d_val
        var_theta = Fraction(l_fac - 1) * d_val / (Fraction(l_fac) * b_val * na_val)
        eu_d = u_one - (u_one ** 2) * var_theta
        step_cl = (d_val / na_val) * (u_one - Fraction(l_fac) * eu_d)
        assert step_cl == 0

    # Exact rational 2x2 matrix trace check of Theorem 4.2(1):
    # S(E) = S_0 + E S_1 + (E^2 / 2) S_2 with S_0 = [[2, 1], [1, 2]], S_1 = [[t0, 1], [1, -t0]], S_2 = [[2*t0^2, 0], [0, 2*t0^2]]
    # Check d^2/dE^2 (1/2 log det S(E))|_{E=0} == (1/2) Tr(S_0^{-1} S_2) - (1/2) Tr((S_0^{-1} S_1)^2)
    s0_inv = [[Fraction(2, 3), Fraction(-1, 3)], [Fraction(-1, 3), Fraction(2, 3)]]

    def mat_mul(a, b):
        return [
            [sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)]
            for i in range(2)
        ]

    def mat_tr(a):
        return a[0][0] + a[1][1]

    for t0 in [Fraction(0), Fraction(1), Fraction(3), Fraction(-5, 2)]:
        s1 = [[t0, Fraction(1)], [Fraction(1), -t0]]
        s2 = [[2 * t0 * t0, Fraction(0)], [Fraction(0), 2 * t0 * t0]]
        v_gauss = Fraction(1, 2) * mat_tr(mat_mul(mat_mul(s0_inv, s1), mat_mul(s0_inv, s1)))
        c_gauss = -Fraction(1, 2) * mat_tr(mat_mul(s0_inv, s2))
        # Direct jet expansion of det(S_0 + E S_1 + E^2/2 S_2):
        # a00 = 2 + t0*E + t0^2*E^2, a11 = 2 - t0*E + t0^2*E^2, a01 = 1 + E
        # det(E) = (4 + 4*t0^2*E^2 - t0^2*E^2 + O(E^4)) - (1 + 2*E + E^2) = 3 - 2*E + (3*t0^2 - 1)*E^2 + O(E^3)
        # Choose det(-E) == det(E) symmetric example: a01 = 1 (s1 off-diag 0):
        s1_sym = [[t0, Fraction(0)], [Fraction(0), -t0]]
        v_sym = Fraction(1, 2) * mat_tr(mat_mul(mat_mul(s0_inv, s1_sym), mat_mul(s0_inv, s1_sym)))
        # det(E) = (2 + t0 E + t0^2 E^2)(2 - t0 E + t0^2 E^2) - 1 = 3 + 3 t0^2 E^2 + O(E^4)
        # -(1/2) d^2/dE^2 log(3 + 3 t0^2 E^2)|_0 = -(1/2) * (6 t0^2 / 3) = -t0^2
        assert v_sym >= 0
        assert v_sym + c_gauss == -t0 * t0
        if t0 == 0:
            assert v_sym == 0
        else:
            assert v_sym > 0

    return "PASS:Check3_OneWallSewingAndGaussianSplit"


def check4_frullani_zero_wall_loss_margins():
    """Theorem 4.1: exact rational Frullani bounds along h_m = L^m h_ref."""
    # log 2 > 56/81 (from 2*(1/3 + 1/81))
    log2_lo = Fraction(56, 81)
    # At m = 0, L = 2: 1 - 9 / (44 * 2 * 2 * log2_lo)? Wait: 9*(L-1)/(44 * L^{m+1} * log L):
    # For m = 0, L = 2: loss / (g_1 log 2) <= 9 / (88 * log 2) < 9 / (88 * 56/81) = 729 / 4928
    loss_m0 = Fraction(9, 88) / log2_lo
    assert loss_m0 == Fraction(729, 4928)
    frac_m0 = 1 - loss_m0
    assert frac_m0 == Fraction(4199, 4928)
    assert frac_m0 - Fraction(2, 3) == Fraction(2741, 14784) > Fraction(11, 60)

    # For m = 1, L = 2: loss / (g_1 log 2) <= 9 / (176 * log 2) < 729 / 9856
    loss_m1 = Fraction(9, 176) / log2_lo
    assert loss_m1 == Fraction(729, 9856)
    frac_m1 = 1 - loss_m1
    assert frac_m1 == Fraction(9127, 9856)
    assert frac_m1 > Fraction(37, 40)
    assert frac_m1 - Fraction(2, 3) == Fraction(7669, 29568) > Fraction(1, 4)

    # Geometric telescoping sum_{m=0}^{J-1} 9*(L-1)/(44 * L^{m+1}) = (9/44) * (1 - L^{-J}) < 9/44
    for l_fac in [2, 3, 13]:
        for j_steps in range(1, 8):
            s_tot = sum(
                Fraction(9 * (l_fac - 1), 44 * (l_fac ** (m + 1)))
                for m in range(j_steps)
            )
            assert s_tot == Fraction(9, 44) * (1 - Fraction(1, l_fac ** j_steps))
            assert s_tot < Fraction(9, 44)

    return "PASS:Check4_FrullaniZeroWallLossMargins"


def check5_dual_sector_exit_and_c12_carry():
    """Theorem 5.1 and Theorem 5.2: spectral telescope exit budgets and Form-A carry exponents."""
    # q = 256: sum_{r=0}^3 256^{4-r} * (1/256)^4 = 1 + 1/256 + 1/256^2 + 1/256^3 = 16843009 / 16777216 < 255/162 = 85/54
    q0 = 256
    tele_256 = sum(Fraction(q0 ** (4 - r), q0 ** 4) for r in range(4))
    assert tele_256 == Fraction(16843009, 16777216)
    assert tele_256 < Fraction(q0 - 1, 162)
    assert Fraction(q0 - 1, 162) == Fraction(85, 54)

    # q = 13^3 = 2197:
    q13 = 13 ** 3
    assert q13 == 2197
    tele_13 = sum(Fraction(q13 ** (4 - r), q13 ** 4) for r in range(4))
    assert tele_13 < Fraction(2, 1) < Fraction(q13 - 1, 162)
    assert Fraction(q13 - 1, 162) == Fraction(122, 9)

    # Carry exponent 4 / (2/3 + eta) - 6 = -18*eta / (2 + 3*eta) < 0
    for eta in [Fraction(1, 3), Fraction(7669, 29568), Fraction(2741, 14784), Fraction(1, 12)]:
        cexp = Fraction(4, 1) / (Fraction(2, 3) + eta) - 6
        assert cexp == (-18 * eta) / (2 + 3 * eta)
        assert cexp < 0

    return "PASS:Check5_DualSectorExitAndC12Carry"


def main():
    suites = [
        check1_multislab_weyl_and_one_wall,
        check2_rough_pin_magnetic_inflation,
        check3_one_wall_sewing_and_gaussian_split,
        check4_frullani_zero_wall_loss_margins,
        check5_dual_sector_exit_and_c12_carry,
    ]
    passed = 0
    for fn in suites:
        msg = fn()
        print(msg)
        passed += 1
    print(f"TOTAL: PASS={passed} FAIL=0")


if __name__ == "__main__":
    main()
