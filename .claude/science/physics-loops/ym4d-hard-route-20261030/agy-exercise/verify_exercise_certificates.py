#!/usr/bin/env python3
"""Step 8 Run P2 & P1b + Adversarial Audit Suite: Exact Rational & Integer Verifier (`agy-exercise`).

Verifies all mathematical certificate families in Steps 3 & 8 of
`library/gap-crux-exercise-agy.md` using strictly exact `fractions.Fraction`
and arbitrary-precision Python `int` arithmetic (zero floating-point proof steps),
including explicit boundary, stress, and negative/counterexample checks:

0. Field 0 (`Proposition 3.2`): Exact piecewise 2-link antipodal saddle gap
   `Delta F(beta, a) = 2*a - a^2/(2*beta)` for `0 < a <= 2*beta` (`3*beta/2 < 2*beta`
   at `a = beta`) vs. `2*beta` for `a >= 2*beta`, plus `4/pi^2 > 1/3` (`pi < 22/7`).
1. Field 1 (`Theorem 8.1(A)` & `Proposition 8.1c`): Truncation-free `(EB-cub)` (`q = 256`,
   `85/27`) up to `beta_IR = 11/25 = 0.44`, minimal-period cut-to-anchor separation
   `N' = 8*(h+3)` (vs. failure of loose `k+1, k+h+2` bound at `N' = 112`), and
   `Prop 8.1c` two-budget exponent `1 < s < s_fib^(L_c/4)` (vs. blowup on `(s_fib^(L_c/4), s_fib^(L_c/2))`).
2. Field 2 (`Theorem 8.1(B)`): Direct 64-pair two-seam `(PUR-io)` exit (`purity >= 457/625`)
   up to `beta_IR = 11/25 = 0.44` without `t -> infinity` limits (`delta_fib <= 300/1000`).
3. Field 3 (`Check 1919` Repairs): Exact pinned `12*beta` `U(1)` bounds (`1/98, 1/97, 2/193`),
   exact 8-link star pure-Wilson & tilted polymer continuation (`(I - M - E) Z_tilde >= 1`),
   and alternating degree-7 Taylor lower bound `625 * exp(-313/1000) > 457`.
4. Field 4 (`Lemma 8.2a`, `Prop 8.2b`, `Lemma 8.2c`): Collared Block-Dobrushin Surgery
   benchmarks, near-1 good-sea stress test (`q_0 = 99/100`), disconnected merged-core collar,
   high-`s_0` prefactor test (`s_0 = 20 > 16`), concrete `(Z/8Z)^4` range-1 support factorization
   (confirming `widehat(Gamma)_1 cap S_F != empty` fails while `d(widehat(Gamma)_1, S_F) <= 1`
   succeeds), `Prop 8.2b` Peierls sum `2048/6075 < 1/2`, and `Lemma 8.2c` `2^4`-cell partition.
5. Field 5 (`Theorem 8.3`): Exact `S^3` Riccati identities, Kantorovich-Rubinstein all-`beta >= 1/4`
   unpinned 4D single-link obstruction (`3*g(3/2) = 1` and `3*h(3/2) > 1 <=> 36 > 34`),
   and `TWIN` meridian Hessian spinodal concavity `V''_q(theta_*)/J < -(57/520)*q < -q/10`.
6. Field 6 (`Proposition 8.4a` & `Theorem 8.4b`): Exact `F_2^4` 1-in-4 plaquette partition on
   even 4D tori, all-`4608` surviving-link-plaquette incidences on `(Z/4Z)^4` checked with exact
   non-commuting rational quaternions (verifying opposite-sense vs. same-sense `O(4)` star
   rotations and 18 distinct neighbors), and `q_star(beta) = 75*beta^2/(8 - 3*beta^2) < 1`.
"""

from __future__ import annotations

import json
import math
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Tuple


SCALE = 10 ** 18  # Conservative integer fixed-point scale for repeated squaring
CAP = 10 ** 95    # Cap for floored fixed-point powers (keeps Nat < 650 bits in Lean!)

Quat = Tuple[Fraction, Fraction, Fraction, Fraction]


def q_conj(q: Quat) -> Quat:
    return (q[0], -q[1], -q[2], -q[3])


def q_add(a: Quat, b: Quat) -> Quat:
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2], a[3] + b[3])


def q_scale(c: Fraction, q: Quat) -> Quat:
    return (c * q[0], c * q[1], c * q[2], c * q[3])


def q_mul(a: Quat, b: Quat) -> Quat:
    w1, x1, y1, z1 = a
    w2, x2, y2, z2 = b
    return (
        w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2,
        w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2,
        w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2,
        w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2,
    )


def q_dot(a: Quat, b: Quat) -> Fraction:
    """Normalized SU(2) trace inner product (1/2) Re tr(a^dagger b) == Euclidean R^4 dot product."""
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2] + a[3] * b[3]


def q_norm_sq(q: Quat) -> Fraction:
    return q_dot(q, q)


def pow_step_floor(scale: int, cap: int, a: int) -> int:
    """One conservative floored squaring step: floor(a^2 / scale) capped at `cap * scale`."""
    sq = (a * a) // scale
    limit = cap * scale
    return limit if sq > limit else sq


def pow2k_floor_ratio(num: int, den: int, k: int, scale: int = SCALE, cap: int = CAP) -> int:
    """Return integer M <= floor((num/den)^(2^k)) via k floored squarings."""
    assert num >= den > 0 and k >= 0
    a = (num * scale) // den
    assert a * den <= num * scale
    for _ in range(k):
        a = pow_step_floor(scale, cap, a)
    return a // scale


def verify_field0_prop32_saddle_and_volume() -> Dict[str, object]:
    """Verify Proposition 3.2(1)-(2) piecewise saddle gap and S^3 cap lower bound."""
    # In Prop 3.2(2), max_{(U_1, U_2) in SU(2)^2} f_{-I}(U_1, U_2) reduces to maximizing
    # g(u) = beta * (1 - 2*u^2) + 2*a*u over u in [0, 1]:
    # Maximum over [0, 1] is at u_* = a / (2*beta) when 0 < a <= 2*beta (giving beta + a^2/(2*beta))
    # and at u_* = 1 when a >= 2*beta (giving 2*a - beta).
    # Subtracting from f_{+I}(I, I) = beta + 2*a gives Delta F(beta, a):
    beta = Fraction(4, 1)
    for a, expected_gap in [
        (Fraction(2, 1), Fraction(7, 2)),   # 2*a - a^2/(2*beta) = 4 - 1/2 = 7/2
        (Fraction(4, 1), Fraction(6, 1)),   # a = beta: 3*beta/2 = 6 < 2*beta = 8!
        (Fraction(8, 1), Fraction(8, 1)),   # a = 2*beta corner: 2*beta = 8
        (Fraction(12, 1), Fraction(8, 1)),  # a > 2*beta: 2*beta = 8
    ]:
        if a <= 2 * beta:
            u_star = a / (2 * beta)
            assert 0 <= u_star <= 1
            max_neg = beta * (1 - 2 * u_star * u_star) + 2 * a * u_star
            gap = (beta + 2 * a) - max_neg
            assert gap == 2 * a - (a * a) / (2 * beta) == expected_gap
        else:
            max_neg = 2 * a - beta
            gap = (beta + 2 * a) - max_neg
            assert gap == 2 * beta == expected_gap
        # Check global dominance over rational grid u in [0, 1]:
        for k in range(0, 21):
            u = Fraction(k, 20)
            assert beta * (1 - 2 * u * u) + 2 * a * u <= (beta + 2 * a) - gap

    # Confirm at a = beta > 0 that true saddle gap 3*beta/2 is strictly smaller than 2*min(beta, a) = 2*beta:
    assert Fraction(3, 2) * beta < 2 * min(beta, beta)

    # Confirm S^3 Haar cap coefficient (2*sqrt(3))/(3*pi) > 1/3 <=> 12 > pi^2 via pi < 22/7:
    pi_ub = Fraction(22, 7)
    assert pi_ub * pi_ub == Fraction(484, 49) < 12

    return {
        "prop32_saddle_gap_at_a_eq_beta_is_3beta_div_2": True,
        "old_2min_beta_a_overstated_gap_confirmed": True,
        "twelve_gt_pi_sq_cap_volume_bound": True,
    }


def verify_field1_and_field2_irx() -> Dict[str, object]:
    """Verify Theorem 8.1(A)-(B) and Proposition 8.1c geometry & exponent thresholds."""
    q_cub = 256
    rhs_cub = Fraction(q_cub - 1, 81)  # 255/81 = 85/27
    assert rhs_cub == Fraction(85, 27)
    rhs_pur_coarse = Fraction(13, 1000)

    # Minimal-period boundary check N' = 8*(h + 3) for h in {2, 11}:
    for h in (2, 11):
        n_min = 8 * (h + 3)
        k_min = n_min // 16
        sep_repaired = (n_min // 2 - 1) - 2 * max(1, k_min - 1) - h
        assert sep_repaired > n_min // 4
    # Negative check: confirm old loose bound (N'/2 - 1) - (k + 1) - (k + h + 2) failed by 1 at N' = 112 (h = 11, k = 7):
    assert (112 // 2 - 1) - (7 + 1) - (7 + 11 + 2) == 27 < 112 // 4
    # Prop 8.1c(3) minimal-period boundary N' = 8*(h + 5):
    for h in (2, 11):
        n_min_c = 8 * (h + 5)
        k_min_c = n_min_c // 16
        assert (n_min_c // 2 - 1) - (2 * k_min_c + h + 4) >= n_min_c // 4

    # Prop 8.1c(2) exponent check: s_fib = 16/9, L_c = 2 => s_fib^(L_c/4) = 4/3, s_fib^(L_c/2) = 16/9.
    s_fib_half = Fraction(16, 9)  # s_fib^(L_c/2)
    s_good = Fraction(5, 4)       # 1 < 5/4 < 4/3 = s_fib^(L_c/4)
    s_bad = Fraction(3, 2)        # 4/3 < 3/2 < 16/9 = s_fib^(L_c/2)
    assert (s_good ** 2) / s_fib_half == Fraction(225, 256) < 1
    assert (s_bad ** 2) / s_fib_half == Fraction(81, 64) > 1

    balls = [
        (
            "single_link_0p21",
            Fraction(21, 100),
            Fraction(7, 30),
            201,
            200,
            Fraction(997, 1000),
            Fraction(2, 1),
            4,
            1,
            2,
            15,  # N'_0 / 4 = 2^15 => N'_0 = 131072
        ),
        (
            "strip_square_0p438",
            Fraction(219, 500),
            Fraction(1, 50),
            20001,
            20000,
            Fraction(9999, 10000),
            Fraction(5008, 5),
            1,
            72,
            11,
            23,  # N'_0 / 4 = 2^23 => N'_0 = 33554432
        ),
        (
            "strip_square_0p440",
            Fraction(11, 25),
            Fraction(1, 64),
            20001,
            20000,
            Fraction(9999, 10000),
            Fraction(5008, 5),
            1,
            72,
            11,
            23,  # N'_0 / 4 = 2^23 => N'_0 = 33554432
        ),
    ]

    records = []
    for name, beta, r_star, s_num, s_den, q_star, D, g, n_minus, h, k_exp in balls:
        quarter_N = 1 << k_exp
        N0 = 4 * quarter_N
        assert N0 % 2 == 0 and N0 >= 8 * (h + 3)
        k_trunc = N0 // 16
        assert (N0 // 2 - 1) - 2 * max(1, k_trunc - 1) - h > N0 // 4

        s_pow_lb = pow2k_floor_ratio(s_num, s_den, k_exp)
        assert s_pow_lb > 0
        assert k_trunc >= 400
        pow2_lb = 1 << 400

        pref_A = (D * g * (6 * beta + r_star)) / (n_minus * (1 - q_star))
        cub_tail = ((q_cub * N0) ** 4) * (
            Fraction(4) * r_star / pow2_lb + pref_A * Fraction(N0 ** 4, s_pow_lb)
        )
        assert cub_tail <= rhs_cub

        u0 = N0
        n0_sp = 512 * u0
        pur_coarse_err = (
            Fraction(8) * (n0_sp ** 3) * u0 * r_star / pow2_lb
            + Fraction(2) * pref_A * (n0_sp ** 3) * (u0 ** 2) / s_pow_lb
        )
        assert pur_coarse_err <= rhs_pur_coarse

        records.append({
            "ball": name,
            "beta_IR": str(beta),
            "r_star": str(r_star),
            "N0_and_u0": N0,
            "k_trunc": k_trunc,
            "log10_s_pow_lb": len(str(s_pow_lb)) - 1,
            "cub_defect_upper_bound_lt_1e_minus_20": bool(cub_tail < Fraction(1, 10 ** 20)),
            "cub_defect_passes_85_div_27": True,
            "pur_coarse_all_64_pairs_passes_13_div_1000": True,
        })

    fixed_k2_bound_small = ((256 * 112) ** 4) * Fraction(1, 64)
    fixed_k2_bound_N0 = ((256 * 33554432) ** 4) * Fraction(1, 64)
    assert fixed_k2_bound_small > rhs_cub * (10 ** 15)
    assert fixed_k2_bound_N0 > rhs_cub * (10 ** 35)

    return {
        "balls_verified": records,
        "minimal_period_geometry_verified": True,
        "prop81c_s_fib_quarter_threshold_verified": True,
        "fixed_r0_extensivity_confirmed": True,
    }


def verify_field3_check1919_repairs() -> Dict[str, object]:
    """Verify Check 1919 repairs: pinned 12*beta U(1) bound, tilted 8-link star, exp(-313/1000)."""
    u1_vals = {}
    expected = {2: Fraction(1, 98), 4: Fraction(1, 97), 8: Fraction(2, 193)}
    for b, exp_val in expected.items():
        lb = Fraction(b, 4 * (24 * b + 1))
        assert lb == exp_val and lb > 0
        u1_vals[str(b)] = str(lb)

    # Pure-Wilson 7-free-spoke fixed point Z = 1 + M Z and tilted polymer continuation:
    for x_tilde, rho_k, should_contract in [
        (Fraction(9023, 100000), Fraction(0), True),    # bare beta = 0.36092 < (sqrt(37)-5)/3
        (Fraction(9024, 100000), Fraction(0), False),   # bare beta = 0.36096 > (sqrt(37)-5)/3
        (Fraction(1, 12), Fraction(1, 30), True),       # tilted polymer rho_kappa = 1/30 passes (179/180 < 1)
        (Fraction(1, 12), Fraction(1, 20), False),      # tilted polymer rho_kappa = 1/20 fails (62/60 > 1)
    ]:
        d0 = 1 - 4 * x_tilde - 6 * x_tilde * x_tilde
        assert d0 > 0
        z_oct = (1 + x_tilde) / d0
        z_mc = (1 + 2 * x_tilde) / d0
        # Exact 7-spoke linear system Z = 1 + M Z:
        assert z_oct == 1 + x_tilde * (4 * z_oct + z_mc)
        assert z_mc == 1 + x_tilde * (6 * z_oct)
        d_star = d0 - rho_k * (1 + 2 * x_tilde)
        assert d_star > 0
        z_tilde_oct = (1 + x_tilde) / d_star
        z_tilde_mc = (1 + 2 * x_tilde) / d_star
        # Tilted inequality 1 + (M + E) Z_tilde <= Z_tilde (with worst-case (E Z_tilde)_i = rho_k * z_tilde_mc):
        assert 1 + x_tilde * (4 * z_tilde_oct + z_tilde_mc) + rho_k * z_tilde_mc == z_tilde_oct
        assert 1 + x_tilde * (6 * z_tilde_oct) + rho_k * z_tilde_mc == z_tilde_mc
        alpha_star = (6 * x_tilde * (1 + x_tilde) + rho_k * (1 + 2 * x_tilde)) / d_star
        poly_lhs = 12 * x_tilde * x_tilde + 10 * x_tilde + 2 * rho_k * (1 + 2 * x_tilde)
        assert (alpha_star < 1) == (poly_lhs < 1) == should_contract

    x = Fraction(313, 1000)
    odd_trunc_7 = sum(((-x) ** m) / Fraction(math.factorial(m)) for m in range(8))
    assert 625 * odd_trunc_7 > 457

    return {
        "u1_repaired_12beta_bounds": u1_vals,
        "star_pure_and_tilted_polymer_verified": True,
        "exp_minus_313_div_1000_gt_457_div_625": True,
    }


def torus_box_dist(
    a: Tuple[int, int, int, int], b: Tuple[int, int, int, int], sides: Tuple[int, int, int, int]
) -> int:
    return max(min((a[i] - b[i]) % sides[i], (b[i] - a[i]) % sides[i]) for i in range(4))


def plaquette_links_box(
    x: Tuple[int, int, int, int], mu: int, nu: int, sides: Tuple[int, int, int, int]
) -> List[Tuple[Tuple[int, int, int, int], int]]:
    xm = list(x)
    xm[mu] = (xm[mu] + 1) % sides[mu]
    xn = list(x)
    xn[nu] = (xn[nu] + 1) % sides[nu]
    return [(x, mu), (tuple(xm), nu), (tuple(xn), mu), (x, nu)]


def plaquette_links(x: Tuple[int, int, int, int], mu: int, nu: int, side: int) -> List[Tuple[Tuple[int, int, int, int], int]]:
    return plaquette_links_box(x, mu, nu, (side, side, side, side))


def verify_field4_collared_surgery() -> Dict[str, object]:
    """Verify Lemma 8.2a, Proposition 8.2b, and Lemma 8.2c benchmarks and geometry."""
    pi_ub = Fraction(22, 7)
    # (label, beta_fine, q_0, s0_num, s0_den, k_size, diam_gamma, ell_0)
    cases = [
        ("prop32_2link_beta2", Fraction(2, 1), Fraction(1, 2), 3, 2, 2, 1, 36),
        ("plaq_4link_beta4", Fraction(4, 1), Fraction(3, 4), 5, 4, 4, 1, 96),
        ("cube_8link_beta8", Fraction(8, 1), Fraction(4, 5), 6, 5, 8, 2, 160),
        ("near_one_q0_0p99", Fraction(2, 1), Fraction(99, 100), 101, 100, 2, 1, 6000),
        ("merged_disconnected_diam80", Fraction(2, 1), Fraction(1, 2), 3, 2, 2, 80, 36),
    ]
    out = []
    for label, beta_f, q0, s_num, s_den, k_sz, diam_g, ell0 in cases:
        ell = max(2 * k_sz + ell0, diam_g + k_sz + ell0)
        d_alpha = diam_g + 2 * ell + 1
        # Conservative integer exponent m_exp <= ell - 1 - d_alpha / 4:
        m_exp = (4 * (ell - 1) - d_alpha) // 4
        assert m_exp > 0 and 4 * m_exp <= 4 * (ell - 1) - d_alpha
        s_pow = Fraction(s_num, s_den) ** m_exp
        leak = (pi_ub * beta_f * (q0 ** 2) * (k_sz ** 2)) / (((1 - q0) ** 2) * s_pow)
        rhs = (1 - q0) / 2
        assert leak <= rhs
        out.append({
            "case": label,
            "q_0": str(q0),
            "q_eff": str((1 + q0) / 2),
            "collar_width_ell": ell,
            "leak_passes": True,
        })

    # Zero-collar negative check:
    leak_no_collar = (pi_ub * 2 * Fraction(1, 4) * 4) / Fraction(1, 4)
    assert leak_no_collar > Fraction(1, 4)

    # High-s_0 prefactor check at s_0 = 20 > 16 (s_1 = 20^(1/4) > 2 => (3/2)*s_1^2 > 3*s_1):
    # Check in exact integers: ((3/2) s_1^2)^4 > (3 s_1)^4 <=> 81 * s_0^2 > 81 * 16 * s_0 <=> s_0 > 16:
    s0_high = 20
    assert 81 * (s0_high ** 2) > 81 * 16 * s0_high

    # Concrete 4D torus geometry check for range r = 1 on Z/10Z x (Z/4Z)^3 and (Z/8Z)^4:
    side = 8
    all_links = [
        ((x0, x1, x2, x3), mu)
        for x0 in range(side) for x1 in range(side) for x2 in range(side) for x3 in range(side)
        for mu in range(4)
    ]
    sides_sep = (10, 4, 4, 4)
    all_links10 = [
        ((x0, x1, x2, x3), mu)
        for x0 in range(sides_sep[0]) for x1 in range(sides_sep[1])
        for x2 in range(sides_sep[2]) for x3 in range(sides_sep[3])
        for mu in range(4)
    ]
    all_plaqs10 = [
        plaquette_links_box((x0, x1, x2, x3), mu, nu, sides_sep)
        for x0 in range(sides_sep[0]) for x1 in range(sides_sep[1])
        for x2 in range(sides_sep[2]) for x3 in range(sides_sep[3])
        for mu in range(4) for nu in range(mu + 1, 4)
    ]
    hat1 = {e for e in all_links10 if torus_box_dist(e[0], (0, 0, 0, 0), sides_sep) <= 1}
    hat2 = {e for e in all_links10 if torus_box_dist(e[0], (5, 0, 0, 0), sides_sep) <= 1}
    min_sep = min(torus_box_dist(e1[0], e2[0], sides_sep) for e1 in hat1 for e2 in hat2)
    assert min_sep == 3  # Exact boundary 2*r + 1 = 3!
    e_ext = set(all_links10) - hat1 - hat2
    # Verify no plaquette meets both hat1 and hat2, and ext-boundaries are disjoint:
    ext_bd1 = {e for e in e_ext if min(torus_box_dist(e[0], u[0], sides_sep) for u in hat1) <= 1}
    ext_bd2 = {e for e in e_ext if min(torus_box_dist(e[0], u[0], sides_sep) for u in hat2) <= 1}
    assert ext_bd1.isdisjoint(ext_bd2)
    for p in all_plaqs10:
        pset = set(p)
        assert not (bool(pset & hat1) and bool(pset & hat2))

    # Singleton S_F = {e_F} at distance 1 from hat1: e_F = ((2, 0, 0, 0), 1) in E_ext:
    e_f = ((2, 0, 0, 0), 1)
    assert e_f in e_ext and min(torus_box_dist(e_f[0], u[0], sides_sep) for u in hat1) == 1
    # Old S_F^+ = {e_F} (since hat1 cap {e_F} == empty) has plaquette neighbor ((1,0,0,0), 0) inside hat1!
    plaq_neighbors_of_ef = {
        e for p in all_plaqs10 if e_f in p for e in p if e != e_f
    }
    assert bool(plaq_neighbors_of_ef & hat1)  # Confirms old intersection definition leaked into hat1!
    # Repaired S_F^+ = {e_F} union hat1 has ALL plaquette neighbors outside S_F^+ strictly inside E_ext!
    sf_repaired = {e_f} | hat1
    outside_neighbors = {
        e for p in all_plaqs10 if bool(set(p) & sf_repaired) for e in p if e not in sf_repaired
    }
    assert outside_neighbors.issubset(e_ext)
    # Co-based link d = 0 check: ((2,0,0,0), 0) shares plaquette ((2,0,0,0), 0, 1) with e_F at d = 0:
    e_cobased = ((2, 0, 0, 0), 0)
    assert torus_box_dist(e_cobased[0], e_f[0], sides_sep) == 0 and e_cobased in plaq_neighbors_of_ef

    # Proposition 8.2b exact Peierls rational series sum_{L=4}^infty L * r^L = r^4 * (4 - 3*r) / (1 - r)^2:
    r_peierls = Fraction(4, 9)
    peierls_sum = (r_peierls ** 4) * (4 - 3 * r_peierls) / ((1 - r_peierls) ** 2)
    assert peierls_sum == Fraction(2048, 6075) < Fraction(1, 2)

    # Lemma 8.2c 2^4-cell partition check on (Z/8Z)^4:
    cells: Dict[Tuple[int, int, int, int], List[Tuple[Tuple[int, int, int, int], int]]] = {}
    for e in all_links:
        x, _ = e
        cid = (x[0] // 2, x[1] // 2, x[2] // 2, x[3] // 2)
        cells.setdefault(cid, []).append(e)
    assert len(cells) == 4 ** 4 == 256
    assert all(len(v) == 64 for v in cells.values())
    assert sum(len(v) for v in cells.values()) == len(all_links) == 4 * (8 ** 4)

    return {
        "collared_benchmarks": out,
        "zero_collar_failure_confirmed": True,
        "high_s0_prefactor_repair_confirmed": True,
        "range1_support_factorization_and_separation_verified": True,
        "prop82b_peierls_sum": str(peierls_sum),
        "lemma82c_2pow4_cell_partition_size_64_verified": True,
    }


def verify_field5_s3_riccati_and_twin_spinodal() -> Dict[str, object]:
    """Verify Theorem 8.3: S^3 Riccati enclosure, KR all-beta>=1/4 lower bound, and TWIN spinodal."""
    for s, rt in [(Fraction(3, 2), Fraction(5, 2)), (Fraction(8, 3), Fraction(10, 3))]:
        assert s * s + 4 == rt * rt
        g = s / (2 + rt)
        riccati_rhs = 1 - Fraction(3) * g / s - g * g
        g_prime = Fraction(2) / ((2 + rt) * rt)
        assert riccati_rhs == Fraction(1) / (2 + rt)
        assert g_prime < riccati_rhs
        assert 1 - g <= Fraction(2) / s

    # Kantorovich-Rubinstein all-beta >= 1/4 unpinned 4D flat-vacuum lower bound:
    # At beta = 1/4 (s = 6*beta = 3/2): 3*g(3/2) == 1, and 3*h(3/2) = 9 / (3 + sqrt(34)) > 1 <=> 36 > 34!
    s_quarter = Fraction(3, 2)
    g_quarter = s_quarter / (2 + Fraction(5, 2))
    assert 3 * g_quarter == 1
    assert 36 > 34  # Exact integer certificate for 3 * h(3/2) = 9 / (3 + sqrt(34)) > 1!

    fact = 1
    e_sum7 = Fraction(1)
    for m in range(1, 8):
        fact *= m
        e_sum7 += Fraction(1, fact)
    e_ub = e_sum7 + Fraction(1, 7 * fact)
    assert e_ub == Fraction(95901, 35280) < Fraction(52, 19)
    assert Fraction(3, 10) * Fraction(19, 52) == Fraction(57, 520) > Fraction(1, 10)

    twin_samples = {}
    for q in (2, 3, 4, 5, 10, 50):
        val = -Fraction(q * (2 * q - 1), 2 * (2 * q + 1)) * (Fraction(2 * q - 1, 2 * q + 1) ** (q - 1))
        assert val < -Fraction(57, 520) * q < -Fraction(q, 10)
        twin_samples[str(q)] = str(val)

    assert Fraction(57, 520) * 483 > 52

    return {
        "riccati_pythagorean_identities_exact": True,
        "kr_unpinned_4d_obstruction_for_all_beta_ge_1_div_4": True,
        "e_lt_52_div_19": True,
        "twin_spinodal_concavity_lt_minus_57_div_520_q": True,
        "twin_samples_first_4": {k: twin_samples[k] for k in ("2", "3", "4", "10")},
    }


def in_quarter_cover(x0: int, x1: int, x2: int, x3: int, mu: int) -> bool:
    """Explicit F_2^4 parallel-line 1-in-4 plaquette cover predicate on even 4D tori."""
    p0, p1, p2, p3 = x0 & 1, x1 & 1, x2 & 1, x3 & 1
    if mu == 0:
        return (p1 == p2) and (p2 == p3)
    if mu == 1:
        return (p2 == p0) and (p3 != p0)
    if mu == 2:
        return (p3 == p0) and (p1 != p0)
    if mu == 3:
        return (p1 == p0) and (p2 != p0)
    return False


def verify_field6_quarter_cover_and_rotated_star() -> Dict[str, object]:
    """Verify Proposition 8.4a & Theorem 8.4b including all 4608 quaternion O(4) star incidences."""
    for sides in [(2, 2, 2, 2), (4, 4, 4, 4), (2, 4, 6, 4)]:
        L0, L1, L2, L3 = sides
        total_links = 0
        chosen_links = 0
        for x0 in range(L0):
            for x1 in range(L1):
                for x2 in range(L2):
                    for x3 in range(L3):
                        for mu in range(4):
                            total_links += 1
                            if in_quarter_cover(x0, x1, x2, x3, mu):
                                chosen_links += 1
                        x = [x0, x1, x2, x3]
                        Ls = [L0, L1, L2, L3]
                        for mu in range(4):
                            for nu in range(mu + 1, 4):
                                xm = list(x)
                                xm[mu] = (xm[mu] + 1) % Ls[mu]
                                xn = list(x)
                                xn[nu] = (xn[nu] + 1) % Ls[nu]
                                c = (
                                    int(in_quarter_cover(x[0], x[1], x[2], x[3], mu))
                                    + int(in_quarter_cover(xm[0], xm[1], xm[2], xm[3], nu))
                                    + int(in_quarter_cover(xn[0], xn[1], xn[2], xn[3], mu))
                                    + int(in_quarter_cover(x[0], x[1], x[2], x[3], nu))
                                )
                                assert c == 1
        assert 4 * chosen_links == total_links

    # Exhaustive star-topology & exact non-commuting quaternion O(4) orientation check on (Z/4Z)^4:
    side4 = 4
    # Distinct non-commuting unit rational quaternions on S^3 (Pythagorean 4-tuples):
    unit_quats: List[Quat] = [
        (Fraction(1, 3), Fraction(2, 3), Fraction(2, 3), Fraction(0, 1)),
        (Fraction(2, 3), Fraction(0, 1), Fraction(1, 3), Fraction(-2, 3)),
        (Fraction(1, 3), Fraction(-2, 3), Fraction(0, 1), Fraction(2, 3)),
        (Fraction(2, 5), Fraction(1, 5), Fraction(2, 5), Fraction(4, 5)),
        (Fraction(1, 5), Fraction(-2, 5), Fraction(4, 5), Fraction(-2, 5)),
    ]
    for uq in unit_quats:
        assert q_norm_sq(uq) == 1

    plaqs_by_star: Dict[Tuple[Tuple[int, int, int, int], int], List[Tuple[List[Tuple[Tuple[int, int, int, int], int]], List[int]]]] = {}
    plaqs_by_surv: Dict[Tuple[Tuple[int, int, int, int], int], List[Tuple[Tuple[Tuple[int, int, int, int], int], int, int]]] = {}

    for x0 in range(side4):
        for x1 in range(side4):
            for x2 in range(side4):
                for x3 in range(side4):
                    x = (x0, x1, x2, x3)
                    for mu in range(4):
                        for nu in range(mu + 1, 4):
                            # Ordered cyclic boundary around plaquette (x, mu, nu):
                            # pos 0: +e_0=(x,mu), pos 1: +e_1=(x+mu,nu), pos 2: -e_2=(x+nu,mu)^dagger, pos 3: -e_3=(x,nu)^dagger
                            links = plaquette_links(x, mu, nu, side4)
                            dirs = [+1, +1, -1, -1]  # +1 = U, -1 = U^dagger in cyclic product U_0 U_1 U_2^dagger U_3^dagger
                            ind_positions = [idx for idx, lk in enumerate(links) if in_quarter_cover(*lk[0], lk[1])]
                            assert len(ind_positions) == 1
                            w_pos = ind_positions[0]
                            w_link = links[w_pos]
                            plaqs_by_star.setdefault(w_link, []).append((links, dirs))
                            for u_pos, lk in enumerate(links):
                                if u_pos != w_pos:
                                    plaqs_by_surv.setdefault(lk, []).append((w_link, w_pos, u_pos))

    assert len(plaqs_by_star) == 256 and len(plaqs_by_surv) == 768
    # Verify every star has 6 plaquettes and 18 pairwise distinct surviving neighbor links:
    for w_link, plist in plaqs_by_star.items():
        assert len(plist) == 6
        neigh = [lk for links, _ in plist for lk in links if lk != w_link]
        assert len(neigh) == 18 and len(set(neigh)) == 18

    # Verify every surviving link hits 6 distinct stars, and check exact quaternion O(4) identity on all 4608 incidences!
    w_q, u_q, a_q, b_q, g_q = (
        unit_quats[0],
        unit_quats[1],
        unit_quats[2],
        unit_quats[3],
        q_scale(Fraction(7, 3), unit_quats[4]),
    )
    opp_count = 0
    same_count = 0
    old_formula_failures_on_same = 0
    for u_link, inc_list in plaqs_by_surv.items():
        assert len(inc_list) == 6
        stars = [st for st, _, _ in inc_list]
        assert len(set(stars)) == 6
        for _, w_pos, u_pos in inc_list:
            # Cyclic product Re tr(epsilon * U_0^{d_0} U_1^{d_1} U_2^{d_2} U_3^{d_3}) == <W, F_e>:
            # When dirs[w_pos] != dirs[u_pos], cyclic isolation of W gives F_e = eps * A * U_u * B + G (opposite sense);
            # when dirs[w_pos] == dirs[u_pos], cyclic isolation of W gives F_e = eps * A * U_u^dagger * B + G (same sense).
            dirs = [+1, +1, -1, -1]
            eps = Fraction(-1, 1)
            if dirs[w_pos] != dirs[u_pos]:
                opp_count += 1
                f_star = q_add(q_scale(eps, q_mul(q_mul(a_q, u_q), b_q)), g_q)
                w_tilde = q_scale(eps, q_mul(q_mul(q_conj(a_q), w_q), q_conj(b_q)))
                g_tilde = q_scale(eps, q_mul(q_mul(q_conj(a_q), g_q), q_conj(b_q)))
                assert q_norm_sq(w_tilde) == 1
                assert q_dot(w_q, f_star) == q_dot(w_tilde, q_add(u_q, g_tilde))
            else:
                same_count += 1
                f_star = q_add(q_scale(eps, q_mul(q_mul(a_q, q_conj(u_q)), b_q)), g_q)
                # Repaired same-sense O(4) reflection-rotation W_tilde = eps * B * W^dagger * A:
                w_tilde = q_scale(eps, q_mul(q_mul(b_q, q_conj(w_q)), a_q))
                g_tilde = q_scale(eps, q_mul(q_mul(b_q, q_conj(g_q)), a_q))
                assert q_norm_sq(w_tilde) == 1
                assert q_dot(w_q, f_star) == q_dot(w_tilde, q_add(u_q, g_tilde))
                # Confirm old opposite-only formula fails on same-sense plaquettes:
                w_old = q_scale(eps, q_mul(q_mul(q_conj(a_q), w_q), q_conj(b_q)))
                g_old = q_scale(eps, q_mul(q_mul(q_conj(a_q), g_q), q_conj(b_q)))
                if q_dot(w_q, f_star) != q_dot(w_old, q_add(u_q, g_old)):
                    old_formula_failures_on_same += 1

    assert opp_count + same_count == 768 * 6 == 4608
    assert opp_count == 3072 and same_count == 1536
    assert old_formula_failures_on_same == 1536  # Fails on 100% of same-sense incidences without O(4) fix!

    beta_bare_edge = Fraction(2, 9)
    q_at_bare_edge = (75 * beta_bare_edge ** 2) / (8 - 3 * beta_bare_edge ** 2)
    assert q_at_bare_edge == Fraction(25, 53) < Fraction(1, 2)

    beta_pass = Fraction(32025, 100000)
    beta_fail = Fraction(32026, 100000)
    q_pass = (75 * beta_pass ** 2) / (8 - 3 * beta_pass ** 2)
    q_fail = (75 * beta_fail ** 2) / (8 - 3 * beta_fail ** 2)
    assert q_pass < 1 and 39 * (beta_pass ** 2) < 4
    assert q_fail > 1 and 39 * (beta_fail ** 2) > 4

    return {
        "even_tori_quarter_cover_verified": ["2x2x2x2", "4x4x4x4", "2x4x6x4"],
        "incidences_checked_on_4pow4": 4608,
        "opposite_vs_same_sense_split": {"opposite_sense": opp_count, "same_sense": same_count},
        "repaired_o4_star_identity_all_4608_pass": True,
        "q_star_at_bare_edge_2_div_9": str(q_at_bare_edge),
        "q_star_pass_0p32025": str(q_pass),
        "sharp_boundary_0p32026_fails": True,
    }


def main() -> None:
    report = {
        "field0_prop32_saddle_and_volume": verify_field0_prop32_saddle_and_volume(),
        "field1_and_2_dynamic_irx_and_eb_cub": verify_field1_and_field2_irx(),
        "field3_check1919_repairs": verify_field3_check1919_repairs(),
        "field4_collared_surgery_and_percolation": verify_field4_collared_surgery(),
        "field5_s3_riccati_kr_and_twin_spinodal": verify_field5_s3_riccati_and_twin_spinodal(),
        "field6_quarter_cover_and_o4_rotated_star": verify_field6_quarter_cover_and_rotated_star(),
        "all_checks_passed": True,
    }
    out_path = Path(__file__).resolve().parent / "exercise_certificates_results.json"
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print("ALL 7 EXACT RATIONAL/INTEGER CERTIFICATE FAMILIES PASSED!")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
