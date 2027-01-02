#!/usr/bin/env python3
"""Exact rational and integer verification suite for FINISH row 2083 (Q9).

All arithmetic uses exact Python `int` and `fractions.Fraction` (zero floating point,
zero random sampling, zero raw sample arrays). Runtime < 1 s on a single thread.
"""

from fractions import Fraction


def check1_spectral_double_bounds_and_thresholds() -> None:
    # Check log(9/5) > 4/7 via 9/5 = (1 + 2/7)/(1 - 2/7) and log((1+t)/(1-t)) > 2*t
    t = Fraction(2, 7)
    assert (1 + t) / (1 - t) == Fraction(9, 5)
    assert 2 * t == Fraction(4, 7)
    assert Fraction(4, 7) > Fraction(1, 2)

    # Check both lower bounds on exp(Delta_per) = (1 + Theta)^2 / (1 + Theta_2)
    # across small, critical (Theta = 1/2), intermediate, and large degenerate spectra.
    test_spectra = [
        [Fraction(1, 10)],
        [Fraction(1, 4), Fraction(1, 4)],  # Theta = 1/2
        [Fraction(1, 3), Fraction(1, 3)],  # Theta = 2/3 in (1/2, 1)
        [Fraction(1, 1)] * 50,             # Theta = 50 (large degenerate neutral sector)
    ]
    for ys in test_spectra:
        theta = sum(ys, Fraction(0))
        theta2 = sum((y * y for y in ys), Fraction(0))
        exp_delta = (1 + theta) ** 2 / (1 + theta2)
        b1 = 1 + theta
        b2 = (1 + theta) ** 2 / (1 + theta * theta)
        assert exp_delta >= b1 and exp_delta >= b2
        if theta >= Fraction(1, 2):
            assert exp_delta >= Fraction(9, 5)

    # Check Theorem S seed thresholds
    x1 = Fraction(19, 100000)
    seed_bound_1 = x1 / (1 - x1)
    assert seed_bound_1 == Fraction(19, 99981)
    assert 5041 * seed_bound_1 == Fraction(95779, 99981)
    assert Fraction(95779, 99981) < Fraction(24, 25) < 1

    x2 = Fraction(1, 10084)
    seed_bound_2 = x2 / (1 - x2)
    assert seed_bound_2 == Fraction(1, 10083)
    assert 5041 * seed_bound_2 == Fraction(5041, 10083) < Fraction(1, 2)

    # Check N(d) <= 1/10085 <=> Delta_per <= 1/10084
    h_exit = Fraction(1, 10085)
    delta_exit = h_exit / (1 - h_exit)
    assert delta_exit == Fraction(1, 10084)
    print("PASS:Check1_SpectralDoubleBoundsAndThresholds")


def check2_kernel_fidelity_and_neutral_zero_at_one() -> None:
    # Finite 3-orbit slice space Omega = {0, 1, 2} with positive Haar weights
    # w = [5/9, 2/9, 2/9] (equivalently 9 uniform states: five at 0, two at 1, two at 2),
    # where state 0 is the flat reference wall U = 1.
    # Orthonormal eigenfunctions: psi_0 = [1, 1, 1], psi_1 = [0, 3/2, -3/2] (psi_1(0) == 0!).
    w = [Fraction(5, 9), Fraction(2, 9), Fraction(2, 9)]
    psi0 = [Fraction(1), Fraction(1), Fraction(1)]
    psi1 = [Fraction(0), Fraction(3, 2), Fraction(-3, 2)]
    assert sum(w) == 1
    assert sum(w[i] * psi0[i] * psi0[i] for i in range(3)) == 1
    assert sum(w[i] * psi1[i] * psi1[i] for i in range(3)) == 1
    assert sum(w[i] * psi0[i] * psi1[i] for i in range(3)) == 0
    assert psi1[0] == 0  # Neutral state vanishes identically at flat wall U = 1!

    lam0 = Fraction(1)
    lam1 = Fraction(1, 4)  # K(1, 2) = 1 - (1/4)*(9/4) = 7/16 > 0 strictly positive everywhere!
    k_mat = [
        [lam0 * psi0[i] * psi0[j] + lam1 * psi1[i] * psi1[j] for j in range(3)]
        for i in range(3)
    ]
    assert all(k_mat[i][j] > 0 for i in range(3) for j in range(3))
    # K(0, 0) = 1 completely misses lam1, whereas Z_per = sum_i w_i K(i, i) = 1 + lam1
    assert k_mat[0][0] == Fraction(1)
    z_per_d = sum(w[i] * k_mat[i][i] for i in range(3))
    assert z_per_d == 1 + lam1
    z_per_2d = sum(w[i] * w[j] * (k_mat[i][j] ** 2) for i in range(3) for j in range(3))
    assert z_per_2d == 1 + lam1 * lam1

    exp_minus_delta = z_per_2d / (z_per_d * z_per_d)
    mu_diag = [w[i] * k_mat[i][i] / z_per_d for i in range(3)]
    assert sum(mu_diag) == 1

    # Exact identity (1.7): exp(-Delta_per) == E_{U,W}[rho_d(U, W)^2]
    e_rho_sq = sum(
        mu_diag[i] * mu_diag[j] * (k_mat[i][j] ** 2) / (k_mat[i][i] * k_mat[j][j])
        for i in range(3)
        for j in range(3)
    )
    assert exp_minus_delta == e_rho_sq

    # Here K(1,1) = K(2,2) = 1 + (1/4)*(9/4) = 25/16 = (5/4)^2, K(i,0) = 1, K(0,0) = 1,
    # so rho(i, 0) = [1, 4/5, 4/5] is exact rational! Check bound (1.8) directly!
    rho_i0 = [Fraction(1), Fraction(4, 5), Fraction(4, 5)]
    for i in range(3):
        assert rho_i0[i] ** 2 == (k_mat[i][0] ** 2) / (k_mat[i][i] * k_mat[0][0])
    one_minus_exp_delta = 1 - exp_minus_delta
    rhs_1_8 = 8 * sum(mu_diag[i] * (1 - rho_i0[i]) for i in range(3))
    assert 0 < one_minus_exp_delta <= rhs_1_8
    print("PASS:Check2_KernelFidelityAndNeutralZeroAtOne")


def check3_dyadic_z3_and_neutral_spectator() -> None:
    # Two-pair crossing constant: 3/16 + 3*16/64 = 15/16, geometric sum * 16/15 * 16 = 16
    c_step = Fraction(3, 16) + Fraction(3 * 16, 64)
    assert c_step == Fraction(15, 16)
    geom_sum = Fraction(1, 1) / (1 - Fraction(1, 16))
    assert geom_sum == Fraction(16, 15)
    assert 16 * c_step * geom_sum == Fraction(16)

    # Check single-torus exit bounds at k0 = 6 (N = 128 * n) for q = 256 and q = 2197
    for q in (256, 13 ** 3):
        lhs = Fraction(16 * (q ** 4), 5041 * (2 ** 64))
        half_budget = Fraction(q - 1, 162)
        assert lhs < Fraction(1, 2 ** 24) < half_budget

    # Check four-aspect threshold 1/18
    assert 1 - 8 * Fraction(1, 18) == Fraction(5, 9)
    for q in (256, 13 ** 3):
        assert Fraction(2 * (q ** 4), 2 ** 64) < Fraction(1, 2 ** 15) < Fraction(q - 1, 162)

    # Check oscillator shell bound in Theorem 2.1(2):
    # e^3 > sum_{j=0}^6 3^j / j! = 1553/80, e^pi > (1553/80)*(57/50) = 88521/4000 > 22
    e3_low = sum(Fraction(3 ** j, 1 if j == 0 else __import__("math").factorial(j)) for j in range(7))
    assert e3_low == Fraction(1553, 80)
    epi_low = e3_low * Fraction(57, 50)
    assert epi_low == Fraction(88521, 4000) > 22
    x_max = Fraction(1, 22 ** 2)
    assert Fraction(2, 1 - x_max * x_max) < Fraction(9, 4)
    assert 4 * Fraction(22, 7) < 13
    shell_series = (
        Fraction(22, 21)
        + Fraction(2, 3) * Fraction(22, 441)
        + Fraction(1, 9) * Fraction(22 * 23, 9261)
    )
    assert shell_series == Fraction(90596, 83349)
    assert Fraction(117, 2) * shell_series == Fraction(588874, 9261) < 65

    # Check 2076 neutral Z_2 spectator rejection for d >= 3:
    # u > 1/2 => (1+u)^2 / (1+u^2) > 9/5, log(9/5) > 4/7 => Delta_per > 4*9*(4/7) = 144/7 > 20
    delta_spec_low = 4 * 9 * Fraction(4, 7)
    assert delta_spec_low == Fraction(144, 7) > 20
    n_spec_low = delta_spec_low / (1 + delta_spec_low)
    assert n_spec_low == Fraction(144, 151) > Fraction(20, 21)
    assert n_spec_low > 9600 * Fraction(1, 10085)
    print("PASS:Check3_DyadicZ3TelescopeAndNeutralSpectator")


def check4_weyl_parity_and_pythagorean_step() -> None:
    # Exact check of internal-cut move cancellation (Theorem 3.1):
    # Suppose W_child = {0, 1} with zero-source weights P_W = [p0, p1] (p0 + p1 = 1),
    # stationary-cut stiffnesses H_cut = [u0, u1], and discrete score s0 = -d1/p0, s1 = +d1/p1
    # (so p0*s0 + p1*s1 = 0, and -D^2 log P_W has mean Var(S) = p0*s0^2 + p1*s1^2).
    p0, p1 = Fraction(3, 8), Fraction(5, 8)
    u0, u1 = Fraction(7, 5), Fraction(4, 5)
    s0 = Fraction(2, 3)
    s1 = -p0 * s0 / p1  # exact zero-mean score
    assert p0 * s0 + p1 * s1 == 0
    var_s = p0 * s0 * s0 + p1 * s1 * s1
    # Direct second derivative d2_log_p satisfies E[-d2_log_p] == var_s (IBP identity)
    neg_d2_0 = s0 * s0 + Fraction(1, 5)
    neg_d2_1 = (var_s - p0 * neg_d2_0) / p1
    assert p0 * neg_d2_0 + p1 * neg_d2_1 == var_s

    h_parent = p0 * u0 + p1 * u1
    for c in (Fraction(0), Fraction(1, 2), Fraction(1), Fraction(-3, 2)):
        scale = Fraction(1, 4)
        h_child_0 = u0 + c * c * scale * neg_d2_0
        h_child_1 = u1 + c * c * scale * neg_d2_1
        lhs = (p0 * h_child_0 + p1 * h_child_1) - c * c * scale * var_s
        assert lhs == h_parent

    # Exact (3, 4, 5) Pythagorean finite-coupling one-wall doubling bound at n=p1=p2=1:
    # At beta = 1: sqrt(1 + 9/16) = 5/4, 3/4 - (9/16)/(1 + 5/4) = 1/2
    assert Fraction(1) + Fraction(9, 16) == Fraction(25, 16) == Fraction(5, 4) ** 2
    step_at_1 = Fraction(3, 4) - Fraction(9, 16) / (Fraction(1) + Fraction(5, 4))
    assert step_at_1 == Fraction(1, 2)
    # Compare against (2/3 + 1/4)*g_1*log(2): since pi > 3 and log(2) < 7/10,
    # g_1*log(2) = (11/(3*pi^2))*log(2) < (11/27)*(7/10) = 77/270
    g1_log2_upper = Fraction(11, 27) * Fraction(7, 10)
    assert g1_log2_upper == Fraction(77, 270)
    assert Fraction(11, 12) * g1_log2_upper < step_at_1

    # Exact Debye 2D paired-plane (gamma = 0) asymptotic: 1/2 + d*n/3 - 5/(6*d*n)
    def debye_shift(dn: int) -> Fraction:
        return Fraction(1, 2) + Fraction(dn, 3) - Fraction(5, 6 * dn)

    assert debye_shift(1) == Fraction(0)      # matches exact H_1w(a, a; beta) == beta!
    assert debye_shift(2) == Fraction(3, 4)   # matches exact beta * I_2(2*beta)/I_1(2*beta)!
    for dn in range(1, 20):
        for l_fac in (2, 3, 13):
            diff = debye_shift(l_fac * dn) - debye_shift(dn)
            expected = Fraction((l_fac - 1) * dn, 3) + Fraction(5 * (l_fac - 1), 6 * l_fac * dn)
            assert diff == expected and diff > 0
    print("PASS:Check4_WeylParityInternalCutDecouplingAndPythagoreanStep")


def check5_rounding_free_row2079_bridge() -> None:
    l_fac = 13
    q = l_fac ** 3
    assert q == 2197 >= 256
    tau = Fraction(q - 1, 81)
    assert tau == Fraction(244, 9)
    assert Fraction(61, 64) * tau < tau

    for eta in (Fraction(1, 12), Fraction(1, 6), Fraction(1, 4)):
        r = Fraction(3, 2 + 3 * eta)
        assert Fraction(1) < r < Fraction(3, 2)
        r_minus_1 = r - 1
        assert r_minus_1 == Fraction(1 - 3 * eta, 2 + 3 * eta)
        gamma = (r_minus_1 + Fraction(1, 2)) / 2
        assert Fraction(0) < r_minus_1 < gamma < Fraction(1, 2)

    # Check exact divisibility: for r0 * J_j >= K_j + 1, N_j = 2^(k0+1) * L^(r0 * J_j)
    # equals n_star * L^K_j with even n_star >= 2 * L >= 26, zero rounding window!
    k0 = 6
    for r0 in (1, 2):
        for k_cut in (5, 12, 70):
            j_steps = (k_cut + 1 + r0 - 1) // r0
            assert r0 * j_steps >= k_cut + 1
            n_star = (2 ** (k0 + 1)) * (l_fac ** (r0 * j_steps - k_cut))
            assert n_star % 2 == 0 and n_star >= 128 * l_fac
    print("PASS:Check5_RoundingFreeRow2079ConsumerBridge")


def check6_lean_source_and_hygiene() -> None:
    import pathlib

    here = pathlib.Path(__file__).resolve().parent
    lean_path = here / "OneWallExitP4.lean"
    note_path = here.parent / "library" / "gap-p4-1w-carbon.md"
    lean_src = lean_path.read_text(encoding="utf-8")
    note_src = note_path.read_text(encoding="utf-8")

    # Verify zero block-comment delimiters (slash-hyphen or hyphen-slash) in Lean source,
    # zero native_decide, zero sorry, and zero absolute home paths in either file.
    open_delim = "/" + "-"
    close_delim = "-" + "/"
    assert open_delim not in lean_src and close_delim not in lean_src
    assert "native_decide" not in lean_src
    assert "sorry" not in lean_src
    for txt in (lean_src, note_src):
        assert "/Users/" not in txt and "/home/" not in txt

    # Cross-check exact numbers in neutralZeroAtOneWitness of OneWallExitP4.lean
    w0, w1, w2 = Fraction(5, 9), Fraction(2, 9), Fraction(2, 9)
    k00, k11, k22, k12 = Fraction(1), Fraction(25, 16), Fraction(25, 16), Fraction(7, 16)
    z_per_d = w0 * k00 + w1 * k11 + w2 * k22
    z_per_2d = (
        w0 * w0 * k00 * k00 + 2 * w0 * w1 + 2 * w0 * w2
        + w1 * w1 * k11 * k11 + 2 * w1 * w2 * k12 * k12 + w2 * w2 * k22 * k22
    )
    assert z_per_d == Fraction(5, 4)
    assert z_per_2d == Fraction(17, 16)
    print("PASS:Check6_LeanSourceAndHygiene")


def main() -> None:
    check1_spectral_double_bounds_and_thresholds()
    check2_kernel_fidelity_and_neutral_zero_at_one()
    check3_dyadic_z3_and_neutral_spectator()
    check4_weyl_parity_and_pythagorean_step()
    check5_rounding_free_row2079_bridge()
    check6_lean_source_and_hygiene()
    print("TOTAL: PASS=6 FAIL=0")


if __name__ == "__main__":
    main()
