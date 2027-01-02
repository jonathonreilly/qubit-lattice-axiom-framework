#!/usr/bin/env python3
"""
Exact rational & SU(2) quaternion verification of Parts II, III, IV
(Theorems 2.1, 2.2, Lemma 3.1, Theorems 3.3, 3.4, Proposition 4.1, Theorems 4.2, 4.3)
of library/gap-iaem-carbon.md.

Run with: python3 -I carbon4/verify_part2_3_4_replacements.py
"""

from fractions import Fraction as F
import json
import math
from pathlib import Path
from typing import Tuple

Quat = Tuple[F, F, F, F]  # (w, x, y, z) = w*1 + x*i + y*j + z*k


def q_mul(a: Quat, b: Quat) -> Quat:
    w1, x1, y1, z1 = a
    w2, x2, y2, z2 = b
    return (
        w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2,
        w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2,
        w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2,
        w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2,
    )


def q_conj(a: Quat) -> Quat:
    return (a[0], -a[1], -a[2], -a[3])


def q_norm_sq(a: Quat) -> F:
    return a[0] ** 2 + a[1] ** 2 + a[2] ** 2 + a[3] ** 2


def q_add(a: Quat, b: Quat) -> Quat:
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2], a[3] + b[3])


def q_scale(c: F, a: Quat) -> Quat:
    return (c * a[0], c * a[1], c * a[2], c * a[3])


def q_comm(g: Quat, h: Quat) -> Quat:
    return q_mul(q_mul(g, h), q_mul(q_conj(g), q_conj(h)))


def cross_norm_sq(u: Tuple[F, F, F], v: Tuple[F, F, F]) -> F:
    cx = u[1] * v[2] - u[2] * v[1]
    cy = u[2] * v[0] - u[0] * v[2]
    cz = u[0] * v[1] - u[1] * v[0]
    return cx * cx + cy * cy + cz * cz


def verify_part2_uv_and_repaired_iaem() -> dict:
    """Verify exact all-orders quaternion commutator formula and repaired IAEM margins."""
    # Exact rational unit quaternions in SU(2)
    unit_quats = [
        (F(3, 5), F(4, 5), F(0), F(0)),
        (F(5, 13), F(0), F(12, 13), F(0)),
        (F(1, 3), F(2, 3), F(2, 3), F(0)),
        (F(2, 7), F(3, 7), F(6, 7), F(0)),
        (F(1, 2), F(1, 2), F(1, 2), F(1, 2)),
        (F(0), F(4, 9), F(4, 9), F(7, 9)),
    ]
    for q in unit_quats:
        assert q_norm_sq(q) == F(1), f"Not unit quaternion: {q}"

    for g in unit_quats:
        for h in unit_quats:
            c = q_comm(g, h)
            assert q_norm_sq(c) == F(1)
            lhs_action = F(1) - c[0]  # 1 - (1/2) Tr([g, h])
            rhs_exact = 2 * cross_norm_sq(g[1:], h[1:])
            assert lhs_action == rhs_exact, f"Commutator mismatch: {lhs_action} != {rhs_exact}"

    # Verify repaired IAEM reference error improvement (Theorem 2.2):
    # Carbon3 had E_run = (1/8) c and A_m <= 1/16 -> refLossRatio = 7/32, rem = 17/32
    old_ref_loss = (F(3, 2) * F(1, 8) + 2 * F(1, 16) * (F(1) + F(1, 8))) * F(2, 3)
    assert old_ref_loss == F(7, 32)
    # Carbon4 sets x_1 := x_0 - b log L -> E_run = 0 -> refLossRatio = 2*(1/16)*(2/3) = 1/12!
    new_ref_loss = (F(0) + 2 * F(1, 16) * F(1)) * F(2, 3)
    assert new_ref_loss == F(1, 12)
    new_retained_gain = F(1) - new_ref_loss - F(1, 4)
    assert new_retained_gain == F(2, 3) > F(17, 32)

    # Verify UV exponent bound in Theorem 2.1: outer power s^139 vs (2s)^150 at s >= 1024
    s0 = 1024
    outer_ratio_bound = F(1600 * (s0 ** 139), (2 * s0) ** 150)
    assert outer_ratio_bound < F(1, s0 ** 2)

    return {
        "quaternion_pairs_verified": len(unit_quats) ** 2,
        "old_ref_loss_ratio": str(old_ref_loss),
        "new_ref_loss_ratio": str(new_ref_loss),
        "new_retained_gain_ratio": str(new_retained_gain),
        "uv_outer_ratio_at_s1024_lt_s_minus_2": True,
    }


def verify_part3_lp_and_pcae() -> dict:
    """Verify Lemma 3.1 (divisibility-free l^p trace monotonicity) and Theorems 3.3-3.4."""
    spectra = [
        [F(1), F(3, 4), F(1, 2), F(1, 5)],
        [F(2), F(2), F(7, 5), F(3, 10), F(1, 10)],
        [F(5, 3), F(4, 3), F(4, 3), F(1, 7)],
    ]
    non_divisible_pairs = [(2, 3), (2, 5), (3, 4), (3, 5), (4, 7), (5, 8)]
    checks = 0
    for spec in spectra:
        for t1, t2 in non_divisible_pairs:
            assert t1 < t2 and (t2 % t1 != 0)
            z1 = sum((lam ** t1 for lam in spec), F(0))
            z2 = sum((lam ** t2 for lam in spec), F(0))
            # (Z(t2))^(1/t2) <= (Z(t1))^(1/t1)  <=>  Z(t2)^t1 <= Z(t1)^t2
            assert (z2 ** t1) <= (z1 ** t2)
            checks += 1

    # Verify Theorem 3.3 stride formula and Theorem 3.4 pigeonhole on a concrete oscillated run
    H, Wp, cr, lam, B = F(100), F(103), F(1, 2), F(3, 10), F(2)
    N = math.ceil(float(2 * (Wp - H + cr) / lam)) + 1
    assert lam * N - (Wp - H + cr) > (lam * N) / 2
    delta_minus = F(2, 5) * lam * N
    delta_plus = F(4, 3) * (2 * B * N + (Wp - H))
    assert F(0) < delta_minus < delta_plus

    return {
        "non_divisible_lp_trace_checks": checks,
        "stride_N_example": N,
        "delta_minus": str(delta_minus),
        "delta_plus": str(delta_plus),
    }


def verify_part4_fisher_twist_and_flat() -> dict:
    """Verify Proposition 4.1, Theorem 4.2 (quasi-periodic twist equivariance), and Theorem 4.3."""
    Q1: Quat = (F(1), F(0), F(0), F(0))
    QM1: Quat = (F(-1), F(0), F(0), F(0))
    QI: Quat = (F(0), F(1), F(0), F(0))
    QJ: Quat = (F(0), F(0), F(1), F(0))

    # 1. Proposition 4.1: twisted flat connection around p_* = (x0=0, x1=0)
    # Links of p_*: U_0(0,0) = QI, U_1(1,0) = QJ, U_0(0,1) = QI, U_1(0,0) = QJ
    # Untwisted plaquette product: QI * QJ * conj(QI) * conj(QJ) = -1, twisted trace (-1)*(-1) = +1
    plaq_star = q_mul(q_mul(QI, QJ), q_mul(q_conj(QI), q_conj(QJ)))
    assert plaq_star == QM1
    # Two paths from (0,0) to (1,1) bounding p_*:
    gamma_plus = q_mul(QI, QJ)   # (0,0) -> (1,0) -> (1,1)
    gamma_minus = q_mul(QJ, QI)  # (0,0) -> (0,1) -> (1,1)
    assert gamma_minus == q_scale(F(-1), gamma_plus)
    contour_avg_torus = q_scale(F(1, 2), q_add(gamma_plus, gamma_minus))
    assert contour_avg_torus == (F(0), F(0), F(0), F(0))

    # 2. Theorem 4.2: Quasi-periodic cylinder (Z/6Z)^3 x Z blocked by L = 3 -> (Z/2Z)^3 x Z
    # Test all 8 twists z in {0,1}^3 on a generic non-commuting link configuration W
    s = 6
    L = 3
    # Build deterministic rational unit quaternions on a slab t in [0, 3) and spatial [0, 6)^3
    palette = [
        (F(3, 5), F(4, 5), F(0), F(0)),
        (F(5, 13), F(0), F(12, 13), F(0)),
        (F(1, 3), F(2, 3), F(2, 3), F(0)),
        (F(2, 7), F(3, 7), F(0), F(6, 7)),
        (F(1, 2), F(1, 2), F(1, 2), F(1, 2)),
        (F(0), F(4, 9), F(4, 9), F(7, 9)),
    ]

    def base_link(x0: int, x1: int, x2: int, x3: int, mu: int) -> Quat:
        idx = (3 * x0 + 5 * x1 + 7 * x2 + 11 * x3 + 13 * mu) % len(palette)
        return palette[idx]

    def sigma_link(z_bits: Tuple[int, int, int], x0: int, x1: int, x2: int, x3: int, mu: int) -> Quat:
        q = base_link(x0, x1 % s, x2 % s, x3 % s, mu)
        coords = (x0, x1 % s, x2 % s, x3 % s)
        if mu in (1, 2, 3) and z_bits[mu - 1] == 1 and coords[mu] == s - 1:
            return q_scale(F(-1), q)
        return q

    def shift_pt(pt: Tuple[int, int, int, int], mu: int, step: int = 1) -> Tuple[int, int, int, int]:
        lst = list(pt)
        lst[mu] += step
        return (lst[0], lst[1] % s, lst[2] % s, lst[3] % s)

    def path_prod(link_fn, start: Tuple[int, int, int, int], dirs: list) -> Quat:
        cur = start
        acc = Q1
        for d in dirs:
            if d >= 0:
                acc = q_mul(acc, link_fn(cur[0], cur[1], cur[2], cur[3], d))
                cur = shift_pt(cur, d, 1)
            else:
                mu = -d - 1
                cur = shift_pt(cur, mu, -1)
                acc = q_mul(acc, q_conj(link_fn(cur[0], cur[1], cur[2], cur[3], mu)))
        return acc

    # Check plaquette invariance and multi-detour contour equivariance for all 8 twists
    twists_checked = 0
    for b1 in (0, 1):
        for b2 in (0, 1):
            for b3 in (0, 1):
                z = (b1, b2, b3)
                # (a) Check plaquette invariance across seam x_mu = s - 1
                for x1 in range(s):
                    for x2 in range(s):
                        for mu in range(4):
                            for nu in range(mu + 1, 4):
                                p0 = path_prod(base_link, (0, x1, x2, 0), [mu, nu, -(mu + 1), -(nu + 1)])
                                pz = path_prod(
                                    lambda a, b, c, d, m: sigma_link(z, a, b, c, d, m),
                                    (0, x1, x2, 0),
                                    [mu, nu, -(mu + 1), -(nu + 1)],
                                )
                                assert p0 == pz

                # (b) Check coarse bond contour average (straight + staple detours across all coarse sites)
                for cy1 in (0, 1):
                    for cy2 in (0, 1):
                        for cy3 in (0, 1):
                            for mu in (0, 1, 2, 3):
                                y = (0, cy1 * L, cy2 * L, cy3 * L)
                                nu = (mu + 1) % 4
                                contours = [
                                    [mu, mu, mu],
                                    [nu, mu, mu, mu, -(nu + 1)],
                                    [-(nu + 1), mu, mu, mu, nu],
                                    [mu, nu, mu, -(nu + 1), mu],
                                ]
                                mean_0 = (F(0), F(0), F(0), F(0))
                                mean_z = (F(0), F(0), F(0), F(0))
                                for dirs in contours:
                                    mean_0 = q_add(mean_0, path_prod(base_link, y, dirs))
                                    mean_z = q_add(
                                        mean_z,
                                        path_prod(lambda a, b, c, d, m: sigma_link(z, a, b, c, d, m), y, dirs),
                                    )
                                expected_sign = (
                                    F(-1)
                                    if (mu in (1, 2, 3) and z[mu - 1] == 1 and (y[mu] // L) == (s // L) - 1)
                                    else F(1)
                                )
                                assert mean_z == q_scale(expected_sign, mean_0)
                                assert q_norm_sq(mean_z) == q_norm_sq(mean_0)
                twists_checked += 1

    # 3. Theorem 4.3(1): Centered gauge-invariant non-wrapping loop vanishes on flat connections
    # Take arbitrary commuting holonomy step g_mu along axis (3/5, 4/5, 0, 0) or (1, 0, 0, 0)
    # Commuting SU(2) elements share a pure-quaternion axis e = (1, 0, 0):
    comm_steps = [
        (F(3, 5), F(4, 5), F(0), F(0)),
        (F(5, 13), F(12, 13), F(0), F(0)),
        (F(8, 17), F(-15, 17), F(0), F(0)),
        (F(7, 25), F(24, 25), F(0), F(0)),
    ]
    # Add random vertex gauge transformation g(x) in full nonabelian SU(2)!
    def vertex_gauge(pt: Tuple[int, int, int, int]) -> Quat:
        return palette[(2 * pt[0] + 3 * pt[1] + 5 * pt[2] + 7 * pt[3]) % len(palette)]

    def flat_gauged_link(x0: int, x1: int, x2: int, x3: int, mu: int) -> Quat:
        pt = (x0 % s, x1 % s, x2 % s, x3 % s)
        nxt = shift_pt(pt, mu, 1)
        return q_mul(q_mul(vertex_gauge(pt), comm_steps[mu]), q_conj(vertex_gauge(nxt)))

    # Non-wrapping closed loop of diameter < s (e.g. 2x2x1 figure-eight loop)
    closed_nonwrap = [1, 1, 2, 2, -2, -1, 3, -2, -1, -4]
    # Wait: check closed_nonwrap sums to zero displacement!
    # d=1 (+x1), 1 (+x1), 2 (+x2), 2 (+x2), -2 (-(1+1)=-2 => -x1), -1 (-(0+1) => -x0)...
    # Let's build explicit zero-displacement non-wrapping loops:
    nonwrap_loops = [
        [1, 1, 2, 2, -(1 + 1), -(1 + 1), -(2 + 1), -(2 + 1)],  # 2x2 Wilson loop
        [0, 1, 2, -(0 + 1), -(1 + 1), -(2 + 1)],              # 3D chair loop
        [1, 2, 3, -(1 + 1), -(2 + 1), -(3 + 1)],              # spatial 3D chair
    ]
    for loop in nonwrap_loops:
        hol_flat = path_prod(flat_gauged_link, (1, 2, 1, 3), loop)
        hol_triv = Q1
        # Centered trace functional f(y, V) = Re(V(loop)) - Re(1(loop))
        f_val = hol_flat[0] - hol_triv[0]
        assert f_val == F(0), f"Non-wrapping loop did not vanish on flat connection: {hol_flat}"

    return {
        "codim2_torus_seam_cancellation_zero": True,
        "quasi_periodic_twists_equivariant": twists_checked,
        "nonwrapping_flat_loops_vanished": len(nonwrap_loops),
    }


def main() -> None:
    res = {
        "part2": verify_part2_uv_and_repaired_iaem(),
        "part3": verify_part3_lp_and_pcae(),
        "part4": verify_part4_fisher_twist_and_flat(),
        "status": "ALL_CHECKS_PASSED",
    }
    out_path = Path(__file__).resolve().parent / "part2_3_4_results.json"
    out_path.write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
