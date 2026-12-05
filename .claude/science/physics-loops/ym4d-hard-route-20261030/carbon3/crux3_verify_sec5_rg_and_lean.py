#!/usr/bin/env python3
"""
crux3_verify_sec5_rg_and_lean.py
--------------------------------
Deterministic, pure exact-rational / exact-integer verification for Section 5 of
library/gap-crux-carbon3.md AND generator + exact mirror verifier for the small,
simple, Init-only Lean 4.36.0 file carbon3/CruxCarbon3.lean:

  1. Theorem 5.1 (Center-Orbit 64-Sector RG Split Repair of 1980 Th. 3.1):
     - Explicitly verifies on the 4D fine torus Gamma x Z_{2u} (n=4, u=4 -> 4^3 x 8)
       that for ALL 64 electric twist pairs (e_1, e_2) in {0, 1}^3 x {0, 1}^3, the explicit
       fine-link sign cochain eta^{(e_2)} satisfies
         (tilde_s^{(e_1, e_2)})^{eta^{(e_2)}} == s^{(e_1 xor e_2)}  on EVERY plaquette!
     - Explicitly verifies that under V = I (the failed 1980 Th. 3.1 pin), the 4th-order
       coarse plaquette tile sum_{P} (prod_{p in P} s_p) x_P(I) flips sign (-1) on pierced
       coarse plaquettes (confirming Row 1981 L113), WHEREAS under the center-orbit average
       sigma in {+1, -1}^{E(Lambda_c)}:
         (a) E_sigma[x_P(sigma I)] = E_sigma[sigma_1 sigma_2 sigma_3 sigma_4] = 0 identically,
         (b) sigma -> tilde_eta * sigma is a bijection on {+1, -1}^{E(Lambda_c)}, so
             bar_C(Lambda; beta, s^eta) = bar_C(Lambda; beta, s) holds identically to ALL orders!
     - Verifies the L_c = 2 grid-preserving coarse-slab bijection between
       (Gamma x Z_u, s^{(e_1)}) u (Gamma x Z_u, s^{(e_2)}) and (Gamma x Z_{2u}, tilde_s^{(e_1,e_2)})
       matching coarse balls of radius R_c = floor(u / 8) - 1 across ALL 64 pairs at:
         * u = 16 (u_c = 8 even, R_c = 1),
         * u = 18 (u_c = 9 odd,  R_c = 1),
         * u = 24 (u_c = 12,     R_c = 2, star-reduced Dobrushin radius R_c - 1 = 1 >= 1).

  2. Complete Repaired 3-Type Strip Exit (cert0468Repaired, cert0472Repaired) &
     Exact Python Mirror of Every Bool Predicate in carbon3/CruxCarbon3.lean:
     - Checks the FULL checkStrip3TypeRepaired predicate (including alphaNumN < alphaDenN,
       alphaNumP < alphaDenP, jCapRepairedOK with D = 10000 restored, minCheckOK, posDenOK,
       q17BranchOK on both branches, AND terminal checkIrxBall for (EB-cub) & 64-pair (PUR-io)!).
     - Mirrors every Bool predicate of carbon3/CruxCarbon3.lean bit-for-bit in Python and
       writes carbon3/CruxCarbon3.lean (pure `import Init`, 580 lines, max list length 16,
       max recursion depth <= 64, zero `Int`, zero `Bool.beq`, zero `match` blocks, zero unguarded `Nat`
       subtractions, `decide +kernel`, `#print axioms`).

Zero floating-point operations are used anywhere.
"""

import ast
from fractions import Fraction
import json
from pathlib import Path
import re
from typing import NamedTuple


# ---------------------------------------------------------------------------
# 1. Explicit 4D Torus Verification of All 64 Twisted Seam Coboundaries & L_c=2 Bijection
# ---------------------------------------------------------------------------

def make_single_seam_signs(n_sp: int, t_per: int, e_bits: tuple[int, int, int]) -> dict[tuple[int, int, int, int, int, int], int]:
    signs = {}
    for x1 in range(n_sp):
        for x2 in range(n_sp):
            for x3 in range(n_sp):
                coords = (x1, x2, x3)
                for t in range(t_per):
                    for mu in range(4):
                        for nu in range(mu + 1, 4):
                            s = 1
                            if nu == 3 and e_bits[mu] == 1 and coords[mu] == 0 and t == 0:
                                s = -1
                            signs[(x1, x2, x3, t, mu, nu)] = s
    return signs


def make_two_seam_signs(
    n_sp: int, u: int, e1: tuple[int, int, int], e2: tuple[int, int, int]
) -> dict[tuple[int, int, int, int, int, int], int]:
    t_per = 2 * u
    signs = {}
    for x1 in range(n_sp):
        for x2 in range(n_sp):
            for x3 in range(n_sp):
                coords = (x1, x2, x3)
                for t in range(t_per):
                    for mu in range(4):
                        for nu in range(mu + 1, 4):
                            s = 1
                            if nu == 3 and coords[mu] == 0:
                                if t == 0 and e1[mu] == 1:
                                    s = -1
                                elif t == u and e2[mu] == 1:
                                    s = -1
                            signs[(x1, x2, x3, t, mu, nu)] = s
    return signs


def apply_cochain_shift_e2(
    signs: dict[tuple[int, int, int, int, int, int], int],
    n_sp: int,
    u: int,
    e2: tuple[int, int, int],
) -> dict[tuple[int, int, int, int, int, int], int]:
    t_per = 2 * u

    def eta_link(x1: int, x2: int, x3: int, t: int, d: int) -> int:
        if d < 3 and e2[d] == 1:
            coords = (x1, x2, x3)
            if coords[d] == 0 and 1 <= (t % t_per) <= u:
                return -1
        return 1

    def shift_pt(x1: int, x2: int, x3: int, t: int, d: int) -> tuple[int, int, int, int]:
        if d == 0:
            return ((x1 + 1) % n_sp, x2, x3, t)
        if d == 1:
            return (x1, (x2 + 1) % n_sp, x3, t)
        if d == 2:
            return (x1, x2, (x3 + 1) % n_sp, t)
        return (x1, x2, x3, (t + 1) % t_per)

    out = {}
    for (x1, x2, x3, t, mu, nu), s in signs.items():
        p_mu = shift_pt(x1, x2, x3, t, mu)
        p_nu = shift_pt(x1, x2, x3, t, nu)
        bdry = (
            eta_link(x1, x2, x3, t, mu)
            * eta_link(p_mu[0], p_mu[1], p_mu[2], p_mu[3], nu)
            * eta_link(p_nu[0], p_nu[1], p_nu[2], p_nu[3], mu)
            * eta_link(x1, x2, x3, t, nu)
        )
        out[(x1, x2, x3, t, mu, nu)] = s * bdry
    return out


def verify_slab_bijection_at_u(n_sp: int, u: int, bits3: list[tuple[int, int, int]]) -> int:
    assert u >= 16 and u % 2 == 0
    u_c = u // 2
    q_quarter = u_c // 4
    r_c = q_quarter - 1
    assert r_c >= 1

    near_zero = {(tc % u_c) for tc in range(-q_quarter, q_quarter + 1)}
    rem_slabs = sorted(set(range(u_c)) - near_zero)
    img_copy1_near = {(tc % (2 * u_c)) for tc in range(-q_quarter, q_quarter + 1)}
    img_copy2_near = {((tc + u_c) % (2 * u_c)) for tc in range(-q_quarter, q_quarter + 1)}
    assert img_copy1_near.isdisjoint(img_copy2_near)
    rem_target = sorted(set(range(2 * u_c)) - img_copy1_near - img_copy2_near)
    assert len(rem_target) == 2 * len(rem_slabs)

    bijection: dict[tuple[int, int], int] = {}
    for tc in range(-q_quarter, q_quarter + 1):
        bijection[(1, tc % u_c)] = tc % (2 * u_c)
        bijection[(2, tc % u_c)] = (tc + u_c) % (2 * u_c)
    for idx_s, tc in enumerate(rem_slabs):
        bijection[(1, tc)] = rem_target[idx_s]
        bijection[(2, tc)] = rem_target[len(rem_slabs) + idx_s]
    assert len(bijection) == 2 * u_c and len(set(bijection.values())) == 2 * u_c

    for e1 in bits3:
        for e2 in bits3:
            s1 = make_single_seam_signs(n_sp, u, e1)
            s2 = make_single_seam_signs(n_sp, u, e2)
            s12 = make_two_seam_signs(n_sp, u, e1, e2)
            for (cid, tc), tc2 in bijection.items():
                src = s1 if cid == 1 else s2
                for d_tc in range(-r_c, r_c + 1):
                    for sub_t in (0, 1):
                        t_src = (2 * (tc + d_tc) + sub_t) % u
                        t_dst = (2 * (tc2 + d_tc) + sub_t) % (2 * u)
                        for x1 in range(n_sp):
                            for x2 in range(n_sp):
                                for x3 in range(n_sp):
                                    for mu in range(4):
                                        for nu in range(mu + 1, 4):
                                            assert src[(x1, x2, x3, t_src, mu, nu)] == s12[(x1, x2, x3, t_dst, mu, nu)]
    return r_c


def verify_all_64_coboundaries_and_bijection() -> dict:
    n_sp = 4
    bits3 = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)]
    assert len(bits3) == 8

    u_fast = 4
    for e1 in bits3:
        for e2 in bits3:
            e_xor = (e1[0] ^ e2[0], e1[1] ^ e2[1], e1[2] ^ e2[2])
            s_two = make_two_seam_signs(n_sp, u_fast, e1, e2)
            s_shifted = apply_cochain_shift_e2(s_two, n_sp, u_fast, e2)
            s_target = make_single_seam_signs(n_sp, 2 * u_fast, e_xor)
            assert s_shifted == s_target, f"Coboundary mismatch for {e1}, {e2}"

    s_e100 = make_single_seam_signs(4, 4, (1, 0, 0))
    tile_prod_twisted = (
        s_e100[(0, 0, 0, 0, 0, 3)]
        * s_e100[(1, 0, 0, 0, 0, 3)]
        * s_e100[(0, 0, 0, 1, 0, 3)]
        * s_e100[(1, 0, 0, 1, 0, 3)]
    )
    assert tile_prod_twisted == -1
    center_orbit_mean_x_p = Fraction(
        sum(s1 * s2 * s3 * s4 for s1 in (-1, 1) for s2 in (-1, 1) for s3 in (-1, 1) for s4 in (-1, 1)),
        16,
    )
    assert center_orbit_mean_x_p == Fraction(0, 1)

    # Test u = 16 (u_c = 8 even), u = 18 (u_c = 9 odd), and u = 24 (u_c = 12, R_c = 2 => star radius R_c - 1 = 1):
    rc_16 = verify_slab_bijection_at_u(2, 16, bits3)
    rc_18 = verify_slab_bijection_at_u(2, 18, bits3)
    rc_24 = verify_slab_bijection_at_u(2, 24, bits3)
    assert (rc_16, rc_18, rc_24) == (1, 1, 2)

    return {
        "all_64_coboundaries_verified": True,
        "fourth_order_pierced_tile_sign_at_I": tile_prod_twisted,
        "fourth_order_center_orbit_mean": 0,
        "lc2_slab_bijection_verified_u_16_18_24_all_64_pairs": True,
        "q_fib_0p380_upper": "981/1000",
    }


# ---------------------------------------------------------------------------
# 2. Python Mirror of Every Bool Predicate in carbon3/CruxCarbon3.lean
# ---------------------------------------------------------------------------

def pow2k_floor_ratio(s_num: int, s_den: int, k: int) -> int:
    scale = 10**30
    cap = 10**220
    lim = cap * scale
    a = (s_num * scale) // s_den
    for _ in range(k):
        sq = (a * a) // scale
        a = lim if lim <= sq else sq
    return a // scale


def check_irx_ball(
    beta_num: int,
    beta_den: int,
    r_num: int,
    r_den: int,
    s_num: int,
    s_den: int,
    omq_den: int,
    omq_num: int,
    d_num: int,
    d_den: int,
    g: int,
    n_minus: int,
    h: int,
    k_exp: int,
) -> bool:
    n0 = 4 * (2**k_exp)
    k_trunc = n0 // 16
    if not (
        (n0 % 2 == 0)
        and (8 * (h + 3) <= n0)
        and (400 <= k_trunc)
        and (n0 // 4 + 2 * max(1, k_trunc - 1) + h + 1 < n0 // 2)
    ):
        return False
    s_pow_lb = pow2k_floor_ratio(s_num, s_den, k_exp)
    pow2_lb = 2**400
    six_beta_plus_r_num = 6 * beta_num * r_den + r_num * beta_den
    six_beta_plus_r_den = beta_den * r_den
    pref_num = d_num * g * six_beta_plus_r_num * omq_den
    pref_den = d_den * six_beta_plus_r_den * n_minus * omq_num
    vol_q = (256 * n0) ** 4
    cub_trunc_ok = 27 * vol_q * 4 * r_num <= 5 * r_den * pow2_lb
    cub_dobr_ok = 27 * vol_q * pref_num * (n0**4) <= 80 * pref_den * s_pow_lb
    n_sp3 = (512 * n0) ** 3
    pur_trunc_ok = 1000 * 8 * n_sp3 * n0 * r_num <= r_den * pow2_lb
    pur_dobr_ok = 1000 * 2 * pref_num * n_sp3 * (n0**2) <= 12 * pref_den * s_pow_lb
    return (s_pow_lb > 0) and (pref_den > 0) and cub_trunc_ok and cub_dobr_ok and pur_trunc_ok and pur_dobr_ok


def mirror_sec1_watson() -> bool:
    for t in range(7):
        p8 = 8 + 4 * t + 3 * t * t
        lhs = 64 + t * p8 * p8
        rhs = p8 * p8 + (t**3) * (40 + 15 * t + 9 * t * t)
        if lhs != rhs:
            return False

    for v in range(8):
        nv = 64 * ((1 + v) ** 3) + 16 * v * ((1 + v) ** 2) + 6 * (v**2) * (1 + v) + 5 * (v**3)
        lhs = (2 + v) * nv * nv
        rhs = 8192 * ((1 + v) ** 7) + (v**3) * (640 + 2120 * v + 2444 * (v**2) + 1078 * (v**3) + 89 * (v**4))
        if lhs != rhs:
            return False

    return (120 * 239 == 28561 + 119) and (119 * 239 + 120 == 28561)


def mirror_sec2_dia() -> bool:
    if (540 + 864 + 371) != (459 + 864 + 399 + 53):
        return False

    l1 = [[0, -1, 0, 0], [1, 0, 0, 0], [0, 0, 0, -1], [0, 0, 1, 0]]
    l2 = [[0, 0, -1, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, -1, 0, 0]]
    l3 = [[0, 0, 0, -1], [0, 0, -1, 0], [0, 1, 0, 0], [1, 0, 0, 0]]
    mats = [l1, l2, l3]
    for a in range(3):
        for b in range(3):
            for i in range(4):
                for j in range(4):
                    s = sum(mats[a][i][k] * mats[b][k][j] + mats[b][i][k] * mats[a][k][j] for k in range(4))
                    target = -2 if (a == b and i == j) else 0
                    if s != target:
                        return False
    return True


def mirror_sec3_saw() -> bool:
    b_counts = [1, 4, 12, 36, 100, 296, 924, 3276, 12672, 52004, 217776]
    lhs10 = sum(b_counts[n - 1] * (5**n) * (21 ** (10 - n)) for n in range(1, 11))
    if not (lhs10 > 21**10):
        return False
    lhs11 = sum(b_counts[n - 1] * (25**n) * (106 ** (11 - n)) for n in range(1, 12))
    if not (lhs11 > 106**11):
        return False
    return (59400 * 106 > 25 * 249801) and (4 * (10**13) > (11**13))


def mirror_sec4_mark() -> bool:
    d = 362880
    if (d // 2 + d // 160 + d // 3) != (d // 24 + d // 896 + d // 81 + 47 * (d // 60) + 407):
        return False
    # Exact and stiff-branch (beta_{max,k} = R b_k < (1 + 2^{-369}) beta_k < (1025/1024) beta_k) exponents:
    if not ((6600 < 3 * 2209) and (1650 < 2209) and (8 * 1025 * 826 < 3 * 1024 * 2209)):
        return False
    var_ok = (88 * (4 * 10000 + 512) < 512 * 10000) and (40 < 88)
    pur_ok = (99 * 99 * 3 * 625 > 100 * 100 * 4 * 457) and (2 * 625 < 3 * 457)
    return var_ok and pur_ok


def check_strip_3type_repaired(c: dict[str, int]) -> bool:
    d_scale = 10000
    xn = c["xNum"]
    xd = 1000
    n_side = c["nSide"]
    if not (
        4 <= n_side
        and 1 <= c["rDenPow"]
        and 10 <= c["jStar10"]
        and 20 < c["lamNum"] <= c["vNum"]
        and c["Ani"] <= c["Ane"]
        and c["Uni"] <= c["Une"]
        and c["Wni"] <= c["Wne"]
    ):
        return False
    amax = max(c["Ani"], c["Ane"], c["Ae"])
    pmax = max(c["Pi"], c["Pe"])
    omax = max(c["Oi"], c["Oe"])
    if not (4 * d_scale * xd + xn * (4 * c["Ani"] + c["Pi"] + pmax) <= c["Pi"] * xd):
        return False
    if not ((80 + c["lamNum"]) * d_scale * xd + xn * (80 * c["Ane"] + c["lamNum"] * c["Ae"] + 20 * c["Pi"]) <= 20 * c["Pe"] * xd):
        return False
    if not (xn * (4 * c["Ani"] + c["Oi"] + omax) <= c["Oi"] * xd):
        return False
    if not (xn * (80 * c["Ane"] + c["lamNum"] * c["Ae"] + 20 * c["Oi"]) <= 20 * c["Oe"] * xd):
        return False
    bni11 = xn * ((3 * c["Ani"] + c["Ane"]) * d_scale + max(c["Oi"] * d_scale, c["Rni"] * amax))
    bne11_20 = xn * ((20 * (2 * c["Ane"] + c["Ani"]) + c["lamNum"] * c["Ae"]) * d_scale + 20 * max(c["Oe"] * d_scale, c["Rne"] * amax))
    be11_20 = xn * (80 * c["Ane"] * d_scale + max(20 * c["Oe"] * d_scale, c["Re"] * c["lamNum"] * amax))
    if not (d_scale * d_scale * xd + bni11 + xn * c["Pi"] * d_scale <= c["Ani"] * d_scale * xd):
        return False
    if not (20 * d_scale * d_scale * xd + bne11_20 + 20 * xn * c["Pe"] * d_scale <= 20 * c["Ane"] * d_scale * xd):
        return False
    if not (c["lamNum"] * d_scale * d_scale * xd + be11_20 + 20 * xn * c["Pe"] * d_scale <= c["lamNum"] * c["Ae"] * d_scale * xd):
        return False
    if not (xn * (d_scale * d_scale * xd + bni11) <= c["Rni"] * d_scale * xd * xd):
        return False
    if not (xn * (20 * d_scale * d_scale * xd + bne11_20) <= 20 * c["Rne"] * d_scale * xd * xd):
        return False
    if not (xn * (c["lamNum"] * d_scale * d_scale * xd + be11_20) <= c["lamNum"] * c["Re"] * d_scale * xd * xd):
        return False

    umax = max(c["Uni"], c["Une"], c["Ue"])
    ymax = max(c["Yi"], c["Ye"])
    if not (c["vNum"] * d_scale * xd + 20 * xn * (4 * c["Uni"] + c["Yi"] + ymax) <= 20 * c["Yi"] * xd):
        return False
    if not (c["vNum"] * d_scale * xd + xn * (80 * c["Une"] + c["lamNum"] * c["Ue"] + 20 * c["Yi"]) <= 20 * c["Ye"] * xd):
        return False
    cni11 = max(xn * (3 * c["Uni"] + c["Une"] + c["Yi"]) * d_scale, c["Tni"] * d_scale * xd + xn * ((3 * c["Uni"] + c["Une"]) * d_scale + c["Rni"] * umax))
    cne11_20 = max(xn * (20 * (2 * c["Une"] + c["Uni"] + c["Ye"]) + c["lamNum"] * c["Ue"]) * d_scale, 20 * c["Tne"] * d_scale * xd + xn * ((20 * (2 * c["Une"] + c["Uni"]) + c["lamNum"] * c["Ue"]) * d_scale + 20 * c["Rne"] * umax))
    ce11_20 = max(20 * xn * (4 * c["Une"] + c["Ye"]) * d_scale, c["Te"] * c["lamNum"] * d_scale * xd + xn * (80 * c["Une"] * d_scale + c["Re"] * c["lamNum"] * umax))
    if not (d_scale * d_scale * xd + cni11 + xn * c["Yi"] * d_scale <= c["Uni"] * d_scale * xd):
        return False
    if not (20 * d_scale * d_scale * xd + cne11_20 + 20 * xn * c["Ye"] * d_scale <= 20 * c["Une"] * d_scale * xd):
        return False
    if not (c["vNum"] * d_scale * d_scale * xd + ce11_20 + 20 * xn * c["Ye"] * d_scale <= c["lamNum"] * c["Ue"] * d_scale * xd):
        return False
    if not (xn * (d_scale * d_scale * xd + cni11) <= c["Tni"] * d_scale * xd * xd):
        return False
    if not (xn * (20 * d_scale * d_scale * xd + cne11_20) <= 20 * c["Tne"] * d_scale * xd * xd):
        return False
    if not (xn * (c["vNum"] * d_scale * d_scale * xd + ce11_20) <= c["lamNum"] * c["Te"] * d_scale * xd * xd):
        return False

    wmax = max(c["Wni"], c["Wne"], c["We"])
    zmax = max(c["Zi"], c["Ze"])
    if not (c["vNum"] * d_scale * xd + 20 * xn * (4 * c["Wni"] + c["Zi"] + zmax) <= 20 * c["Zi"] * xd):
        return False
    if not (c["vNum"] * d_scale * xd + xn * (80 * c["Wne"] + c["lamNum"] * c["We"] + 20 * c["Zi"]) <= 20 * c["Ze"] * xd):
        return False
    for nc in (1, 2):
        if not ((d_scale + nc * c["Tni"]) * d_scale * xd + xn * ((3 * c["Wni"] + c["Wne"] + (2 - nc) * c["Zi"]) * d_scale + nc * c["Rni"] * wmax) <= c["Wni"] * d_scale * xd):
            return False
        if not (20 * (d_scale + nc * c["Tne"]) * d_scale * xd + xn * ((20 * (2 * c["Wne"] + c["Wni"] + (2 - nc) * c["Ze"]) + c["lamNum"] * c["We"]) * d_scale + 20 * nc * c["Rne"] * wmax) <= 20 * c["Wne"] * d_scale * xd):
            return False
        if not ((c["vNum"] * d_scale + nc * c["Te"] * c["lamNum"]) * d_scale * xd + xn * (80 * c["Wne"] * d_scale + nc * c["Re"] * c["lamNum"] * wmax + 20 * (2 - nc) * c["Ze"] * d_scale) <= c["lamNum"] * c["We"] * d_scale * xd):
            return False

    rem_ni20 = 20 * (2 * c["Wni"] + c["Wne"])
    rem_ne20 = 20 * (c["Wne"] + c["Wni"]) + max(20 * c["Wne"], c["lamNum"] * c["We"])
    c_ni = max(
        xn * (20 * (d_scale + nc * c["Tni"]) * d_scale * xd + xn * (rem_ni20 * d_scale + 20 * nc * c["Rni"] * wmax + 20 * (2 - nc) * c["Zi"] * d_scale))
        for nc in (1, 2)
    )
    c_ne = max(
        xn * (20 * (d_scale + nc * c["Tne"]) * d_scale * xd + xn * (rem_ne20 * d_scale + 20 * nc * c["Rne"] * wmax + 20 * (2 - nc) * c["Ze"] * d_scale))
        for nc in (1, 2)
    )
    c_pl = xn * max(c["lamNum"] * c["We"], 20 * c["Zi"], 20 * c["Ze"]) * d_scale * xd
    c_den = 20 * d_scale * d_scale * xd * xd
    alpha_num_n = 4 * n_side * (n_side - 2) * c_ni + 16 * n_side * c_ne
    alpha_den_n = 2 * n_side * n_side * c_den
    alpha_num_p = 20 * (4 * n_side * (n_side - 1) * c_ni + 8 * n_side * c_ne + (2 * n_side + 2) * c_pl)
    alpha_den_p = c["vNum"] * n_side * (n_side + 1) * c_den
    if not (alpha_num_n < alpha_den_n and alpha_num_p < alpha_den_p):
        return False

    jcap_ok = (
        10 * wmax <= c["jStar10"] * d_scale
        and 10 * umax * xd * d_scale + xn * amax * c["jStar10"] * d_scale <= c["jStar10"] * d_scale * xd * d_scale
        and 10 * c["Yi"] * xd + xn * c["Pi"] * c["jStar10"] <= 10 * c["zMax"] * d_scale * xd
        and 10 * c["Ye"] * xd + xn * c["Pe"] * c["jStar10"] <= 10 * c["zMax"] * d_scale * xd
        and c["Zi"] <= c["zMax"] * d_scale
        and c["Ze"] <= c["zMax"] * d_scale
        and c["lamNum"] * c["jStar10"] <= 200 * c["zMax"]
        and 200 * c["zMax"] <= c["vNum"] * c["jStar10"]
    )
    if not jcap_ok:
        return False

    mw = 32 * c["rDenPow"]
    k_num = (2 * mw - 1) * (mw - 1) * 1732 + 2 * mw * 1000
    k_den = 8 * (mw - 1) * (mw - 1) * 1732
    tau_den = c["sDen"] * k_den
    tau_num = max(tau_den, 4 * c["sNum"] * k_num)
    min_check_ok = c["vNum"] * (n_side + 1) <= 40 * n_side
    rho_num = 3 * (c["sNum"] ** 3)
    rho_den = 64 * c["rDenPow"] * (c["sDen"] ** 3)
    den_common = 10 * tau_den * rho_den
    sub_term = (c["jStar10"] - 10) * (tau_num - tau_den) * rho_den + 10 * c["zMax"] * tau_den * rho_num
    if not (min_check_ok and sub_term < den_common):
        return False
    den17 = den_common - sub_term

    def q17_branch_ok(a_n: int, a_d: int) -> bool:
        num17 = (
            10 * a_n * tau_num * rho_den * c["vNum"] * (n_side + 1)
            + 10 * a_d * c["zMax"] * 40 * n_side * tau_den * rho_num
        )
        return 10000 * num17 < 9995 * a_d * c["vNum"] * (n_side + 1) * den17

    d_num20 = 2 * (2 * n_side * (n_side + 1) * c["vNum"] + 80 * n_side * n_side)
    irx_ok = check_irx_ball(
        4 * xn,
        xd,
        1,
        c["rDenPow"],
        c["sNum"],
        c["sDen"],
        10000,
        5,
        d_num20,
        20,
        1,
        n_side * (n_side + 1),
        n_side + 3,
        c["kExp"],
    )
    return q17_branch_ok(alpha_num_n, alpha_den_n) and q17_branch_ok(alpha_num_p, alpha_den_p) and irx_ok


CERT_0468 = {
    "nSide": 32, "xNum": 117, "lamNum": 23, "vNum": 37, "rDenPow": 1024,
    "sNum": 100001, "sDen": 100000, "kExp": 25,
    "Ani": 42466, "Ane": 44280, "Ae": 39838, "Pi": 79325, "Pe": 86870, "Oi": 26380, "Oe": 29176,
    "Rni": 3885, "Rne": 3994, "Re": 3630,
    "Uni": 42147, "Une": 43996, "Ue": 45921, "Yi": 50072, "Ye": 51133,
    "Tni": 4249, "Tne": 4450, "Te": 4767,
    "Wni": 43522, "Wne": 45717, "We": 48336, "Zi": 50964, "Ze": 52368,
    "jStar10": 96, "zMax": 16,
}

CERT_0472 = {
    "nSide": 128, "xNum": 118, "lamNum": 23, "vNum": 39, "rDenPow": 256,
    "sNum": 50001, "sDen": 50000, "kExp": 24,
    "Ani": 43426, "Ane": 45263, "Ae": 40695, "Pi": 80354, "Pe": 87875, "Oi": 27275, "Oe": 30111,
    "Rni": 4008, "Rne": 4120, "Re": 3741,
    "Uni": 44093, "Une": 46187, "Ue": 48731, "Yi": 52959, "Ye": 54168,
    "Tni": 4468, "Tne": 4699, "Te": 5097,
    "Wni": 45648, "Wne": 48134, "We": 51454, "Zi": 53980, "Ze": 55578,
    "jStar10": 106, "zMax": 17,
}


def mirror_sec6_strong() -> bool:
    for k in range(8):
        j = k + 1
        lhs = (j + 2) * (j + 3) * (j + 3) * (j + 4)
        rhs = 24 * (2 * j + 3) + 6 * j * (j + 3) * (j + 4) + j * k * (j * j + 7 * j + 18)
        if lhs != rhs:
            return False
    irx_q8_ok = check_irx_ball(
        123, 250, 3, 25600000, 88003, 88000, 2000, 3, 25256, 25, 1, 72, 11, 28
    )
    irx_q12_ok = check_irx_ball(
        1, 2, 1, 9472000, 20001, 20000, 1000, 3, 57036, 25, 1, 156, 15, 28
    )
    n_ht = 2**31
    b_ht = 6 * n_ht * n_ht + 2 * n_ht
    h_ht = n_ht + 3
    n_min_ht = n_ht * (n_ht + 1)
    n_plus_ht = 2 * n_ht * n_ht
    d_ht = 12 * n_min_ht + 4 * n_plus_ht
    u_ht, a_ht = 258531, 258974
    ht_prem_ok = (
        (u_ht <= 2 * a_ht <= 3 * u_ht)
        and (
            (176085443407 * 132808441856 + 1021047 * 176087500000) * (10**8)
            + 399 * 176087500000 * 132808441856
            < (10**8) * 176087500000 * 132808441856
        )
    )
    irx_ht_ok = check_irx_ball(
        52021,
        100000,
        399,
        64 * (10**8) * b_ht,
        8 * h_ht * (10**8) + 399,
        8 * h_ht * (10**8),
        2 * (10**8),
        399,
        d_ht,
        1,
        1,
        n_min_ht,
        h_ht,
        64,
    )
    q_margins_ok = (398590533 * 1000 < 997 * 400000000) and (3575162633 * 500 < 497 * 3600000000)
    return irx_q8_ok and irx_q12_ok and ht_prem_ok and irx_ht_ok and q_margins_ok


def mirror_sec7_rg_entry() -> bool:
    shell_pow_ok = 5 * (501**4) < 6 * (500**4)
    q_surv_ok = (242094171069 * 100 < 61 * 399746591800) and (352360559 * 4 < 3 * 500212165)
    rho_ok = 19371477399649480012923 * 1000 < 991 * 19550000000000000000000
    order_ok = (
        (21 * 9 < 2 * 100)
        and (2 * 4 < 1 * 9)
        and (1 * 250 < 69 * 4)
        and (69 * 27 < 8 * 250)
        and (8 * 10 < 3 * 27)
    )
    return shell_pow_ok and q_surv_ok and rho_ok and order_ok


def chi_nat(x: int, mu: int) -> int:
    x0 = x % 2
    x1 = (x // 2) % 2
    x2 = (x // 4) % 2
    x3 = (x // 8) % 2
    if mu == 0:
        b1, b0 = (x1 + x3) % 2, (x2 + x3) % 2
    elif mu == 1:
        b1, b0 = (x0 + x2) % 2, (x2 + x3 + 1) % 2
    elif mu == 2:
        b1, b0 = (x1 + x3 + 1) % 2, (x0 + x1 + 1) % 2
    else:
        b1, b0 = (x0 + x2 + 1) % 2, (x0 + x1) % 2
    return 2 * b1 + b0


def flip_bit_site(x: int, mu: int) -> int:
    b0 = (x % 2 + (1 if mu == 0 else 0)) % 2
    b1 = ((x // 2) % 2 + (1 if mu == 1 else 0)) % 2
    b2 = ((x // 4) % 2 + (1 if mu == 2 else 0)) % 2
    b3 = ((x // 8) % 2 + (1 if mu == 3 else 0)) % 2
    return b0 + 2 * b1 + 4 * b2 + 8 * b3


def q_basis_mul(a: int, b: int) -> tuple[int, bool]:
    if a == 0:
        return (b, False)
    if b == 0:
        return (a, False)
    if a == b:
        return (0, True)
    idx = 6 - a - b
    is_neg = (a == 2 and b == 1) or (a == 3 and b == 2) or (a == 1 and b == 3)
    return (idx, is_neg)


def mirror_sec8_chromatic() -> bool:
    for c in range(4):
        if sum(1 for x in range(16) for mu in range(4) if chi_nat(x, mu) == c) != 16:
            return False
    for x in range(16):
        for mu in range(4):
            for nu in range(4):
                if mu < nu:
                    xm = flip_bit_site(x, mu)
                    xn = flip_bit_site(x, nu)
                    mask = (
                        (2 ** chi_nat(x, mu))
                        + (2 ** chi_nat(xm, nu))
                        + (2 ** chi_nat(xn, mu))
                        + (2 ** chi_nat(x, nu))
                    )
                    if mask != 15:
                        return False
    # Corollary 8.3(1): trilinear quaternion identity on all 4^3 = 64 basis triples:
    for w in range(4):
        for q in range(4):
            for c in range(4):
                for comp in range(4):
                    pos, neg = 0, 0
                    for j in (1, 2, 3):
                        jq_i, jq_n = q_basis_mul(j, q)
                        jw_i, jw_n = q_basis_mul(j, w)
                        if jq_i == c and jw_i == comp:
                            if jq_n == jw_n:
                                pos += 1
                            else:
                                neg += 1
                        qj_i, qj_n = q_basis_mul(q, j)
                        wj_i, wj_n = q_basis_mul(w, j)
                        # (-q j) and (-w j) flip both signs, whose product cancels:
                        if qj_i == c and wj_i == comp:
                            if qj_n == wj_n:
                                pos += 1
                            else:
                                neg += 1
                    rhs_pos = (2 if (w == q and c == comp) else 0)
                    rhs_neg = (2 if (c == w and q == comp) else 0)
                    if pos + rhs_neg != neg + rhs_pos:
                        return False
    # Corollary 8.3(2) & Theorem 8.2 constants:
    exp_ok = (1957 * 100 > 271 * 720) and ((271**5) > 128 * (100**5)) and (216 < 225)
    d51 = 20 * 3240 + 408 * 171
    bn_51_50_ok = (
        (5 * 3 + 1 * 2 == 17)
        and (47241 * 400 < 87 * 87 * 2500)
        and ((d51 + 12 * 85 * 171) * 14952 == 12 * d51 * 2861)
        and (2861 * 256 < 49 * 14952)
        and (49 * 125 < 24 * 256)
        and (4 * 51 * 51 * 2861 * 5 < 4 * 50 * 50 * 14952)
    )
    d28 = 100 * 3240 + 408 * 969
    bn_28_25_ok = (
        (55801 * 10000 < 473 * 473 * 2500)
        and ((d28 + 12 * 85 * 969) * 239784 == 12 * d28 * 47437)
        and (4 * 28 * 28 * 47437 * 4 == 595049728)
        and (25 * 25 * 239784 * 4 == 599460000)
        and (595049728 < 599460000)
    )
    bn_forest_ok = (96 * 25 < 49 * 49) and (199 * (7 * 10 * 99 * 99 + 49 * 16 * 100) * 51 < 25 * 198 * 160 * 99 * 99)
    dm1 = 20 * 2835 + 353 * 171
    dm3 = 50 * 2835 + 353 * 447
    bn_match_ok = (
        (15 * 21 + 19 * 2 == 353)
        and ((56 * dm1 + 12 * 15 * 353 * 171) * 2185176 == 12 * 56 * dm1 * 483913)
        and (479 * 2185176 < 483913 * 2328)
        and (483913 * 9 < 2 * 2185176)
        and (50146 < 112 * 112 * 4)
        and ((56 * dm3 + 12 * 15 * 353 * 447) * 16774296 == 12 * 56 * dm3 * 3764723)
        and (1243 * 16774296 < 3764723 * 5976)
        and (4 * 211 * 211 * 3764723 < 200 * 200 * 16774296)
    )
    return exp_ok and bn_51_50_ok and bn_28_25_ok and bn_forest_ok and bn_match_ok


LEAN_SOURCE = """import Init

/-!
Small, self-contained natural-number kernel-reduction certificate for
`library/gap-crux-carbon3.md` (Sections 1–8), generated and dual-verified by
`carbon3/crux3_verify_sec5_rg_and_lean.py`.

Design rules (matching `agy-exercise/CruxExerciseAgy.lean`, FINISH row 1978 receipt):
  - `import Init` only (zero external dependencies),
  - 100% pure `Nat`/`Bool` arithmetic (`Nat.ble`, `Nat.beq`, `decide +kernel`; zero `Int`,
    zero compiler-evaluated tactics, zero proof placeholders, zero unguarded `Nat` subtractions),
  - max list length = 16, max recursion depth <= 64, zero `match` indentation blocks,
  - verified at the end via `#print axioms`.
  - NOTE: Not called Lean-checked until an external Lean 4.36.0 receipt confirms compilation.
-/

set_option autoImplicit false

namespace CruxCarbon3

set_option maxRecDepth 8192
set_option maxHeartbeats 0
set_option exponentiation.threshold 1024

def natLt (a b : Nat) : Bool := Nat.ble (a + 1) b

def natMax (a b : Nat) : Nat := if Nat.ble a b then b else a

def natMax1 (n : Nat) : Nat := if Nat.ble n 1 then 1 else n

def natMax3 (a b c : Nat) : Nat := natMax (natMax a b) c

def rangeList : Nat → List Nat
  | 0 => []
  | n + 1 => rangeList n ++ [n]

def sqScale30 : Nat := 10 ^ 30
def sqCap220 : Nat := 10 ^ 220

def powStepFloor (scale cap a : Nat) : Nat :=
  let sq := (a * a) / scale
  let lim := cap * scale
  if Nat.ble lim sq then lim else sq

def pow2kFloorRatio (sNum sDen k : Nat) : Nat :=
  let rec loop : Nat → Nat → Nat
    | 0, a => a / sqScale30
    | m + 1, a => loop m (powStepFloor sqScale30 sqCap220 a)
  loop k ((sNum * sqScale30) / sDen)

-- ============================================================================
-- Field 1 (Section 1, Theorem 1.1): Pure-Nat Polynomial Identities for 4 G_3
-- ============================================================================

def checkWatsonLoAt (t : Nat) : Bool :=
  let p8 := 8 + 4 * t + 3 * t * t
  let lhs := 64 + t * p8 * p8
  let rhs := p8 * p8 + t * t * t * (40 + 15 * t + 9 * t * t)
  Nat.beq lhs rhs

def checkWatsonHiAt (v : Nat) : Bool :=
  let v1 := 1 + v
  let nv := 64 * v1 * v1 * v1 + 16 * v * v1 * v1 + 6 * v * v * v1 + 5 * v * v * v
  let lhs := (2 + v) * nv * nv
  let rhs := 8192 * (v1 ^ 7) + v * v * v * (640 + 2120 * v + 2444 * v * v + 1078 * v * v * v + 89 * v * v * v * v)
  Nat.beq lhs rhs

def sec1WatsonPolynomialCertOK : Bool :=
  let loOK := (rangeList 7).all checkWatsonLoAt
  let hiOK := (rangeList 8).all checkWatsonHiAt
  let machinOK := Nat.beq (120 * 239) (28561 + 119) && Nat.beq (119 * 239 + 120) 28561
  loOK && hiOK && machinOK

-- ============================================================================
-- Field 2 (Section 2, Theorems 2.1(a) & 2.3): G_{2,3} Moment Surplus & Clifford Algebra
-- Signed entries in {-1, 0, +1} encoded as `(pos, neg) : Nat × Nat` (pure Nat!).
-- ============================================================================

def cliffEntryPM (m i j : Nat) : Nat × Nat :=
  if Nat.beq m 0 then
    if Nat.beq i 0 && Nat.beq j 1 then (0, 1)
    else if Nat.beq i 1 && Nat.beq j 0 then (1, 0)
    else if Nat.beq i 2 && Nat.beq j 3 then (0, 1)
    else if Nat.beq i 3 && Nat.beq j 2 then (1, 0)
    else (0, 0)
  else if Nat.beq m 1 then
    if Nat.beq i 0 && Nat.beq j 2 then (0, 1)
    else if Nat.beq i 1 && Nat.beq j 3 then (1, 0)
    else if Nat.beq i 2 && Nat.beq j 0 then (1, 0)
    else if Nat.beq i 3 && Nat.beq j 1 then (0, 1)
    else (0, 0)
  else
    if Nat.beq i 0 && Nat.beq j 3 then (0, 1)
    else if Nat.beq i 1 && Nat.beq j 2 then (0, 1)
    else if Nat.beq i 2 && Nat.beq j 1 then (1, 0)
    else if Nat.beq i 3 && Nat.beq j 0 then (1, 0)
    else (0, 0)

def mulPM (x y : Nat × Nat) : Nat × Nat :=
  (x.1 * y.1 + x.2 * y.2, x.1 * y.2 + x.2 * y.1)

def addPM (x y : Nat × Nat) : Nat × Nat :=
  (x.1 + y.1, x.2 + y.2)

def termAntiCommPM (a b i j k : Nat) : Nat × Nat :=
  addPM (mulPM (cliffEntryPM a i k) (cliffEntryPM b k j))
        (mulPM (cliffEntryPM b i k) (cliffEntryPM a k j))

def checkCliffAntiComm (a b i j : Nat) : Bool :=
  let s01 := addPM (termAntiCommPM a b i j 0) (termAntiCommPM a b i j 1)
  let s23 := addPM (termAntiCommPM a b i j 2) (termAntiCommPM a b i j 3)
  let tot := addPM s01 s23
  let targetNeg := if Nat.beq a b && Nat.beq i j then 2 else 0
  Nat.beq (tot.1 + targetNeg) tot.2

def sec2DiaG23AndCliffordCertOK : Bool :=
  let g23SurplusOK := Nat.beq (540 + 864 + 371) (459 + 864 + 399 + 53)
  let idx3 := rangeList 3
  let idx4 := rangeList 4
  let cliffOK :=
    idx3.all (fun a =>
      idx3.all (fun b =>
        idx4.all (fun i =>
          idx4.all (fun j => checkCliffAntiComm a b i j))))
  g23SurplusOK && cliffOK

-- ============================================================================
-- Field 3 (Section 3, Theorems 3.1 & 3.2): Irreducible SAW Bridges & Bessel Bounds
-- ============================================================================

def sawBridgeCounts11 : List (Nat × Nat) :=
  [(1, 1), (2, 4), (3, 12), (4, 36), (5, 100), (6, 296),
   (7, 924), (8, 3276), (9, 12672), (10, 52004), (11, 217776)]

def sumBridge10 : List (Nat × Nat) → Nat
  | [] => 0
  | p :: rest =>
    (if Nat.ble p.1 10 then p.2 * (5 ^ p.1) * (21 ^ (10 - p.1)) else 0) + sumBridge10 rest

def sumBridge11 : List (Nat × Nat) → Nat
  | [] => 0
  | p :: rest =>
    (if Nat.ble p.1 11 then p.2 * (25 ^ p.1) * (106 ^ (11 - p.1)) else 0) + sumBridge11 rest

def sec3SawBridgeAndBesselCertOK : Bool :=
  let bridge10OK := natLt (21 ^ 10) (sumBridge10 sawBridgeCounts11)
  let bridge11OK := natLt (106 ^ 11) (sumBridge11 sawBridgeCounts11)
  let bessel099OK := natLt (25 * 249801) (59400 * 106)
  let smallBeta16OK := natLt (11 ^ 13) (4 * (10 ^ 13))
  bridge10OK && bridge11OK && bessel099OK && smallBeta16OK

-- ============================================================================
-- Field 4 (Section 4, Theorem 4.1): Calibrated Two-Wilson Marked-Transfer Constants
-- ============================================================================

def sec4MarkTwoWilsonCertOK : Bool :=
  let d := 362880
  let piOK := Nat.beq (d / 2 + d / 160 + d / 3) (d / 24 + d / 896 + d / 81 + 47 * (d / 60) + 407)
  let expOK := natLt 6600 (3 * 2209) && natLt 1650 2209 && natLt (8 * 1025 * 826) (3 * 1024 * 2209)
  let varOK := natLt (88 * (4 * 10000 + 512)) (512 * 10000) && natLt 40 88
  let purOK := natLt (100 * 100 * 4 * 457) (99 * 99 * 3 * 625) && natLt (2 * 625) (3 * 457)
  piOK && expOK && varOK && purOK

-- ============================================================================
-- Field 5 (Section 5, Theorem 5.1 & Complete Row 1981 Strip Exit Repair):
-- Center-Orbit Seam Cancellation & Full Repaired 0.468 / 0.472 Strip Exits
-- ============================================================================

structure IrxBallSpec where
  betaNum : Nat
  betaDen : Nat
  rNum : Nat
  rDen : Nat
  sNum : Nat
  sDen : Nat
  oneMinusQDen : Nat
  oneMinusQNum : Nat
  dNum : Nat
  dDen : Nat
  g : Nat
  nMinus : Nat
  h : Nat
  kExp : Nat

def checkIrxBall (b : IrxBallSpec) : Bool :=
  let n0 := 4 * (2 ^ b.kExp)
  let kTrunc := n0 / 16
  let geomOK :=
    Nat.beq (n0 % 2) 0 &&
    Nat.ble (8 * (b.h + 3)) n0 &&
    Nat.ble 400 kTrunc &&
    natLt (n0 / 4 + 2 * natMax1 (kTrunc - 1) + b.h + 1) (n0 / 2)
  let sPowLb := pow2kFloorRatio b.sNum b.sDen b.kExp
  let pow2Lb := 2 ^ 400
  let sixBetaPlusRNum := 6 * b.betaNum * b.rDen + b.rNum * b.betaDen
  let sixBetaPlusRDen := b.betaDen * b.rDen
  let prefNum := b.dNum * b.g * sixBetaPlusRNum * b.oneMinusQDen
  let prefDen := b.dDen * sixBetaPlusRDen * b.nMinus * b.oneMinusQNum
  let volQ := (256 * n0) ^ 4
  let cubTruncOK := Nat.ble (27 * volQ * 4 * b.rNum) (5 * b.rDen * pow2Lb)
  let cubDobrOK := Nat.ble (27 * volQ * prefNum * (n0 ^ 4)) (80 * prefDen * sPowLb)
  let nSp3 := (512 * n0) ^ 3
  let purTruncOK := Nat.ble (1000 * 8 * nSp3 * n0 * b.rNum) (b.rDen * pow2Lb)
  let purDobrOK := Nat.ble (1000 * 2 * prefNum * nSp3 * (n0 ^ 2)) (12 * prefDen * sPowLb)
  geomOK && natLt 0 sPowLb && natLt 0 prefDen &&
  cubTruncOK && cubDobrOK && purTruncOK && purDobrOK

structure Strip3TypeCert where
  nSide : Nat
  xNum : Nat
  lamNum : Nat
  vNum : Nat
  rDenPow : Nat
  sNum : Nat
  sDen : Nat
  kExp : Nat
  Ani : Nat
  Ane : Nat
  Ae : Nat
  Pi : Nat
  Pe : Nat
  Oi : Nat
  Oe : Nat
  Rni : Nat
  Rne : Nat
  Re : Nat
  Uni : Nat
  Une : Nat
  Ue : Nat
  Yi : Nat
  Ye : Nat
  Tni : Nat
  Tne : Nat
  Te : Nat
  Wni : Nat
  Wne : Nat
  We : Nat
  Zi : Nat
  Ze : Nat
  jStar10 : Nat
  zMax : Nat

def checkStrip3TypeRepaired (c : Strip3TypeCert) : Bool :=
  let D := 10000
  let xN := c.xNum
  let xD := 1000
  let orderHypOK :=
    Nat.ble 4 c.nSide && Nat.ble 1 c.rDenPow && Nat.ble 10 c.jStar10 &&
    natLt 20 c.lamNum && Nat.ble c.lamNum c.vNum &&
    Nat.ble c.Ani c.Ane && Nat.ble c.Uni c.Une && Nat.ble c.Wni c.Wne
  if !orderHypOK then false
  else
    let Amax := natMax3 c.Ani c.Ane c.Ae
    let Pmax := natMax c.Pi c.Pe
    let Omax := natMax c.Oi c.Oe
    let piOK := Nat.ble (4 * D * xD + xN * (4 * c.Ani + c.Pi + Pmax)) (c.Pi * xD)
    let peOK := Nat.ble ((80 + c.lamNum) * D * xD + xN * (80 * c.Ane + c.lamNum * c.Ae + 20 * c.Pi)) (20 * c.Pe * xD)
    let oiOK := Nat.ble (xN * (4 * c.Ani + c.Oi + Omax)) (c.Oi * xD)
    let oeOK := Nat.ble (xN * (80 * c.Ane + c.lamNum * c.Ae + 20 * c.Oi)) (20 * c.Oe * xD)
    let Bni11 := xN * ((3 * c.Ani + c.Ane) * D + natMax (c.Oi * D) (c.Rni * Amax))
    let Bne11_20 := xN * ((20 * (2 * c.Ane + c.Ani) + c.lamNum * c.Ae) * D + 20 * natMax (c.Oe * D) (c.Rne * Amax))
    let Be11_20 := xN * (80 * c.Ane * D + natMax (20 * c.Oe * D) (c.Re * c.lamNum * Amax))
    let aniOK := Nat.ble (D * D * xD + Bni11 + xN * c.Pi * D) (c.Ani * D * xD)
    let aneOK := Nat.ble (20 * D * D * xD + Bne11_20 + 20 * xN * c.Pe * D) (20 * c.Ane * D * xD)
    let aeOK  := Nat.ble (c.lamNum * D * D * xD + Be11_20 + 20 * xN * c.Pe * D) (c.lamNum * c.Ae * D * xD)
    let rniOK := Nat.ble (xN * (D * D * xD + Bni11)) (c.Rni * D * xD * xD)
    let rneOK := Nat.ble (xN * (20 * D * D * xD + Bne11_20)) (20 * c.Rne * D * xD * xD)
    let reOK  := Nat.ble (xN * (c.lamNum * D * D * xD + Be11_20)) (c.lamNum * c.Re * D * xD * xD)
    let Umax := natMax3 c.Uni c.Une c.Ue
    let Ymax := natMax c.Yi c.Ye
    let yiOK := Nat.ble (c.vNum * D * xD + 20 * xN * (4 * c.Uni + c.Yi + Ymax)) (20 * c.Yi * xD)
    let yeOK := Nat.ble (c.vNum * D * xD + xN * (80 * c.Une + c.lamNum * c.Ue + 20 * c.Yi)) (20 * c.Ye * xD)
    let Cni11 := natMax (xN * (3 * c.Uni + c.Une + c.Yi) * D) (c.Tni * D * xD + xN * ((3 * c.Uni + c.Une) * D + c.Rni * Umax))
    let Cne11_20 := natMax (xN * (20 * (2 * c.Une + c.Uni + c.Ye) + c.lamNum * c.Ue) * D) (20 * c.Tne * D * xD + xN * ((20 * (2 * c.Une + c.Uni) + c.lamNum * c.Ue) * D + 20 * c.Rne * Umax))
    let Ce11_20 := natMax (20 * xN * (4 * c.Une + c.Ye) * D) (c.Te * c.lamNum * D * xD + xN * (80 * c.Une * D + c.Re * c.lamNum * Umax))
    let uniOK := Nat.ble (D * D * xD + Cni11 + xN * c.Yi * D) (c.Uni * D * xD)
    let uneOK := Nat.ble (20 * D * D * xD + Cne11_20 + 20 * xN * c.Ye * D) (20 * c.Une * D * xD)
    let ueOK  := Nat.ble (c.vNum * D * D * xD + Ce11_20 + 20 * xN * c.Ye * D) (c.lamNum * c.Ue * D * xD)
    let tniOK := Nat.ble (xN * (D * D * xD + Cni11)) (c.Tni * D * xD * xD)
    let tneOK := Nat.ble (xN * (20 * D * D * xD + Cne11_20)) (20 * c.Tne * D * xD * xD)
    let teOK  := Nat.ble (xN * (c.vNum * D * D * xD + Ce11_20)) (c.lamNum * c.Te * D * xD * xD)
    let Wmax := natMax3 c.Wni c.Wne c.We
    let Zmax := natMax c.Zi c.Ze
    let ziOK := Nat.ble (c.vNum * D * xD + 20 * xN * (4 * c.Wni + c.Zi + Zmax)) (20 * c.Zi * xD)
    let zeOK := Nat.ble (c.vNum * D * xD + xN * (80 * c.Wne + c.lamNum * c.We + 20 * c.Zi)) (20 * c.Ze * xD)
    let rootOKFor (nc : Nat) : Bool :=
      Nat.ble ((D + nc * c.Tni) * D * xD + xN * ((3 * c.Wni + c.Wne + (2 - nc) * c.Zi) * D + nc * c.Rni * Wmax)) (c.Wni * D * xD) &&
      Nat.ble (20 * (D + nc * c.Tne) * D * xD + xN * ((20 * (2 * c.Wne + c.Wni + (2 - nc) * c.Ze) + c.lamNum * c.We) * D + 20 * nc * c.Rne * Wmax)) (20 * c.Wne * D * xD) &&
      Nat.ble ((c.vNum * D + nc * c.Te * c.lamNum) * D * xD + xN * (80 * c.Wne * D + nc * c.Re * c.lamNum * Wmax + 20 * (2 - nc) * c.Ze * D)) (c.lamNum * c.We * D * xD)
    let remNi20 := 20 * (2 * c.Wni + c.Wne)
    let remNe20 := 20 * (c.Wne + c.Wni) + natMax (20 * c.Wne) (c.lamNum * c.We)
    let cNiNum (nc : Nat) : Nat := xN * (20 * (D + nc * c.Tni) * D * xD + xN * (remNi20 * D + 20 * nc * c.Rni * Wmax + 20 * (2 - nc) * c.Zi * D))
    let cNeNum (nc : Nat) : Nat := xN * (20 * (D + nc * c.Tne) * D * xD + xN * (remNe20 * D + 20 * nc * c.Rne * Wmax + 20 * (2 - nc) * c.Ze * D))
    let cNi := natMax (cNiNum 1) (cNiNum 2)
    let cNe := natMax (cNeNum 1) (cNeNum 2)
    let cPl := xN * natMax3 (c.lamNum * c.We) (20 * c.Zi) (20 * c.Ze) * D * xD
    let cDen := 20 * D * D * xD * xD
    let N := c.nSide
    let alphaNumN := 4 * N * (N - 2) * cNi + 16 * N * cNe
    let alphaDenN := 2 * N * N * cDen
    let alphaNumP := 20 * (4 * N * (N - 1) * cNi + 8 * N * cNe + (2 * N + 2) * cPl)
    let alphaDenP := c.vNum * N * (N + 1) * cDen
    let jCapRepairedOK :=
      Nat.ble (10 * Wmax) (c.jStar10 * D) &&
      Nat.ble (10 * Umax * xD * D + xN * Amax * c.jStar10 * D) (c.jStar10 * D * xD * D) &&
      Nat.ble (10 * c.Yi * xD + xN * c.Pi * c.jStar10) (10 * c.zMax * D * xD) &&
      Nat.ble (10 * c.Ye * xD + xN * c.Pe * c.jStar10) (10 * c.zMax * D * xD) &&
      Nat.ble c.Zi (c.zMax * D) && Nat.ble c.Ze (c.zMax * D) &&
      Nat.ble (c.lamNum * c.jStar10) (200 * c.zMax) &&
      Nat.ble (200 * c.zMax) (c.vNum * c.jStar10)
    let Mw := 32 * c.rDenPow
    let kNum := (2 * Mw - 1) * (Mw - 1) * 1732 + 2 * Mw * 1000
    let kDen := 8 * (Mw - 1) * (Mw - 1) * 1732
    let tauDen := c.sDen * kDen
    let tauNum := natMax tauDen (4 * c.sNum * kNum)
    let minCheckOK := Nat.ble (c.vNum * (N + 1)) (40 * N)
    let rhoNum := 3 * (c.sNum ^ 3)
    let rhoDen := 64 * c.rDenPow * (c.sDen ^ 3)
    let denCommon := 10 * tauDen * rhoDen
    let subTerm := (c.jStar10 - 10) * (tauNum - tauDen) * rhoDen + 10 * c.zMax * tauDen * rhoNum
    let posDenOK := natLt subTerm denCommon
    if !posDenOK then false
    else
      let den17 := denCommon - subTerm
      let q17BranchOK (aN aD : Nat) : Bool :=
        let num17 :=
          10 * aN * tauNum * rhoDen * c.vNum * (N + 1) +
          10 * aD * c.zMax * 40 * N * tauDen * rhoNum
        natLt (10000 * num17) (9995 * aD * c.vNum * (N + 1) * den17)
      let dNum20 := 2 * (2 * N * (N + 1) * c.vNum + 80 * N * N)
      let irxOK := checkIrxBall {
        betaNum := 4 * xN, betaDen := xD,
        rNum := 1, rDen := c.rDenPow,
        sNum := c.sNum, sDen := c.sDen,
        oneMinusQDen := 10000, oneMinusQNum := 5,
        dNum := dNum20, dDen := 20,
        g := 1, nMinus := N * (N + 1), h := N + 3, kExp := c.kExp
      }
      piOK && peOK && oiOK && oeOK && aniOK && aneOK && aeOK && rniOK && rneOK && reOK &&
      yiOK && yeOK && uniOK && uneOK && ueOK && tniOK && tneOK && teOK &&
      ziOK && zeOK && rootOKFor 1 && rootOKFor 2 &&
      natLt alphaNumN alphaDenN && natLt alphaNumP alphaDenP &&
      jCapRepairedOK && minCheckOK &&
      q17BranchOK alphaNumN alphaDenN && q17BranchOK alphaNumP alphaDenP && irxOK

def cert0468Repaired : Strip3TypeCert := {
  nSide := 32, xNum := 117, lamNum := 23, vNum := 37, rDenPow := 1024,
  sNum := 100001, sDen := 100000, kExp := 25,
  Ani := 42466, Ane := 44280, Ae := 39838, Pi := 79325, Pe := 86870, Oi := 26380, Oe := 29176,
  Rni := 3885, Rne := 3994, Re := 3630,
  Uni := 42147, Une := 43996, Ue := 45921, Yi := 50072, Ye := 51133,
  Tni := 4249, Tne := 4450, Te := 4767,
  Wni := 43522, Wne := 45717, We := 48336, Zi := 50964, Ze := 52368,
  jStar10 := 96, zMax := 16
}

def cert0472Repaired : Strip3TypeCert := {
  nSide := 128, xNum := 118, lamNum := 23, vNum := 39, rDenPow := 256,
  sNum := 50001, sDen := 50000, kExp := 24,
  Ani := 43426, Ane := 45263, Ae := 40695, Pi := 80354, Pe := 87875, Oi := 27275, Oe := 30111,
  Rni := 4008, Rne := 4120, Re := 3741,
  Uni := 44093, Une := 46187, Ue := 48731, Yi := 52959, Ye := 54168,
  Tni := 4468, Tne := 4699, Te := 5097,
  Wni := 45648, Wne := 48134, We := 51454, Zi := 53980, Ze := 55578,
  jStar10 := 106, zMax := 17
}

def countEvenParityMasks : List Nat → Nat
  | [] => 0
  | mask :: rest =>
    let par := (mask % 2 + (mask / 2) % 2 + (mask / 4) % 2 + (mask / 8) % 2) % 2
    (if Nat.beq par 0 then 1 else 0) + countEvenParityMasks rest

def sec5CenterOrbitRgAndStripRepairCertOK : Bool :=
  let orbitZeroOK := Nat.beq (countEvenParityMasks (rangeList 16)) 8
  let qFib0380OK := natLt 133097090 135691641
  orbitZeroOK && qFib0380OK &&
  checkStrip3TypeRepaired cert0468Repaired && checkStrip3TypeRepaired cert0472Repaired

-- ============================================================================
-- Field 6 (Section 6, Lemma 6.1 & Theorem 6.2):
-- Bessel Curvature Polynomial Identity & Q_{8x8} (0.4920) / Q_{12x12} (0.5000) / Height (0.52021) IR-X Exits
-- ============================================================================

def checkLemma61CurvPolyAt (k : Nat) : Bool :=
  let j := k + 1
  let lhs := (j + 2) * (j + 3) * (j + 3) * (j + 4)
  let rhs := 24 * (2 * j + 3) + 6 * j * (j + 3) * (j + 4) + j * k * (j * j + 7 * j + 18)
  Nat.beq lhs rhs

def irxSpecQ8x8At04920 : IrxBallSpec := {
  betaNum := 123, betaDen := 250, rNum := 3, rDen := 25600000,
  sNum := 88003, sDen := 88000, oneMinusQDen := 2000, oneMinusQNum := 3,
  dNum := 25256, dDen := 25, g := 1, nMinus := 72, h := 11, kExp := 28
}

def irxSpecQ12x12At05000 : IrxBallSpec := {
  betaNum := 1, betaDen := 2, rNum := 1, rDen := 9472000,
  sNum := 20001, sDen := 20000, oneMinusQDen := 1000, oneMinusQNum := 3,
  dNum := 57036, dDen := 25, g := 1, nMinus := 156, h := 15, kExp := 28
}

def irxSpecHeight052021 : IrxBallSpec :=
  let nHt := 2 ^ 31
  let bHt := 6 * nHt * nHt + 2 * nHt
  let hHt := nHt + 3
  let nMinHt := nHt * (nHt + 1)
  let nPlusHt := 2 * nHt * nHt
  let e8 := 100000000
  {
    betaNum := 52021, betaDen := 100000, rNum := 399, rDen := 64 * e8 * bHt,
    sNum := 8 * hHt * e8 + 399, sDen := 8 * hHt * e8,
    oneMinusQDen := 2 * e8, oneMinusQNum := 399,
    dNum := 12 * nMinHt + 4 * nPlusHt, dDen := 1,
    g := 1, nMinus := nMinHt, h := hHt, kExp := 64
  }

def sec6StrongAlternatingStarCertOK : Bool :=
  let polyOK := (rangeList 8).all checkLemma61CurvPolyAt
  let qMarginsOK := natLt (398590533 * 1000) (997 * 400000000) && natLt (3575162633 * 500) (497 * 3600000000)
  let uHt := 258531
  let aHt := 258974
  let e8 := 100000000
  let htPremOK :=
    Nat.ble uHt (2 * aHt) && Nat.ble (2 * aHt) (3 * uHt) &&
    natLt ((176085443407 * 132808441856 + 1021047 * 176087500000) * e8 + 399 * 176087500000 * 132808441856)
          (e8 * 176087500000 * 132808441856)
  polyOK && qMarginsOK && htPremOK &&
  checkIrxBall irxSpecQ8x8At04920 && checkIrxBall irxSpecQ12x12At05000 && checkIrxBall irxSpecHeight052021

-- ============================================================================
-- Field 7 (Section 7, Theorem 7.1): Shell Budget & L_c=2 RG Entry Ordering to 3/10
-- ============================================================================

def sec7RgEntry0300CertOK : Bool :=
  let shellPowOK := natLt (5 * (501 ^ 4)) (6 * (500 ^ 4))
  let qSurvOK := natLt (242094171069 * 100) (61 * 399746591800) && natLt (352360559 * 4) (3 * 500212165)
  let rhoOK := natLt (19371477399649480012923 * 1000) (991 * 19550000000000000000000)
  let orderOK :=
    natLt (21 * 9) (2 * 100) && natLt (2 * 4) (1 * 9) &&
    natLt (1 * 250) (69 * 4) && natLt (69 * 27) (8 * 250) && natLt (8 * 10) (3 * 27)
  shellPowOK && qSurvOK && rhoOK && orderOK

-- ============================================================================
-- Field 8 (Section 8, Theorems 8.1 & 8.2 & Corollary 8.3):
-- Klein-K_4 4-Chromatic Plaquette-Rainbow Partition on (Z/2Z)^4, Two-Wilson Constants & (BN') Sharpening
-- ============================================================================

def chiColorZ24 (x mu : Nat) : Nat :=
  let x0 := x % 2
  let x1 := (x / 2) % 2
  let x2 := (x / 4) % 2
  let x3 := (x / 8) % 2
  if Nat.beq mu 0 then 2 * ((x1 + x3) % 2) + ((x2 + x3) % 2)
  else if Nat.beq mu 1 then 2 * ((x0 + x2) % 2) + ((x2 + x3 + 1) % 2)
  else if Nat.beq mu 2 then 2 * ((x1 + x3 + 1) % 2) + ((x0 + x1 + 1) % 2)
  else 2 * ((x0 + x2 + 1) % 2) + ((x0 + x1) % 2)

def flipSiteBitZ24 (x mu : Nat) : Nat :=
  let b0 := (x % 2 + (if Nat.beq mu 0 then 1 else 0)) % 2
  let b1 := ((x / 2) % 2 + (if Nat.beq mu 1 then 1 else 0)) % 2
  let b2 := ((x / 4) % 2 + (if Nat.beq mu 2 then 1 else 0)) % 2
  let b3 := ((x / 8) % 2 + (if Nat.beq mu 3 then 1 else 0)) % 2
  b0 + 2 * b1 + 4 * b2 + 8 * b3

def countEdgesOfColorOnSites (c : Nat) : List Nat → Nat
  | [] => 0
  | x :: rest =>
    (if Nat.beq (chiColorZ24 x 0) c then 1 else 0) + (if Nat.beq (chiColorZ24 x 1) c then 1 else 0) +
    (if Nat.beq (chiColorZ24 x 2) c then 1 else 0) + (if Nat.beq (chiColorZ24 x 3) c then 1 else 0) +
    countEdgesOfColorOnSites c rest

def checkPlaquetteRainbowZ24 (x mu nu : Nat) : Bool :=
  if natLt mu nu then
    let xm := flipSiteBitZ24 x mu
    let xn := flipSiteBitZ24 x nu
    let mask := (2 ^ chiColorZ24 x mu) + (2 ^ chiColorZ24 xm nu) + (2 ^ chiColorZ24 xn mu) + (2 ^ chiColorZ24 x nu)
    Nat.beq mask 15
  else true

def qBasisIdx (a b : Nat) : Nat :=
  if Nat.beq a 0 then b
  else if Nat.beq b 0 then a
  else if Nat.beq a b then 0
  else 6 - a - b

def qBasisNeg (a b : Nat) : Bool :=
  if Nat.beq a 0 || Nat.beq b 0 then false
  else if Nat.beq a b then true
  else (Nat.beq a 2 && Nat.beq b 1) || (Nat.beq a 3 && Nat.beq b 2) || (Nat.beq a 1 && Nat.beq b 3)

def boolEq (a b : Bool) : Bool := (a && b) || (!a && !b)

def cor83UnitTermPM (w q c comp j : Nat) : Nat × Nat :=
  let lHit := Nat.beq (qBasisIdx j q) c && Nat.beq (qBasisIdx j w) comp
  let lSame := boolEq (qBasisNeg j q) (qBasisNeg j w)
  let rHit := Nat.beq (qBasisIdx q j) c && Nat.beq (qBasisIdx w j) comp
  let rSame := boolEq (qBasisNeg q j) (qBasisNeg w j)
  let lp : Nat × Nat := if lHit then (if lSame then (1, 0) else (0, 1)) else (0, 0)
  let rp : Nat × Nat := if rHit then (if rSame then (1, 0) else (0, 1)) else (0, 0)
  addPM lp rp

def checkCor83QuatAt (w q c comp : Nat) : Bool :=
  let t12 := addPM (cor83UnitTermPM w q c comp 1) (cor83UnitTermPM w q c comp 2)
  let tot := addPM t12 (cor83UnitTermPM w q c comp 3)
  let rhsPos := if Nat.beq w q && Nat.beq c comp then 2 else 0
  let rhsNeg := if Nat.beq c w && Nat.beq q comp then 2 else 0
  Nat.beq (tot.1 + rhsNeg) (tot.2 + rhsPos)

def sec8ChromaticRainbowCertOK : Bool :=
  let sites16 := rangeList 16
  let dirs4 := rangeList 4
  let countsOK := dirs4.all (fun c => Nat.beq (countEdgesOfColorOnSites c sites16) 16)
  let rainbowOK :=
    sites16.all (fun x =>
      dirs4.all (fun mu =>
        dirs4.all (fun nu => checkPlaquetteRainbowZ24 x mu nu)))
  let quatIdOK :=
    dirs4.all (fun w =>
      dirs4.all (fun q =>
        dirs4.all (fun c =>
          dirs4.all (fun comp => checkCor83QuatAt w q c comp))))
  let expConstsOK := natLt (271 * 720) (1957 * 100) && natLt (128 * (100 ^ 5)) (271 ^ 5) && natLt 216 225
  let d51 := 20 * 3240 + 408 * 171
  let bn5150OK :=
    Nat.beq (5 * 3 + 1 * 2) 17 &&
    natLt (47241 * 400) (87 * 87 * 2500) &&
    Nat.beq ((d51 + 12 * 85 * 171) * 14952) (12 * d51 * 2861) &&
    natLt (2861 * 256) (49 * 14952) && natLt (49 * 125) (24 * 256) &&
    natLt (4 * 51 * 51 * 2861 * 5) (4 * 50 * 50 * 14952)
  let d28 := 100 * 3240 + 408 * 969
  let bn2825OK :=
    natLt (55801 * 10000) (473 * 473 * 2500) &&
    Nat.beq ((d28 + 12 * 85 * 969) * 239784) (12 * d28 * 47437) &&
    Nat.beq (4 * 28 * 28 * 47437 * 4) 595049728 &&
    Nat.beq (25 * 25 * 239784 * 4) 599460000 &&
    natLt 595049728 599460000
  let bnForestOK :=
    natLt (96 * 25) (49 * 49) &&
    natLt (199 * (7 * 10 * 99 * 99 + 49 * 16 * 100) * 51) (25 * 198 * 160 * 99 * 99)
  let dm1 := 20 * 2835 + 353 * 171
  let dm3 := 50 * 2835 + 353 * 447
  let bnMatchOK :=
    Nat.beq (15 * 21 + 19 * 2) 353 &&
    Nat.beq ((56 * dm1 + 12 * 15 * 353 * 171) * 2185176) (12 * 56 * dm1 * 483913) &&
    natLt (479 * 2185176) (483913 * 2328) &&
    natLt (483913 * 9) (2 * 2185176) &&
    natLt 50146 (112 * 112 * 4) &&
    Nat.beq ((56 * dm3 + 12 * 15 * 353 * 447) * 16774296) (12 * 56 * dm3 * 3764723) &&
    natLt (1243 * 16774296) (3764723 * 5976) &&
    natLt (4 * 211 * 211 * 3764723) (200 * 200 * 16774296)
  countsOK && rainbowOK && quatIdOK && expConstsOK && bn5150OK && bn2825OK && bnForestOK && bnMatchOK

-- ============================================================================
-- Master Certificate
-- ============================================================================

structure CruxCarbon3MasterCertificate : Prop where
  field1Sec1Watson : sec1WatsonPolynomialCertOK = true
  field2Sec2Dia : sec2DiaG23AndCliffordCertOK = true
  field3Sec3Saw : sec3SawBridgeAndBesselCertOK = true
  field4Sec4Mark : sec4MarkTwoWilsonCertOK = true
  field5Sec5RgAndStrip : sec5CenterOrbitRgAndStripRepairCertOK = true
  field6Sec6Strong : sec6StrongAlternatingStarCertOK = true
  field7Sec7RgEntry : sec7RgEntry0300CertOK = true
  field8Sec8Chromatic : sec8ChromaticRainbowCertOK = true

theorem crux_carbon3_master_certificate : CruxCarbon3MasterCertificate where
  field1Sec1Watson := by decide +kernel
  field2Sec2Dia := by decide +kernel
  field3Sec3Saw := by decide +kernel
  field4Sec4Mark := by decide +kernel
  field5Sec5RgAndStrip := by decide +kernel
  field6Sec6Strong := by decide +kernel
  field7Sec7RgEntry := by decide +kernel
  field8Sec8Chromatic := by decide +kernel

end CruxCarbon3

#print axioms CruxCarbon3.crux_carbon3_master_certificate
"""


class LeanTok(NamedTuple):
    kind: str
    text: str
    line: int
    col: int


LEAN4_KEYWORDS = frozenset({
    "import", "set_option", "namespace", "end", "def", "structure", "theorem",
    "where", "let", "rec", "if", "then", "else", "fun", "by", "decide", "kernel",
})
LEAN4_ALLOWED_OPTIONS = frozenset({
    "autoImplicit", "maxRecDepth", "maxHeartbeats", "exponentiation.threshold",
})
LEAN4_INIT_TYPES = frozenset({"Nat", "Bool", "List", "Prop"})
LEAN4_INIT_CONSTS = frozenset({"true", "false"})
LEAN4_INIT_QUALIFIED = frozenset({"Nat.ble", "Nat.beq"})
LEAN4_INIT_PROJECTIONS = frozenset({"all", "1", "2"})
LEAN4_EXPR_OPS = frozenset({"+", "-", "*", "/", "%", "^", "&&", "||", "!", "++", "::", ","})


def strip_lean_comments(src: str) -> str:
    """Replace Lean 4 line (`-- ...`) and nested block (`/- ... -/`) comments with spaces, preserving line/col."""
    out: list[str] = []
    n = len(src)
    i = 0
    block_depth = 0
    while i < n:
        ch = src[i]
        nxt = src[i + 1] if i + 1 < n else ""
        if block_depth > 0:
            if ch == "/" and nxt == "-":
                block_depth += 1
                out.append("  ")
                i += 2
            elif ch == "-" and nxt == "/":
                block_depth -= 1
                out.append("  ")
                i += 2
            else:
                out.append("\n" if ch == "\n" else " ")
                i += 1
        else:
            if ch == "/" and nxt == "-":
                block_depth = 1
                out.append("  ")
                i += 2
            elif ch == "-" and nxt == "-":
                while i < n and src[i] != "\n":
                    out.append(" ")
                    i += 1
            else:
                if ch == '"':
                    raise AssertionError("Unexpected string literal in CruxCarbon3.lean")
                out.append(ch)
                i += 1
    assert block_depth == 0, "Unclosed block comment in Lean source"
    return "".join(out)


def tokenize_lean_code(stripped: str) -> list[LeanTok]:
    tokens: list[LeanTok] = []
    multi_ops = (":=", "=>", "::", "++", "&&", "||")
    single_punct = set("()[],:|!+-*/%^={}\u2192\u00d7")
    for line_idx, line_str in enumerate(stripped.splitlines(), start=1):
        col = 0
        m = len(line_str)
        while col < m:
            ch = line_str[col]
            if ch in (" ", "\t"):
                col += 1
                continue
            if line_str.startswith("#print", col) and (col + 6 == m or not (line_str[col + 6].isalnum() or line_str[col + 6] in "_'")):
                tokens.append(LeanTok("HASH_CMD", "#print", line_idx, col))
                col += 6
                continue
            matched_multi = False
            for op in multi_ops:
                if line_str.startswith(op, col):
                    tokens.append(LeanTok("PUNCT", op, line_idx, col))
                    col += len(op)
                    matched_multi = True
                    break
            if matched_multi:
                continue
            if ch == "." and col > 0 and line_str[col - 1] != " " and col + 1 < m and (line_str[col + 1].isalnum() or line_str[col + 1] == "_"):
                j = col + 1
                while j < m and (line_str[j].isalnum() or line_str[j] in "_'"):
                    j += 1
                tokens.append(LeanTok("DOT_PROJ", line_str[col + 1 : j], line_idx, col + 1))
                col = j
                continue
            if ch.isalpha() or ch == "_":
                j = col + 1
                while j < m and (line_str[j].isalnum() or line_str[j] in "_'"):
                    j += 1
                tokens.append(LeanTok("IDENT", line_str[col:j], line_idx, col))
                col = j
                continue
            if ch.isdigit():
                j = col + 1
                while j < m and line_str[j].isdigit():
                    j += 1
                tokens.append(LeanTok("INT", line_str[col:j], line_idx, col))
                col = j
                continue
            if ch in single_punct:
                tokens.append(LeanTok("PUNCT", ch, line_idx, col))
                col += 1
                continue
            raise AssertionError(f"Unexpected character {ch!r} at Lean line {line_idx}, col {col}")
    return tokens


def audit_lean_identifiers_and_scopes(lean_src: str) -> dict:
    """
    Static identifier and lexical-scope verifier for `CruxCarbon3.lean` under
    `import Init` + `set_option autoImplicit false`:
      - Strips all `--` and nested `/- ... -/` comments.
      - Walks every top-level command, `structure`, `def`, `theorem`, and `#print axioms`
        in source order (enforcing definition-before-use, parameter/let/let-rec/fun/pattern
        lexical scopes, structure literal field completeness, and typed field projections).
      - Independently sweeps all raw `[A-Za-z_][A-Za-z0-9_']*` tokens outside comments and
        asserts 100% 1-to-1 coverage so zero identifier tokens can escape validation.
    """
    stripped = strip_lean_comments(lean_src)
    tokens = tokenize_lean_code(stripped)
    visited_alpha: set[tuple[int, int, str]] = set()

    def mark_tok(tok: LeanTok) -> None:
        if tok.kind == "HASH_CMD" and tok.text == "#print":
            visited_alpha.add((tok.line, tok.col + 1, "print"))
        elif tok.kind in ("IDENT", "DOT_PROJ") and (tok.text[0].isalpha() or tok.text[0] == "_"):
            visited_alpha.add((tok.line, tok.col, tok.text))

    defined_values: set[str] = set()
    defined_types: set[str] = set()
    struct_fields: dict[str, set[str]] = {}
    active_ns: str | None = None
    file_ns: str | None = None
    saw_import_init = False
    saw_auto_implicit_false = False

    def find_matching(toks: list[LeanTok], open_idx: int, open_sym: str, close_sym: str, limit: int) -> int:
        depth = 0
        for idx in range(open_idx, limit):
            if toks[idx].kind == "PUNCT":
                if toks[idx].text == open_sym:
                    depth += 1
                elif toks[idx].text == close_sym:
                    depth -= 1
                    if depth == 0:
                        return idx
        raise AssertionError(f"Unclosed {open_sym!r} at Lean line {toks[open_idx].line}")

    def check_type_tokens(toks: list[LeanTok], start: int, stop: int) -> None:
        assert start < stop, "Empty type annotation in Lean source"
        for idx in range(start, stop):
            tk = toks[idx]
            if tk.kind == "IDENT":
                if tk.text not in (LEAN4_INIT_TYPES | defined_types):
                    raise AssertionError(f"Unresolved Lean type identifier {tk.text!r} at line {tk.line}")
                mark_tok(tk)
            elif tk.kind == "PUNCT" and tk.text in ("(", ")", "\u2192", "\u00d7"):
                continue
            else:
                raise AssertionError(f"Unexpected token {tk.text!r} in type at line {tk.line}")

    def parse_binders_and_ret_type(
        toks: list[LeanTok], start: int, stop: int
    ) -> tuple[set[str], dict[str, str]]:
        params: set[str] = set()
        param_types: dict[str, str] = {}
        idx = start
        while idx < stop and toks[idx].kind == "PUNCT" and toks[idx].text == "(":
            close_p = find_matching(toks, idx, "(", ")", stop)
            colon_idx = -1
            for k in range(idx + 1, close_p):
                if toks[k].kind == "PUNCT" and toks[k].text == ":":
                    colon_idx = k
                    break
            assert colon_idx > idx + 1, f"Malformed binder at line {toks[idx].line}"
            p_names: list[str] = []
            for k in range(idx + 1, colon_idx):
                ptk = toks[k]
                assert ptk.kind == "IDENT", f"Expected parameter identifier at line {ptk.line}"
                assert ptk.text not in (LEAN4_KEYWORDS | LEAN4_INIT_TYPES | LEAN4_INIT_CONSTS), (
                    f"Reserved name {ptk.text!r} used as parameter at line {ptk.line}"
                )
                assert ptk.text not in params, f"Duplicate parameter {ptk.text!r} at line {ptk.line}"
                mark_tok(ptk)
                params.add(ptk.text)
                p_names.append(ptk.text)
            check_type_tokens(toks, colon_idx + 1, close_p)
            if close_p - (colon_idx + 1) == 1 and toks[colon_idx + 1].kind == "IDENT":
                tname = toks[colon_idx + 1].text
                if tname in struct_fields:
                    for pn in p_names:
                        param_types[pn] = tname
            idx = close_p + 1
        if idx < stop:
            assert toks[idx].kind == "PUNCT" and toks[idx].text == ":", (
                f"Expected ':' for return type at line {toks[idx].line}, got {toks[idx].text!r}"
            )
            check_type_tokens(toks, idx + 1, stop)
        return params, param_types

    def extract_pattern_vars(toks: list[LeanTok], start: int, stop: int) -> set[str]:
        pvars: set[str] = set()
        for idx in range(start, stop):
            tk = toks[idx]
            if tk.kind == "IDENT":
                assert tk.text not in (LEAN4_KEYWORDS | LEAN4_INIT_TYPES | LEAN4_INIT_CONSTS), (
                    f"Invalid pattern identifier {tk.text!r} at line {tk.line}"
                )
                assert tk.text not in pvars, f"Duplicate pattern variable {tk.text!r} at line {tk.line}"
                mark_tok(tk)
                pvars.add(tk.text)
            elif tk.kind == "INT":
                continue
            elif tk.kind == "PUNCT" and tk.text in ("[", "]", "::", "+", ","):
                continue
            else:
                raise AssertionError(f"Unexpected token {tk.text!r} in pattern at line {tk.line}")
        return pvars

    def split_depth0_commas(toks: list[LeanTok], start: int, stop: int) -> list[tuple[int, int]]:
        if start == stop:
            return []
        segs: list[tuple[int, int]] = []
        depth = 0
        seg_start = start
        for idx in range(start, stop):
            tk = toks[idx]
            if tk.kind == "PUNCT":
                if tk.text in ("(", "[", "{"):
                    depth += 1
                elif tk.text in (")", "]", "}"):
                    depth -= 1
                elif tk.text == "," and depth == 0:
                    segs.append((seg_start, idx))
                    seg_start = idx + 1
        assert depth == 0
        segs.append((seg_start, stop))
        return segs

    def check_expr(
        toks: list[LeanTok], start: int, stop: int, scope: set[str], var_types: dict[str, str]
    ) -> None:
        assert start < stop, "Empty expression in Lean source"
        i = start
        while i < stop:
            tk = toks[i]
            if tk.kind == "PUNCT" and tk.text == "{":
                close_b = find_matching(toks, i, "{", "}", stop)
                entries = split_depth0_commas(toks, i + 1, close_b)
                seen_fields: set[str] = set()
                for es, ee in entries:
                    if es == ee:
                        continue
                    assert ee - es >= 3 and toks[es].kind == "IDENT" and toks[es + 1].kind == "PUNCT" and toks[es + 1].text == ":=", (
                        f"Malformed structure field assignment at line {toks[es].line}"
                    )
                    fname = toks[es].text
                    assert fname not in seen_fields, f"Duplicate field {fname!r} in structure literal at line {toks[es].line}"
                    mark_tok(toks[es])
                    seen_fields.add(fname)
                    check_expr(toks, es + 2, ee, scope, var_types)
                matched_structs = [sname for sname, sfs in struct_fields.items() if sfs == seen_fields]
                assert len(matched_structs) == 1, (
                    f"Structure literal fields at line {tk.line} do not match any declared structure: {sorted(seen_fields)}"
                )
                i = close_b + 1
                continue

            if tk.kind == "PUNCT" and tk.text == "(":
                close_p = find_matching(toks, i, "(", ")", stop)
                if i + 1 < close_p and toks[i + 1].kind == "IDENT" and toks[i + 1].text == "fun":
                    mark_tok(toks[i + 1])
                    arrow_idx = -1
                    for k in range(i + 2, close_p):
                        if toks[k].kind == "PUNCT" and toks[k].text == "=>":
                            arrow_idx = k
                            break
                    assert arrow_idx > i + 1, f"Malformed lambda at line {tk.line}"
                    lam_params: set[str] = set()
                    for k in range(i + 2, arrow_idx):
                        ptk = toks[k]
                        assert ptk.kind == "IDENT" and ptk.text not in (LEAN4_KEYWORDS | LEAN4_INIT_TYPES | LEAN4_INIT_CONSTS), (
                            f"Invalid lambda parameter {ptk.text!r} at line {ptk.line}"
                        )
                        mark_tok(ptk)
                        lam_params.add(ptk.text)
                    check_expr(toks, arrow_idx + 1, close_p, scope | lam_params, var_types)
                else:
                    check_expr(toks, i + 1, close_p, scope, var_types)
                if close_p + 1 < stop and toks[close_p + 1].kind == "DOT_PROJ":
                    proj_tk = toks[close_p + 1]
                    assert proj_tk.text in LEAN4_INIT_PROJECTIONS, (
                        f"Unsupported projection '.{proj_tk.text}' after ')' at line {proj_tk.line}"
                    )
                    mark_tok(proj_tk)
                    i = close_p + 2
                else:
                    i = close_p + 1
                continue

            if tk.kind == "PUNCT" and tk.text == "[":
                close_sq = find_matching(toks, i, "[", "]", stop)
                for es, ee in split_depth0_commas(toks, i + 1, close_sq):
                    check_expr(toks, es, ee, scope, var_types)
                i = close_sq + 1
                continue

            if tk.kind == "IDENT" and tk.text == "if":
                mark_tok(tk)
                b_depth = 0
                if_depth = 0
                then_idx = -1
                else_idx = -1
                for k in range(i + 1, stop):
                    ktk = toks[k]
                    if ktk.kind == "PUNCT":
                        if ktk.text in ("(", "[", "{"):
                            b_depth += 1
                        elif ktk.text in (")", "]", "}"):
                            b_depth -= 1
                    elif b_depth == 0 and ktk.kind == "IDENT":
                        if ktk.text == "if":
                            if_depth += 1
                        elif ktk.text == "then":
                            if if_depth == 0 and then_idx == -1:
                                then_idx = k
                        elif ktk.text == "else":
                            if if_depth == 0:
                                else_idx = k
                                break
                            if_depth -= 1
                assert then_idx != -1 and else_idx != -1, f"Malformed if/then/else at line {tk.line}"
                mark_tok(toks[then_idx])
                mark_tok(toks[else_idx])
                check_expr(toks, i + 1, then_idx, scope, var_types)
                check_expr(toks, then_idx + 1, else_idx, set(scope), dict(var_types))
                check_expr(toks, else_idx + 1, stop, set(scope), dict(var_types))
                return

            if tk.kind == "IDENT" and tk.text == "let":
                mark_tok(tk)
                col_let = tk.col
                assert i + 1 < stop
                if toks[i + 1].kind == "IDENT" and toks[i + 1].text == "rec":
                    mark_tok(toks[i + 1])
                    fn_tk = toks[i + 2]
                    assert fn_tk.kind == "IDENT" and fn_tk.text not in (LEAN4_KEYWORDS | LEAN4_INIT_TYPES | LEAN4_INIT_CONSTS)
                    mark_tok(fn_tk)
                    assert toks[i + 3].kind == "PUNCT" and toks[i + 3].text == ":"
                    bar_indices: list[int] = []
                    cont_start = -1
                    b_depth = 0
                    prev_line = fn_tk.line
                    for k in range(i + 4, stop):
                        ktk = toks[k]
                        new_line = ktk.line > prev_line
                        prev_line = ktk.line
                        if ktk.kind == "PUNCT":
                            if ktk.text in ("(", "[", "{"):
                                b_depth += 1
                            elif ktk.text in (")", "]", "}"):
                                b_depth -= 1
                            elif ktk.text == "|" and b_depth == 0 and ktk.col > col_let:
                                bar_indices.append(k)
                                continue
                        if bar_indices and b_depth == 0 and new_line and ktk.col <= col_let:
                            cont_start = k
                            break
                    assert bar_indices and cont_start != -1, f"Malformed let rec at line {tk.line}"
                    check_type_tokens(toks, i + 4, bar_indices[0])
                    for a_idx, b_pos in enumerate(bar_indices):
                        arm_end = bar_indices[a_idx + 1] if a_idx + 1 < len(bar_indices) else cont_start
                        arr_pos = -1
                        for k in range(b_pos + 1, arm_end):
                            if toks[k].kind == "PUNCT" and toks[k].text == "=>":
                                arr_pos = k
                                break
                        assert arr_pos != -1
                        pvars = extract_pattern_vars(toks, b_pos + 1, arr_pos)
                        check_expr(toks, arr_pos + 1, arm_end, scope | {fn_tk.text} | pvars, var_types)
                    check_expr(toks, cont_start, stop, scope | {fn_tk.text}, var_types)
                    return

                lhs_tk = toks[i + 1]
                assert lhs_tk.kind == "IDENT" and lhs_tk.text not in (LEAN4_KEYWORDS | LEAN4_INIT_TYPES | LEAN4_INIT_CONSTS), (
                    f"Invalid let-bound name {lhs_tk.text!r} at line {lhs_tk.line}"
                )
                mark_tok(lhs_tk)
                assign_idx = -1
                b_depth = 0
                for k in range(i + 2, stop):
                    if toks[k].kind == "PUNCT":
                        if toks[k].text in ("(", "[", "{"):
                            b_depth += 1
                        elif toks[k].text in (")", "]", "}"):
                            b_depth -= 1
                        elif toks[k].text == ":=" and b_depth == 0:
                            assign_idx = k
                            break
                assert assign_idx != -1, f"Missing ':=' in let at line {tk.line}"
                loc_params, loc_ptypes = (
                    parse_binders_and_ret_type(toks, i + 2, assign_idx) if assign_idx > i + 2 else (set(), {})
                )
                cont_start = -1
                b_depth = 0
                if_depth = 0
                prev_line = toks[assign_idx].line
                for k in range(assign_idx + 1, stop):
                    ktk = toks[k]
                    new_line = ktk.line > prev_line
                    prev_line = ktk.line
                    if b_depth == 0 and if_depth == 0 and k > assign_idx + 1 and new_line and ktk.col <= col_let:
                        cont_start = k
                        break
                    if ktk.kind == "PUNCT":
                        if ktk.text in ("(", "[", "{"):
                            b_depth += 1
                        elif ktk.text in (")", "]", "}"):
                            b_depth -= 1
                    elif b_depth == 0 and ktk.kind == "IDENT":
                        if ktk.text == "if":
                            if_depth += 1
                        elif ktk.text == "else":
                            if_depth = max(0, if_depth - 1)
                assert cont_start != -1, f"Missing continuation after let {lhs_tk.text!r} at line {tk.line}"
                rhs_types = dict(var_types)
                rhs_types.update(loc_ptypes)
                check_expr(toks, assign_idx + 1, cont_start, scope | loc_params, rhs_types)
                check_expr(toks, cont_start, stop, scope | {lhs_tk.text}, var_types)
                return

            if tk.kind == "IDENT" and i + 1 < stop and toks[i + 1].kind == "DOT_PROJ":
                proj_tk = toks[i + 1]
                if tk.text == "Nat":
                    qname = f"Nat.{proj_tk.text}"
                    if qname not in LEAN4_INIT_QUALIFIED:
                        raise AssertionError(f"Unresolved qualified Init symbol {qname!r} at line {tk.line}")
                    mark_tok(tk)
                    mark_tok(proj_tk)
                    i += 2
                    continue
                if tk.text not in scope:
                    raise AssertionError(f"Unresolved Lean identifier {tk.text!r} before '.{proj_tk.text}' at line {tk.line}")
                mark_tok(tk)
                if proj_tk.text in LEAN4_INIT_PROJECTIONS:
                    mark_tok(proj_tk)
                elif tk.text in var_types and var_types[tk.text] in struct_fields and proj_tk.text in struct_fields[var_types[tk.text]]:
                    mark_tok(proj_tk)
                else:
                    raise AssertionError(f"Unresolved projection '{tk.text}.{proj_tk.text}' at line {tk.line}")
                i += 2
                continue

            if tk.kind == "IDENT":
                if tk.text in LEAN4_INIT_CONSTS or tk.text in scope:
                    mark_tok(tk)
                    i += 1
                    continue
                raise AssertionError(f"Unresolved Lean identifier {tk.text!r} at line {tk.line}")

            if tk.kind == "INT":
                i += 1
                continue

            if tk.kind == "PUNCT" and tk.text in LEAN4_EXPR_OPS:
                i += 1
                continue

            raise AssertionError(f"Unexpected token {tk.text!r} ({tk.kind}) at Lean line {tk.line}")

    # Group tokens into top-level declarations (starting at column 0 with bracket depth 0):
    decl_starts: list[int] = []
    top_b_depth = 0
    for idx, tk in enumerate(tokens):
        if tk.col == 0 and top_b_depth == 0:
            decl_starts.append(idx)
        if tk.kind == "PUNCT":
            if tk.text in ("(", "[", "{"):
                top_b_depth += 1
            elif tk.text in (")", "]", "}"):
                top_b_depth -= 1
                assert top_b_depth >= 0, f"Unmatched closing {tk.text!r} at line {tk.line}"
    assert top_b_depth == 0, "Unclosed bracket at end of Lean source"
    assert decl_starts and decl_starts[0] == 0
    for d_pos, s_idx in enumerate(decl_starts):
        e_idx = decl_starts[d_pos + 1] if d_pos + 1 < len(decl_starts) else len(tokens)
        head = tokens[s_idx]

        if head.kind == "IDENT" and head.text == "import":
            assert e_idx - s_idx == 2 and tokens[s_idx + 1].kind == "IDENT" and tokens[s_idx + 1].text == "Init", (
                f"Only 'import Init' is permitted (line {head.line})"
            )
            mark_tok(head)
            mark_tok(tokens[s_idx + 1])
            saw_import_init = True

        elif head.kind == "IDENT" and head.text == "set_option":
            mark_tok(head)
            if e_idx - s_idx == 3:
                opt_tk, val_tk = tokens[s_idx + 1], tokens[s_idx + 2]
                opt_name = opt_tk.text
                assert opt_tk.kind == "IDENT" and opt_name in LEAN4_ALLOWED_OPTIONS, (
                    f"Disallowed Lean option {opt_name!r} at line {head.line}"
                )
                mark_tok(opt_tk)
            elif e_idx - s_idx == 4 and tokens[s_idx + 1].kind == "IDENT" and tokens[s_idx + 2].kind == "DOT_PROJ":
                opt_name = f"{tokens[s_idx + 1].text}.{tokens[s_idx + 2].text}"
                assert opt_name in LEAN4_ALLOWED_OPTIONS, f"Disallowed Lean option {opt_name!r} at line {head.line}"
                mark_tok(tokens[s_idx + 1])
                mark_tok(tokens[s_idx + 2])
                val_tk = tokens[s_idx + 3]
            else:
                raise AssertionError(f"Malformed set_option at line {head.line}")
            if val_tk.kind == "IDENT":
                assert val_tk.text in LEAN4_INIT_CONSTS, f"Invalid set_option value {val_tk.text!r} at line {head.line}"
                mark_tok(val_tk)
                if opt_name == "autoImplicit" and val_tk.text == "false":
                    saw_auto_implicit_false = True
            else:
                assert val_tk.kind == "INT", f"Invalid set_option value {val_tk.text!r} at line {head.line}"

        elif head.kind == "IDENT" and head.text == "namespace":
            assert e_idx - s_idx == 2 and tokens[s_idx + 1].kind == "IDENT" and active_ns is None
            mark_tok(head)
            mark_tok(tokens[s_idx + 1])
            active_ns = tokens[s_idx + 1].text
            file_ns = active_ns

        elif head.kind == "IDENT" and head.text == "end":
            assert e_idx - s_idx == 2 and tokens[s_idx + 1].kind == "IDENT" and tokens[s_idx + 1].text == active_ns
            mark_tok(head)
            mark_tok(tokens[s_idx + 1])
            active_ns = None

        elif head.kind == "IDENT" and head.text == "structure":
            mark_tok(head)
            sname_tk = tokens[s_idx + 1]
            assert sname_tk.kind == "IDENT" and sname_tk.text not in (defined_types | defined_values | LEAN4_KEYWORDS)
            mark_tok(sname_tk)
            where_idx = -1
            for k in range(s_idx + 2, e_idx):
                if tokens[k].kind == "IDENT" and tokens[k].text == "where":
                    where_idx = k
                    break
            assert where_idx != -1, f"Missing 'where' in structure {sname_tk.text} at line {head.line}"
            if where_idx > s_idx + 2:
                assert tokens[s_idx + 2].kind == "PUNCT" and tokens[s_idx + 2].text == ":"
                check_type_tokens(tokens, s_idx + 3, where_idx)
            mark_tok(tokens[where_idx])
            # Group field lines inside structure body:
            f_lines: dict[int, list[LeanTok]] = {}
            for k in range(where_idx + 1, e_idx):
                f_lines.setdefault(tokens[k].line, []).append(tokens[k])
            s_fields: set[str] = set()
            for _, ltoks in sorted(f_lines.items()):
                assert len(ltoks) >= 3 and ltoks[0].kind == "IDENT" and ltoks[1].kind == "PUNCT" and ltoks[1].text == ":"
                fn_tk = ltoks[0]
                assert fn_tk.text not in s_fields
                mark_tok(fn_tk)
                s_fields.add(fn_tk.text)
                if len(ltoks) == 5 and ltoks[3].kind == "PUNCT" and ltoks[3].text == "=":
                    # Prop equality field `lhs = rhs`:
                    check_expr(ltoks, 2, 3, defined_values, {})
                    check_expr(ltoks, 4, 5, defined_values, {})
                else:
                    check_type_tokens(ltoks, 2, len(ltoks))
            defined_types.add(sname_tk.text)
            struct_fields[sname_tk.text] = s_fields

        elif head.kind == "IDENT" and head.text == "def":
            mark_tok(head)
            dname_tk = tokens[s_idx + 1]
            assert dname_tk.kind == "IDENT" and dname_tk.text not in (
                defined_values | defined_types | LEAN4_KEYWORDS | LEAN4_INIT_TYPES | LEAN4_INIT_CONSTS
            ), f"Invalid or duplicate def name {dname_tk.text!r} at line {head.line}"
            mark_tok(dname_tk)
            # Determine whether header uses top-level `:=` or pattern-matching `|` arms:
            top_assign = -1
            first_bar = -1
            b_depth = 0
            for k in range(s_idx + 2, e_idx):
                ktk = tokens[k]
                if ktk.kind == "PUNCT":
                    if ktk.text in ("(", "[", "{"):
                        b_depth += 1
                    elif ktk.text in (")", "]", "}"):
                        b_depth -= 1
                    elif b_depth == 0:
                        if ktk.text == ":=" and first_bar == -1:
                            top_assign = k
                            break
                        if ktk.text == "|" and top_assign == -1:
                            first_bar = k
                            break
            if top_assign != -1:
                params, ptypes = parse_binders_and_ret_type(tokens, s_idx + 2, top_assign)
                check_expr(tokens, top_assign + 1, e_idx, defined_values | params, ptypes)
            else:
                assert first_bar != -1, f"Malformed def {dname_tk.text} at line {head.line}"
                params, ptypes = parse_binders_and_ret_type(tokens, s_idx + 2, first_bar)
                bar_col = tokens[first_bar].col
                bars = [
                    k
                    for k in range(first_bar, e_idx)
                    if tokens[k].kind == "PUNCT" and tokens[k].text == "|" and tokens[k].col == bar_col
                ]
                for a_i, b_pos in enumerate(bars):
                    arm_end = bars[a_i + 1] if a_i + 1 < len(bars) else e_idx
                    arr_pos = -1
                    for k in range(b_pos + 1, arm_end):
                        if tokens[k].kind == "PUNCT" and tokens[k].text == "=>":
                            arr_pos = k
                            break
                    assert arr_pos != -1
                    pvars = extract_pattern_vars(tokens, b_pos + 1, arr_pos)
                    check_expr(tokens, arr_pos + 1, arm_end, defined_values | params | pvars | {dname_tk.text}, ptypes)
            defined_values.add(dname_tk.text)

        elif head.kind == "IDENT" and head.text == "theorem":
            mark_tok(head)
            tname_tk = tokens[s_idx + 1]
            assert tname_tk.kind == "IDENT" and tname_tk.text not in (defined_values | defined_types | LEAN4_KEYWORDS)
            mark_tok(tname_tk)
            assert (
                tokens[s_idx + 2].kind == "PUNCT"
                and tokens[s_idx + 2].text == ":"
                and tokens[s_idx + 3].kind == "IDENT"
                and tokens[s_idx + 3].text in struct_fields
                and tokens[s_idx + 4].kind == "IDENT"
                and tokens[s_idx + 4].text == "where"
            ), f"Malformed theorem header at line {head.line}"
            target_struct = tokens[s_idx + 3].text
            mark_tok(tokens[s_idx + 3])
            mark_tok(tokens[s_idx + 4])
            t_lines: dict[int, list[LeanTok]] = {}
            for k in range(s_idx + 5, e_idx):
                t_lines.setdefault(tokens[k].line, []).append(tokens[k])
            proved_fields: set[str] = set()
            for _, ltoks in sorted(t_lines.items()):
                assert (
                    len(ltoks) == 6
                    and ltoks[0].kind == "IDENT"
                    and ltoks[1].kind == "PUNCT" and ltoks[1].text == ":="
                    and ltoks[2].kind == "IDENT" and ltoks[2].text == "by"
                    and ltoks[3].kind == "IDENT" and ltoks[3].text == "decide"
                    and ltoks[4].kind == "PUNCT" and ltoks[4].text == "+"
                    and ltoks[5].kind == "IDENT" and ltoks[5].text == "kernel"
                ), f"Expected 'field := by decide +kernel' at line {ltoks[0].line}"
                assert ltoks[0].text in struct_fields[target_struct] and ltoks[0].text not in proved_fields
                proved_fields.add(ltoks[0].text)
                mark_tok(ltoks[0])
                mark_tok(ltoks[2])
                mark_tok(ltoks[3])
                mark_tok(ltoks[5])
            assert proved_fields == struct_fields[target_struct]
            defined_values.add(tname_tk.text)

        elif head.kind == "HASH_CMD" and head.text == "#print":
            assert (
                e_idx - s_idx == 4
                and tokens[s_idx + 1].kind == "IDENT" and tokens[s_idx + 1].text == "axioms"
                and tokens[s_idx + 2].kind == "IDENT" and tokens[s_idx + 2].text == file_ns
                and tokens[s_idx + 3].kind == "DOT_PROJ" and tokens[s_idx + 3].text in defined_values
            ), f"Malformed '#print axioms' at line {head.line}"
            mark_tok(head)
            mark_tok(tokens[s_idx + 1])
            mark_tok(tokens[s_idx + 2])
            mark_tok(tokens[s_idx + 3])

        else:
            raise AssertionError(f"Unsupported top-level Lean construct {head.text!r} at line {head.line}")

    assert saw_import_init, "Missing 'import Init'"
    assert saw_auto_implicit_false, "Missing 'set_option autoImplicit false'"
    assert active_ns is None, f"Unclosed namespace {active_ns!r}"

    # Independent raw identifier sweep across the entire comment-stripped Lean file:
    raw_alpha: set[tuple[int, int, str]] = set()
    for line_idx, line_str in enumerate(stripped.splitlines(), start=1):
        for m_obj in re.finditer(r"[A-Za-z_][A-Za-z0-9_']*", line_str):
            raw_alpha.add((line_idx, m_obj.start(), m_obj.group(0)))

    unvisited = sorted(raw_alpha - visited_alpha)
    assert not unvisited, f"Identifier tokens escaped static resolution: {unvisited[:5]}"
    assert visited_alpha == raw_alpha

    return {
        "non_comment_identifier_tokens_verified": len(raw_alpha),
        "top_level_defs_and_theorems": len(defined_values),
        "declared_structures": sorted(defined_types),
        "all_identifiers_resolved": True,
    }


def parse_typecheck_and_eval_lean_source(lean_src: str) -> dict[str, object]:
    """
    Full Pratt expression parser, strict non-dependent Lean 4 typechecker, and direct
    AST kernel-reduction evaluator for `CruxCarbon3.lean`:
      - Parses every type (`Nat`, `Bool`, `Prop`, `List T`, `T1 × T2`, `T1 → T2`, structures)
        and every expression using Lean 4 operator precedences (`.` > juxtaposition app >
        `^` > `!` > `* / %` > `+ - ++` > `::` > `&&` > `||` > `if`/`let`/`let rec`).
      - Enforces exact function arities, argument/return types, pattern exhaustiveness,
        structure-literal field types, and typed projections (`.1`, `.2`, `.all`, struct fields).
      - Directly evaluates every `def` and every `decide +kernel` field of
        `CruxCarbon3MasterCertificate` from the parsed Lean AST while asserting zero `Nat`
        subtraction underflows (`lv >= rv`) and zero divisions/moduli by zero (`rv > 0`).
    """
    stripped = strip_lean_comments(lean_src)
    tokens = tokenize_lean_code(stripped)

    struct_schemas: dict[str, dict[str, tuple]] = {}
    prop_struct_eqs: dict[str, dict[str, tuple[tuple, tuple]]] = {}
    global_tenv: dict[str, tuple] = {}
    global_venv: dict[str, object] = {}
    eval_stats = {"nat_sub_checked": 0, "nat_div_mod_checked": 0, "defs_evaluated": 0}

    def find_matching(toks: list[LeanTok], open_idx: int, open_sym: str, close_sym: str, limit: int) -> int:
        depth = 0
        for idx in range(open_idx, limit):
            if toks[idx].kind == "PUNCT":
                if toks[idx].text == open_sym:
                    depth += 1
                elif toks[idx].text == close_sym:
                    depth -= 1
                    if depth == 0:
                        return idx
        raise AssertionError(f"Unclosed {open_sym!r} at Lean line {toks[open_idx].line}")

    def split_depth0(toks: list[LeanTok], start: int, stop: int, sep: str) -> list[tuple[int, int]]:
        if start == stop:
            return []
        segs: list[tuple[int, int]] = []
        depth = 0
        seg_start = start
        for idx in range(start, stop):
            tk = toks[idx]
            if tk.kind == "PUNCT":
                if tk.text in ("(", "[", "{"):
                    depth += 1
                elif tk.text in (")", "]", "}"):
                    depth -= 1
                elif tk.text == sep and depth == 0:
                    segs.append((seg_start, idx))
                    seg_start = idx + 1
        assert depth == 0, f"Unbalanced brackets splitting by {sep!r}"
        segs.append((seg_start, stop))
        return segs

    def parse_type(toks: list[LeanTok], start: int, stop: int) -> tuple:
        assert start < stop, "Empty type expression"
        arrow_segs = split_depth0(toks, start, stop, "\u2192")
        if len(arrow_segs) > 1:
            t_acc = parse_type(toks, arrow_segs[-1][0], arrow_segs[-1][1])
            for seg_s, seg_e in reversed(arrow_segs[:-1]):
                t_acc = ("Arrow", parse_type(toks, seg_s, seg_e), t_acc)
            return t_acc
        prod_segs = split_depth0(toks, start, stop, "\u00d7")
        if len(prod_segs) > 1:
            t_acc = parse_type(toks, prod_segs[-1][0], prod_segs[-1][1])
            for seg_s, seg_e in reversed(prod_segs[:-1]):
                t_acc = ("Prod", parse_type(toks, seg_s, seg_e), t_acc)
            return t_acc
        tk = toks[start]
        if tk.kind == "PUNCT" and tk.text == "(":
            close_p = find_matching(toks, start, "(", ")", stop)
            assert close_p + 1 == stop, f"Trailing tokens in parenthesized type at line {tk.line}"
            return parse_type(toks, start + 1, close_p)
        if tk.kind == "IDENT" and tk.text == "List":
            assert start + 1 < stop, f"Missing type argument to List at line {tk.line}"
            return ("List", parse_type(toks, start + 1, stop))
        if tk.kind == "IDENT" and start + 1 == stop:
            if tk.text in ("Nat", "Bool", "Prop"):
                return ("Base", tk.text)
            if tk.text in struct_schemas or tk.text in prop_struct_eqs:
                return ("Struct", tk.text)
        raise AssertionError(f"Malformed or unknown type starting with {tk.text!r} at line {tk.line}")

    def parse_typed_binders(
        toks: list[LeanTok], start: int, stop: int, req_ret_ty: bool
    ) -> tuple[list[tuple[str, tuple]], tuple | None]:
        binders: list[tuple[str, tuple]] = []
        seen_names: set[str] = set()
        idx = start
        while idx < stop and toks[idx].kind == "PUNCT" and toks[idx].text == "(":
            close_p = find_matching(toks, idx, "(", ")", stop)
            colon_idx = -1
            for k in range(idx + 1, close_p):
                if toks[k].kind == "PUNCT" and toks[k].text == ":":
                    colon_idx = k
                    break
            assert colon_idx > idx + 1, f"Malformed binder at line {toks[idx].line}"
            b_ty = parse_type(toks, colon_idx + 1, close_p)
            for k in range(idx + 1, colon_idx):
                ptk = toks[k]
                assert ptk.kind == "IDENT" and ptk.text not in seen_names
                seen_names.add(ptk.text)
                binders.append((ptk.text, b_ty))
            idx = close_p + 1
        ret_ty: tuple | None = None
        if idx < stop:
            assert toks[idx].kind == "PUNCT" and toks[idx].text == ":", (
                f"Expected ':' at line {toks[idx].line}, got {toks[idx].text!r}"
            )
            ret_ty = parse_type(toks, idx + 1, stop)
        elif req_ret_ty:
            raise AssertionError(f"Missing required return type annotation at line {toks[start].line}")
        return binders, ret_ty

    def wrap_arrows(binders: list[tuple[str, tuple]], ret_ty: tuple) -> tuple:
        acc = ret_ty
        for _, b_ty in reversed(binders):
            acc = ("Arrow", b_ty, acc)
        return acc

    def make_curried(arity: int, invoke_fn, acc: tuple[object, ...] = ()) -> object:
        if arity == 0:
            return invoke_fn(())

        def step(arg: object) -> object:
            nxt = acc + (arg,)
            if len(nxt) == arity:
                return invoke_fn(nxt)
            return make_curried(arity, invoke_fn, nxt)

        return step

    INFIX_BP: dict[str, tuple[int, int]] = {
        "^": (80, 80),
        "*": (70, 71),
        "/": (70, 71),
        "%": (70, 71),
        "::": (67, 67),
        "+": (65, 66),
        "-": (65, 66),
        "++": (65, 66),
        "&&": (35, 35),
        "||": (30, 30),
    }

    def compile_pattern_arms(
        toks: list[LeanTok],
        bars: list[int],
        end_idx: int,
        after_colon_ty: tuple,
        base_tenv: dict[str, tuple],
        self_name: str,
        full_fn_ty: tuple,
    ) -> tuple[int, list[tuple[list[tuple], tuple]]]:
        assert bars, "Empty pattern arm list"
        compiled_arms: list[tuple[list[tuple], tuple]] = []
        num_pats = -1
        col0_kinds: set[str] = set()
        col0_ty: tuple | None = None

        for a_i, b_pos in enumerate(bars):
            arm_end = bars[a_i + 1] if a_i + 1 < len(bars) else end_idx
            arr_pos = -1
            b_depth = 0
            for k in range(b_pos + 1, arm_end):
                if toks[k].kind == "PUNCT":
                    if toks[k].text in ("(", "[", "{"):
                        b_depth += 1
                    elif toks[k].text in (")", "]", "}"):
                        b_depth -= 1
                    elif b_depth == 0 and toks[k].text == "=>":
                        arr_pos = k
                        break
            assert arr_pos != -1, f"Missing '=>' in pattern arm at line {toks[b_pos].line}"
            pat_segs = split_depth0(toks, b_pos + 1, arr_pos, ",")
            assert pat_segs, f"Empty pattern at line {toks[b_pos].line}"
            if num_pats == -1:
                num_pats = len(pat_segs)
            else:
                assert len(pat_segs) == num_pats, f"Inconsistent pattern arity at line {toks[b_pos].line}"

            rem_ty = after_colon_ty
            arm_pvars: dict[str, tuple] = {}
            arm_pats: list[tuple] = []
            for p_idx, (ps, pe) in enumerate(pat_segs):
                assert rem_ty[0] == "Arrow", f"Pattern exceeds function arity at line {toks[ps].line}"
                p_ty = rem_ty[1]
                rem_ty = rem_ty[2]
                if p_idx == 0:
                    col0_ty = p_ty
                plen = pe - ps
                if plen == 1 and toks[ps].kind == "INT" and toks[ps].text == "0":
                    assert p_ty == ("Base", "Nat"), f"Pattern '0' requires Nat at line {toks[ps].line}"
                    arm_pats.append(("PatZero",))
                    if p_idx == 0:
                        col0_kinds.add("Zero")
                elif (
                    plen == 3
                    and toks[ps].kind == "IDENT"
                    and toks[ps + 1].kind == "PUNCT" and toks[ps + 1].text == "+"
                    and toks[ps + 2].kind == "INT" and toks[ps + 2].text == "1"
                ):
                    assert p_ty == ("Base", "Nat"), f"Pattern 'n + 1' requires Nat at line {toks[ps].line}"
                    vname = toks[ps].text
                    assert vname not in arm_pvars
                    arm_pvars[vname] = ("Base", "Nat")
                    arm_pats.append(("PatSucc", vname))
                    if p_idx == 0:
                        col0_kinds.add("Succ")
                elif plen == 2 and toks[ps].kind == "PUNCT" and toks[ps].text == "[" and toks[ps + 1].kind == "PUNCT" and toks[ps + 1].text == "]":
                    assert p_ty[0] == "List", f"Pattern '[]' requires List at line {toks[ps].line}"
                    arm_pats.append(("PatNil",))
                    if p_idx == 0:
                        col0_kinds.add("Nil")
                elif (
                    plen == 3
                    and toks[ps].kind == "IDENT"
                    and toks[ps + 1].kind == "PUNCT" and toks[ps + 1].text == "::"
                    and toks[ps + 2].kind == "IDENT"
                ):
                    assert p_ty[0] == "List", f"Pattern 'h :: t' requires List at line {toks[ps].line}"
                    hname, tname = toks[ps].text, toks[ps + 2].text
                    assert hname != tname and hname not in arm_pvars and tname not in arm_pvars
                    arm_pvars[hname] = p_ty[1]
                    arm_pvars[tname] = p_ty
                    arm_pats.append(("PatCons", hname, tname))
                    if p_idx == 0:
                        col0_kinds.add("Cons")
                elif plen == 1 and toks[ps].kind == "IDENT":
                    vname = toks[ps].text
                    assert vname not in arm_pvars
                    arm_pvars[vname] = p_ty
                    arm_pats.append(("PatVar", vname))
                    if p_idx == 0:
                        col0_kinds.add("Var")
                else:
                    raise AssertionError(f"Unsupported pattern at line {toks[ps].line}")

            arm_tenv = dict(base_tenv)
            arm_tenv[self_name] = full_fn_ty
            arm_tenv.update(arm_pvars)
            body_ast, body_ty = compile_expr(toks, arr_pos + 1, arm_end, arm_tenv, rem_ty)
            assert body_ty == rem_ty
            compiled_arms.append((arm_pats, body_ast))

        assert col0_ty is not None
        exhaustive = (
            "Var" in col0_kinds
            or (col0_ty == ("Base", "Nat") and {"Zero", "Succ"} <= col0_kinds)
            or (col0_ty[0] == "List" and {"Nil", "Cons"} <= col0_kinds)
        )
        assert exhaustive, f"Non-exhaustive pattern match for {self_name!r}: {sorted(col0_kinds)}"
        return num_pats, compiled_arms

    def compile_expr(
        toks: list[LeanTok],
        start: int,
        stop: int,
        tenv: dict[str, tuple],
        expected_ty: tuple | None = None,
    ) -> tuple[tuple, tuple]:
        assert start < stop, "Empty expression in Lean AST compiler"
        head = toks[start]

        # Block-level prefix forms (`if ... then ... else ...` and `let` / `let rec`):
        if head.kind == "IDENT" and head.text == "if":
            b_depth = 0
            if_depth = 0
            then_idx = -1
            else_idx = -1
            for k in range(start + 1, stop):
                ktk = toks[k]
                if ktk.kind == "PUNCT":
                    if ktk.text in ("(", "[", "{"):
                        b_depth += 1
                    elif ktk.text in (")", "]", "}"):
                        b_depth -= 1
                elif b_depth == 0 and ktk.kind == "IDENT":
                    if ktk.text == "if":
                        if_depth += 1
                    elif ktk.text == "then":
                        if if_depth == 0 and then_idx == -1:
                            then_idx = k
                    elif ktk.text == "else":
                        if if_depth == 0:
                            else_idx = k
                            break
                        if_depth -= 1
            assert then_idx != -1 and else_idx != -1, f"Malformed if/then/else at line {head.line}"
            cond_ast, cond_ty = compile_expr(toks, start + 1, then_idx, tenv, ("Base", "Bool"))
            assert cond_ty == ("Base", "Bool")
            t_ast, t_ty = compile_expr(toks, then_idx + 1, else_idx, tenv, expected_ty)
            e_ast, e_ty = compile_expr(toks, else_idx + 1, stop, tenv, t_ty)
            assert t_ty == e_ty, f"Type mismatch in if branches at line {head.line}: {t_ty} vs {e_ty}"
            if expected_ty is not None:
                assert t_ty == expected_ty
            return ("If", cond_ast, t_ast, e_ast), t_ty

        if head.kind == "IDENT" and head.text == "let":
            col_let = head.col
            if toks[start + 1].kind == "IDENT" and toks[start + 1].text == "rec":
                fn_name = toks[start + 2].text
                assert toks[start + 3].kind == "PUNCT" and toks[start + 3].text == ":"
                bar_indices: list[int] = []
                cont_start = -1
                b_depth = 0
                prev_line = toks[start + 2].line
                for k in range(start + 4, stop):
                    ktk = toks[k]
                    new_line = ktk.line > prev_line
                    prev_line = ktk.line
                    if ktk.kind == "PUNCT":
                        if ktk.text in ("(", "[", "{"):
                            b_depth += 1
                        elif ktk.text in (")", "]", "}"):
                            b_depth -= 1
                        elif ktk.text == "|" and b_depth == 0 and ktk.col > col_let:
                            bar_indices.append(k)
                            continue
                    if bar_indices and b_depth == 0 and new_line and ktk.col <= col_let:
                        cont_start = k
                        break
                assert bar_indices and cont_start != -1, f"Malformed let rec at line {head.line}"
                fn_ty = parse_type(toks, start + 4, bar_indices[0])
                num_pats, arms = compile_pattern_arms(toks, bar_indices, cont_start, fn_ty, tenv, fn_name, fn_ty)
                next_tenv = dict(tenv)
                next_tenv[fn_name] = fn_ty
                cont_ast, cont_ty = compile_expr(toks, cont_start, stop, next_tenv, expected_ty)
                return ("LetRec", fn_name, num_pats, arms, cont_ast), cont_ty

            lhs_name = toks[start + 1].text
            assign_idx = -1
            b_depth = 0
            for k in range(start + 2, stop):
                if toks[k].kind == "PUNCT":
                    if toks[k].text in ("(", "[", "{"):
                        b_depth += 1
                    elif toks[k].text in (")", "]", "}"):
                        b_depth -= 1
                    elif toks[k].text == ":=" and b_depth == 0:
                        assign_idx = k
                        break
            assert assign_idx != -1, f"Missing ':=' in let {lhs_name!r} at line {head.line}"
            loc_binders, loc_ret_ty = (
                parse_typed_binders(toks, start + 2, assign_idx, req_ret_ty=False)
                if assign_idx > start + 2
                else ([], None)
            )
            if loc_binders:
                assert loc_ret_ty is not None, f"Local function {lhs_name!r} requires return type at line {head.line}"
            cont_start = -1
            b_depth = 0
            if_depth = 0
            prev_line = toks[assign_idx].line
            for k in range(assign_idx + 1, stop):
                ktk = toks[k]
                new_line = ktk.line > prev_line
                prev_line = ktk.line
                if b_depth == 0 and if_depth == 0 and k > assign_idx + 1 and new_line and ktk.col <= col_let:
                    cont_start = k
                    break
                if ktk.kind == "PUNCT":
                    if ktk.text in ("(", "[", "{"):
                        b_depth += 1
                    elif ktk.text in (")", "]", "}"):
                        b_depth -= 1
                elif b_depth == 0 and ktk.kind == "IDENT":
                    if ktk.text == "if":
                        if_depth += 1
                    elif ktk.text == "else":
                        if_depth = max(0, if_depth - 1)
            assert cont_start != -1, f"Missing continuation after let {lhs_name!r} at line {head.line}"

            rhs_tenv = dict(tenv)
            for b_nm, b_ty in loc_binders:
                rhs_tenv[b_nm] = b_ty
            rhs_ast, rhs_ty = compile_expr(toks, assign_idx + 1, cont_start, rhs_tenv, loc_ret_ty)
            if loc_ret_ty is not None:
                assert rhs_ty == loc_ret_ty, f"Let {lhs_name!r} type mismatch at line {head.line}: {rhs_ty} != {loc_ret_ty}"
            bound_ty = wrap_arrows(loc_binders, rhs_ty) if loc_binders else rhs_ty
            next_tenv = dict(tenv)
            next_tenv[lhs_name] = bound_ty
            cont_ast, cont_ty = compile_expr(toks, cont_start, stop, next_tenv, expected_ty)
            if loc_binders:
                param_names = [b_nm for b_nm, _ in loc_binders]
                return ("LetFn", lhs_name, param_names, rhs_ast, cont_ast), cont_ty
            return ("LetVal", lhs_name, rhs_ast, cont_ast), cont_ty

        pos = start

        def can_start_arg(tk: LeanTok) -> bool:
            if tk.kind == "INT":
                return True
            if tk.kind == "IDENT" and tk.text not in LEAN4_KEYWORDS:
                return True
            if tk.kind == "PUNCT" and tk.text in ("(", "[", "{"):
                return True
            return False

        def apply_postfixes(node: tuple, n_ty: tuple) -> tuple[tuple, tuple]:
            nonlocal pos
            while pos < stop and toks[pos].kind == "DOT_PROJ":
                proj = toks[pos].text
                pline = toks[pos].line
                pos += 1
                if proj == "1":
                    assert n_ty[0] == "Prod", f"Projection '.1' requires product type at line {pline}, got {n_ty}"
                    node, n_ty = ("Proj1", node), n_ty[1]
                elif proj == "2":
                    assert n_ty[0] == "Prod", f"Projection '.2' requires product type at line {pline}, got {n_ty}"
                    node, n_ty = ("Proj2", node), n_ty[2]
                elif proj == "all":
                    assert n_ty[0] == "List", f"Projection '.all' requires List at line {pline}, got {n_ty}"
                    elem_ty = n_ty[1]
                    node, n_ty = ("ListAll", node), ("Arrow", ("Arrow", elem_ty, ("Base", "Bool")), ("Base", "Bool"))
                elif n_ty[0] == "Struct" and n_ty[1] in struct_schemas and proj in struct_schemas[n_ty[1]]:
                    node, n_ty = ("FieldProj", node, proj), struct_schemas[n_ty[1]][proj]
                else:
                    raise AssertionError(f"Invalid projection '.{proj}' on type {n_ty} at line {pline}")
            return node, n_ty

        def parse_atom(atom_exp_ty: tuple | None = None) -> tuple[tuple, tuple]:
            nonlocal pos
            assert pos < stop, f"Unexpected end of expression near line {toks[stop - 1].line}"
            tk = toks[pos]

            if tk.kind == "INT":
                pos += 1
                return apply_postfixes(("Int", int(tk.text)), ("Base", "Nat"))

            if tk.kind == "IDENT":
                if tk.text == "true":
                    pos += 1
                    return apply_postfixes(("Bool", True), ("Base", "Bool"))
                if tk.text == "false":
                    pos += 1
                    return apply_postfixes(("Bool", False), ("Base", "Bool"))
                if tk.text == "Nat":
                    assert pos + 1 < stop and toks[pos + 1].kind == "DOT_PROJ", (
                        f"Bare type 'Nat' used as value at line {tk.line}"
                    )
                    qname = f"Nat.{toks[pos + 1].text}"
                    assert qname in LEAN4_INIT_QUALIFIED, f"Unknown Init function {qname!r} at line {tk.line}"
                    pos += 2
                    fn_ty = ("Arrow", ("Base", "Nat"), ("Arrow", ("Base", "Nat"), ("Base", "Bool")))
                    return apply_postfixes(("Builtin", qname), fn_ty)
                assert tk.text in tenv, f"Unbound value identifier {tk.text!r} at line {tk.line}"
                pos += 1
                return apply_postfixes(("Var", tk.text), tenv[tk.text])

            if tk.kind == "PUNCT" and tk.text == "{":
                close_b = find_matching(toks, pos, "{", "}", stop)
                entries = [seg for seg in split_depth0(toks, pos + 1, close_b, ",") if seg[0] < seg[1]]
                seen_f: set[str] = set()
                raw_entries: list[tuple[str, int, int, int]] = []
                for es, ee in entries:
                    assert ee - es >= 3 and toks[es].kind == "IDENT" and toks[es + 1].kind == "PUNCT" and toks[es + 1].text == ":="
                    fnm = toks[es].text
                    assert fnm not in seen_f
                    seen_f.add(fnm)
                    raw_entries.append((fnm, es + 2, ee, toks[es].line))
                matched = [sn for sn, sch in struct_schemas.items() if set(sch.keys()) == seen_f]
                assert len(matched) == 1, f"Ambiguous or unknown structure literal at line {tk.line}"
                sname = matched[0]
                schema = struct_schemas[sname]
                f_asts: dict[str, tuple] = {}
                for fnm, vs, ve, fline in raw_entries:
                    f_ast, f_ty = compile_expr(toks, vs, ve, tenv, schema[fnm])
                    assert f_ty == schema[fnm], f"Field {fnm!r} type mismatch at line {fline}: {f_ty} != {schema[fnm]}"
                    f_asts[fnm] = f_ast
                pos = close_b + 1
                return apply_postfixes(("StructLit", sname, f_asts), ("Struct", sname))

            if tk.kind == "PUNCT" and tk.text == "[":
                close_sq = find_matching(toks, pos, "[", "]", stop)
                elems = split_depth0(toks, pos + 1, close_sq, ",")
                pos = close_sq + 1
                if not elems:
                    assert atom_exp_ty is not None and atom_exp_ty[0] == "List", (
                        f"Cannot infer type of empty list '[]' at line {tk.line}"
                    )
                    return apply_postfixes(("ListLit", []), atom_exp_ty)
                elem_exp = atom_exp_ty[1] if (atom_exp_ty is not None and atom_exp_ty[0] == "List") else None
                el_asts: list[tuple] = []
                inferred_el_ty: tuple | None = elem_exp
                for es, ee in elems:
                    e_ast, e_ty = compile_expr(toks, es, ee, tenv, inferred_el_ty)
                    if inferred_el_ty is None:
                        inferred_el_ty = e_ty
                    else:
                        assert e_ty == inferred_el_ty, f"Heterogeneous list literal at line {tk.line}"
                    el_asts.append(e_ast)
                assert inferred_el_ty is not None
                return apply_postfixes(("ListLit", el_asts), ("List", inferred_el_ty))

            if tk.kind == "PUNCT" and tk.text == "(":
                close_p = find_matching(toks, pos, "(", ")", stop)
                if pos + 1 < close_p and toks[pos + 1].kind == "IDENT" and toks[pos + 1].text == "fun":
                    assert atom_exp_ty is not None and atom_exp_ty[0] == "Arrow", (
                        f"Lambda at line {tk.line} requires expected function type, got {atom_exp_ty}"
                    )
                    arr_idx = -1
                    for k in range(pos + 2, close_p):
                        if toks[k].kind == "PUNCT" and toks[k].text == "=>":
                            arr_idx = k
                            break
                    assert arr_idx > pos + 1, f"Malformed lambda at line {tk.line}"
                    lam_params: list[str] = []
                    lam_tenv = dict(tenv)
                    cur_ty = atom_exp_ty
                    for k in range(pos + 2, arr_idx):
                        assert cur_ty[0] == "Arrow", f"Too many lambda parameters at line {tk.line}"
                        p_nm = toks[k].text
                        lam_params.append(p_nm)
                        lam_tenv[p_nm] = cur_ty[1]
                        cur_ty = cur_ty[2]
                    body_ast, body_ty = compile_expr(toks, arr_idx + 1, close_p, lam_tenv, cur_ty)
                    assert body_ty == cur_ty
                    pos = close_p + 1
                    return apply_postfixes(("Lam", lam_params, body_ast), atom_exp_ty)

                tup_segs = split_depth0(toks, pos + 1, close_p, ",")
                if len(tup_segs) == 2:
                    exp1 = atom_exp_ty[1] if (atom_exp_ty is not None and atom_exp_ty[0] == "Prod") else None
                    exp2 = atom_exp_ty[2] if (atom_exp_ty is not None and atom_exp_ty[0] == "Prod") else None
                    a1, t1 = compile_expr(toks, tup_segs[0][0], tup_segs[0][1], tenv, exp1)
                    a2, t2 = compile_expr(toks, tup_segs[1][0], tup_segs[1][1], tenv, exp2)
                    pos = close_p + 1
                    return apply_postfixes(("Pair", a1, a2), ("Prod", t1, t2))
                assert len(tup_segs) == 1, f"Unsupported tuple arity {len(tup_segs)} at line {tk.line}"
                inner_ast, inner_ty = compile_expr(toks, pos + 1, close_p, tenv, atom_exp_ty)
                pos = close_p + 1
                return apply_postfixes(inner_ast, inner_ty)

            raise AssertionError(f"Unexpected token {tk.text!r} starting subexpression at line {tk.line}")

        def parse_bp(min_bp: int, bp_exp_ty: tuple | None = None) -> tuple[tuple, tuple]:
            nonlocal pos
            assert pos < stop, f"Missing operand at line {toks[stop - 1].line}"
            tk = toks[pos]
            if tk.kind == "PUNCT" and tk.text == "!":
                pos += 1
                sub_ast, sub_ty = parse_bp(75, ("Base", "Bool"))
                assert sub_ty == ("Base", "Bool"), f"Operator '!' requires Bool at line {tk.line}, got {sub_ty}"
                lhs_ast, lhs_ty = ("Not", sub_ast), ("Base", "Bool")
            else:
                lhs_ast, lhs_ty = parse_atom(bp_exp_ty)
                while pos < stop and can_start_arg(toks[pos]):
                    arg_line = toks[pos].line
                    assert lhs_ty[0] == "Arrow", (
                        f"Cannot apply non-function of type {lhs_ty} to {toks[pos].text!r} at line {arg_line}"
                    )
                    arg_ast, arg_ty = parse_atom(lhs_ty[1])
                    assert arg_ty == lhs_ty[1], (
                        f"Function argument type mismatch at line {arg_line}: expected {lhs_ty[1]}, got {arg_ty}"
                    )
                    lhs_ast, lhs_ty = ("App", lhs_ast, arg_ast), lhs_ty[2]

            while pos < stop and toks[pos].kind == "PUNCT" and toks[pos].text in INFIX_BP:
                op = toks[pos].text
                op_line = toks[pos].line
                lbp, rbp = INFIX_BP[op]
                if lbp < min_bp:
                    break
                pos += 1
                if op in ("+", "-", "*", "/", "%", "^"):
                    assert lhs_ty == ("Base", "Nat"), f"Operator {op!r} requires Nat lhs at line {op_line}, got {lhs_ty}"
                    rhs_ast, rhs_ty = parse_bp(rbp, ("Base", "Nat"))
                    assert rhs_ty == ("Base", "Nat"), f"Operator {op!r} requires Nat rhs at line {op_line}, got {rhs_ty}"
                    lhs_ast, lhs_ty = ("BinOp", op, lhs_ast, rhs_ast), ("Base", "Nat")
                elif op in ("&&", "||"):
                    assert lhs_ty == ("Base", "Bool"), f"Operator {op!r} requires Bool lhs at line {op_line}, got {lhs_ty}"
                    rhs_ast, rhs_ty = parse_bp(rbp, ("Base", "Bool"))
                    assert rhs_ty == ("Base", "Bool"), f"Operator {op!r} requires Bool rhs at line {op_line}, got {rhs_ty}"
                    lhs_ast, lhs_ty = ("BinOp", op, lhs_ast, rhs_ast), ("Base", "Bool")
                elif op == "++":
                    assert lhs_ty[0] == "List", f"Operator '++' requires List lhs at line {op_line}, got {lhs_ty}"
                    rhs_ast, rhs_ty = parse_bp(rbp, lhs_ty)
                    assert rhs_ty == lhs_ty, f"Operator '++' requires matching List rhs at line {op_line}, got {rhs_ty}"
                    lhs_ast = ("BinOp", "++", lhs_ast, rhs_ast)
                elif op == "::":
                    rhs_exp = ("List", lhs_ty)
                    rhs_ast, rhs_ty = parse_bp(rbp, rhs_exp)
                    assert rhs_ty == rhs_exp, f"Operator '::' requires {rhs_exp} rhs at line {op_line}, got {rhs_ty}"
                    lhs_ast, lhs_ty = ("BinOp", "::", lhs_ast, rhs_ast), rhs_exp
            return lhs_ast, lhs_ty

        res_ast, res_ty = parse_bp(0, expected_ty)
        assert pos == stop, f"Unexpected trailing token {toks[pos].text!r} at line {toks[pos].line}"
        if expected_ty is not None:
            assert res_ty == expected_ty, (
                f"Expression type mismatch near line {head.line}: expected {expected_ty}, got {res_ty}"
            )
        return res_ast, res_ty

    def match_arm_values(pats: list[tuple], args: tuple[object, ...]) -> dict[str, object] | None:
        bindings: dict[str, object] = {}
        for pat, val in zip(pats, args):
            pkind = pat[0]
            if pkind == "PatZero":
                if val != 0:
                    return None
            elif pkind == "PatSucc":
                if not isinstance(val, int) or val <= 0:
                    return None
                bindings[pat[1]] = val - 1
            elif pkind == "PatNil":
                if val != []:
                    return None
            elif pkind == "PatCons":
                if not isinstance(val, list) or len(val) == 0:
                    return None
                bindings[pat[1]] = val[0]
                bindings[pat[2]] = val[1:]
            elif pkind == "PatVar":
                bindings[pat[1]] = val
            else:
                raise AssertionError(f"Unknown pattern kind {pkind}")
        return bindings

    def eval_ast(node: tuple, venv: dict[str, object]) -> object:
        kind = node[0]
        if kind == "Int" or kind == "Bool":
            return node[1]
        if kind == "Var":
            return venv[node[1]]
        if kind == "Builtin":
            if node[1] == "Nat.ble":
                return make_curried(2, lambda args: args[0] <= args[1])
            if node[1] == "Nat.beq":
                return make_curried(2, lambda args: args[0] == args[1])
            raise AssertionError(f"Unknown builtin {node[1]}")
        if kind == "Pair":
            return (eval_ast(node[1], venv), eval_ast(node[2], venv))
        if kind == "Proj1":
            return eval_ast(node[1], venv)[0]
        if kind == "Proj2":
            return eval_ast(node[1], venv)[1]
        if kind == "FieldProj":
            return eval_ast(node[1], venv)[node[2]]
        if kind == "StructLit":
            return {fnm: eval_ast(f_ast, venv) for fnm, f_ast in node[2].items()}
        if kind == "ListLit":
            return [eval_ast(el, venv) for el in node[1]]
        if kind == "ListAll":
            xs = eval_ast(node[1], venv)
            return lambda pred: all(pred(item) for item in xs)
        if kind == "Lam":
            p_names, body = node[1], node[2]
            snap = dict(venv)

            def invoke_lam(args: tuple[object, ...], pn: list[str] = p_names, bd: tuple = body, sn: dict[str, object] = snap) -> object:
                call_env = dict(sn)
                for nm, vl in zip(pn, args):
                    call_env[nm] = vl
                return eval_ast(bd, call_env)

            return make_curried(len(p_names), invoke_lam)
        if kind == "Not":
            return not eval_ast(node[1], venv)
        if kind == "If":
            return eval_ast(node[2], venv) if eval_ast(node[1], venv) else eval_ast(node[3], venv)
        if kind == "LetVal":
            nxt = dict(venv)
            nxt[node[1]] = eval_ast(node[2], venv)
            return eval_ast(node[3], nxt)
        if kind == "LetFn":
            fn_nm, p_names, rhs_body, cont_body = node[1], node[2], node[3], node[4]
            snap = dict(venv)

            def invoke_loc(args: tuple[object, ...], pn: list[str] = p_names, bd: tuple = rhs_body, sn: dict[str, object] = snap) -> object:
                call_env = dict(sn)
                for nm, vl in zip(pn, args):
                    call_env[nm] = vl
                return eval_ast(bd, call_env)

            nxt = dict(venv)
            nxt[fn_nm] = make_curried(len(p_names), invoke_loc)
            return eval_ast(cont_body, nxt)
        if kind == "LetRec":
            fn_nm, num_pats, arms, cont_body = node[1], node[2], node[3], node[4]
            snap = dict(venv)
            rec_box: dict[str, object] = {}

            def invoke_rec(
                args: tuple[object, ...],
                ar: list[tuple[list[tuple], tuple]] = arms,
                sn: dict[str, object] = snap,
                fn: str = fn_nm,
                rb: dict[str, object] = rec_box,
            ) -> object:
                for pats, arm_body in ar:
                    matched = match_arm_values(pats, args)
                    if matched is not None:
                        call_env = dict(sn)
                        call_env[fn] = rb["fn"]
                        call_env.update(matched)
                        return eval_ast(arm_body, call_env)
                raise AssertionError(f"Non-exhaustive let rec {fn!r} at runtime")

            rec_fn = make_curried(num_pats, invoke_rec)
            rec_box["fn"] = rec_fn
            nxt = dict(venv)
            nxt[fn_nm] = rec_fn
            return eval_ast(cont_body, nxt)
        if kind == "App":
            fn_val = eval_ast(node[1], venv)
            arg_val = eval_ast(node[2], venv)
            return fn_val(arg_val)
        if kind == "BinOp":
            op = node[1]
            if op == "&&":
                return bool(eval_ast(node[2], venv) and eval_ast(node[3], venv))
            if op == "||":
                return bool(eval_ast(node[2], venv) or eval_ast(node[3], venv))
            lv = eval_ast(node[2], venv)
            rv = eval_ast(node[3], venv)
            if op == "+":
                return lv + rv
            if op == "-":
                eval_stats["nat_sub_checked"] += 1
                assert lv >= rv, f"Unguarded Nat subtraction underflow: {lv} - {rv} < 0"
                return lv - rv
            if op == "*":
                return lv * rv
            if op == "/":
                eval_stats["nat_div_mod_checked"] += 1
                assert rv > 0, "Nat division by zero"
                return lv // rv
            if op == "%":
                eval_stats["nat_div_mod_checked"] += 1
                assert rv > 0, "Nat modulo by zero"
                return lv % rv
            if op == "^":
                return lv ** rv
            if op == "++":
                return lv + rv
            if op == "::":
                return [lv] + rv
        raise AssertionError(f"Unhandled AST node {kind}")

    decl_starts: list[int] = []
    top_b_depth = 0
    for idx, tk in enumerate(tokens):
        if tk.col == 0 and top_b_depth == 0:
            decl_starts.append(idx)
        if tk.kind == "PUNCT":
            if tk.text in ("(", "[", "{"):
                top_b_depth += 1
            elif tk.text in (")", "]", "}"):
                top_b_depth -= 1
    proved_theorems: dict[str, dict[str, bool]] = {}

    for d_pos, s_idx in enumerate(decl_starts):
        e_idx = decl_starts[d_pos + 1] if d_pos + 1 < len(decl_starts) else len(tokens)
        head = tokens[s_idx]

        if head.kind == "IDENT" and head.text in ("import", "set_option", "namespace", "end"):
            continue

        if head.kind == "IDENT" and head.text == "structure":
            sname = tokens[s_idx + 1].text
            where_idx = next(k for k in range(s_idx + 2, e_idx) if tokens[k].kind == "IDENT" and tokens[k].text == "where")
            is_prop = where_idx > s_idx + 2 and parse_type(tokens, s_idx + 3, where_idx) == ("Base", "Prop")
            f_lines: dict[int, list[LeanTok]] = {}
            for k in range(where_idx + 1, e_idx):
                f_lines.setdefault(tokens[k].line, []).append(tokens[k])
            if is_prop:
                eq_map: dict[str, tuple[tuple, tuple]] = {}
                for _, ltoks in sorted(f_lines.items()):
                    eq_idx = next(k for k in range(2, len(ltoks)) if ltoks[k].kind == "PUNCT" and ltoks[k].text == "=")
                    lhs_ast, lhs_ty = compile_expr(ltoks, 2, eq_idx, global_tenv, None)
                    rhs_ast, rhs_ty = compile_expr(ltoks, eq_idx + 1, len(ltoks), global_tenv, lhs_ty)
                    assert lhs_ty == rhs_ty and lhs_ty in (("Base", "Bool"), ("Base", "Nat"))
                    eq_map[ltoks[0].text] = (lhs_ast, rhs_ast)
                prop_struct_eqs[sname] = eq_map
            else:
                schema: dict[str, tuple] = {}
                for _, ltoks in sorted(f_lines.items()):
                    schema[ltoks[0].text] = parse_type(ltoks, 2, len(ltoks))
                struct_schemas[sname] = schema

        elif head.kind == "IDENT" and head.text == "def":
            dname = tokens[s_idx + 1].text
            top_assign = -1
            first_bar = -1
            b_depth = 0
            for k in range(s_idx + 2, e_idx):
                ktk = tokens[k]
                if ktk.kind == "PUNCT":
                    if ktk.text in ("(", "[", "{"):
                        b_depth += 1
                    elif ktk.text in (")", "]", "}"):
                        b_depth -= 1
                    elif b_depth == 0:
                        if ktk.text == ":=" and first_bar == -1:
                            top_assign = k
                            break
                        if ktk.text == "|" and top_assign == -1:
                            first_bar = k
                            break
            if top_assign != -1:
                binders, ret_ty = parse_typed_binders(tokens, s_idx + 2, top_assign, req_ret_ty=True)
                assert ret_ty is not None
                full_ty = wrap_arrows(binders, ret_ty)
                body_tenv = dict(global_tenv)
                for b_nm, b_ty in binders:
                    body_tenv[b_nm] = b_ty
                body_ast, body_ty = compile_expr(tokens, top_assign + 1, e_idx, body_tenv, ret_ty)
                assert body_ty == ret_ty
                global_tenv[dname] = full_ty
                if not binders:
                    global_venv[dname] = eval_ast(body_ast, global_venv)
                else:
                    p_names = [b_nm for b_nm, _ in binders]
                    snap_env = dict(global_venv)

                    def invoke_def(
                        args: tuple[object, ...],
                        pn: list[str] = p_names,
                        bd: tuple = body_ast,
                        sn: dict[str, object] = snap_env,
                    ) -> object:
                        call_env = dict(sn)
                        for nm, vl in zip(pn, args):
                            call_env[nm] = vl
                        return eval_ast(bd, call_env)

                    global_venv[dname] = make_curried(len(p_names), invoke_def)
            else:
                assert first_bar != -1
                binders, after_colon_ty = parse_typed_binders(tokens, s_idx + 2, first_bar, req_ret_ty=True)
                assert after_colon_ty is not None
                full_ty = wrap_arrows(binders, after_colon_ty)
                bar_col = tokens[first_bar].col
                bars = [
                    k
                    for k in range(first_bar, e_idx)
                    if tokens[k].kind == "PUNCT" and tokens[k].text == "|" and tokens[k].col == bar_col
                ]
                base_tenv = dict(global_tenv)
                for b_nm, b_ty in binders:
                    base_tenv[b_nm] = b_ty
                num_pats, arms = compile_pattern_arms(tokens, bars, e_idx, after_colon_ty, base_tenv, dname, full_ty)
                global_tenv[dname] = full_ty
                p_names = [b_nm for b_nm, _ in binders]
                tot_arity = len(p_names) + num_pats
                snap_env = dict(global_venv)
                def_box: dict[str, object] = {}

                def invoke_pat_def(
                    args: tuple[object, ...],
                    pn: list[str] = p_names,
                    ar: list[tuple[list[tuple], tuple]] = arms,
                    sn: dict[str, object] = snap_env,
                    dn: str = dname,
                    db: dict[str, object] = def_box,
                ) -> object:
                    n_b = len(pn)
                    b_args, p_args = args[:n_b], args[n_b:]
                    for pats, arm_body in ar:
                        matched = match_arm_values(pats, p_args)
                        if matched is not None:
                            call_env = dict(sn)
                            call_env[dn] = db["fn"]
                            for nm, vl in zip(pn, b_args):
                                call_env[nm] = vl
                            call_env.update(matched)
                            return eval_ast(arm_body, call_env)
                    raise AssertionError(f"Non-exhaustive def {dn!r} at runtime")

                fn_obj = make_curried(tot_arity, invoke_pat_def)
                def_box["fn"] = fn_obj
                global_venv[dname] = fn_obj
            eval_stats["defs_evaluated"] += 1

        elif head.kind == "IDENT" and head.text == "theorem":
            tname = tokens[s_idx + 1].text
            target_struct = tokens[s_idx + 3].text
            assert target_struct in prop_struct_eqs, f"Theorem {tname!r} target {target_struct!r} is not a Prop structure"
            field_results: dict[str, bool] = {}
            for fname, (lhs_ast, rhs_ast) in prop_struct_eqs[target_struct].items():
                lhs_val = eval_ast(lhs_ast, global_venv)
                rhs_val = eval_ast(rhs_ast, global_venv)
                assert lhs_val == rhs_val, (
                    f"decide +kernel failed on {tname}.{fname}: {lhs_val!r} != {rhs_val!r}"
                )
                field_results[fname] = True
            proved_theorems[tname] = field_results

    assert "crux_carbon3_master_certificate" in proved_theorems
    return {
        "ast_typechecked_defs": eval_stats["defs_evaluated"],
        "nat_subtractions_verified_nonnegative": eval_stats["nat_sub_checked"],
        "nat_div_mod_verified_nonzero_divisor": eval_stats["nat_div_mod_checked"],
        "direct_ast_kernel_eval": proved_theorems["crux_carbon3_master_certificate"],
    }


def verify_lean_identifier_audit_self_tests(lean_src: str) -> None:
    """Negative mutation self-tests proving static identifier + typechecker + AST evaluator catch defects."""
    bad_mutations = [
        # 1-8: Identifier, lexical-scope, forward-reference, recursion, and field-name mutations:
        lean_src.replace("Nat.beq (15 * 21 + 19 * 2) 353", ("nat" + "Eq") + " (15 * 21 + 19 * 2) 353", 1),
        lean_src.replace("Nat.beq lhs rhs", "Nat.bogusEq lhs rhs", 1),
        lean_src.replace("loOK && hiOK && machinOK", "loOK && hiOK && bogusLocalVar", 1),
        lean_src.replace("loOK && hiOK && machinOK", "loOK && hiOK && sec8ChromaticRainbowCertOK", 1),
        lean_src.replace("let loOK := (rangeList 7).all checkWatsonLoAt", "let loOK := loOK", 1),
        lean_src.replace("def sqScale30 : Nat := 10 ^ 30", "def sqScale30 : Nat := sqScale30", 1),
        lean_src.replace("b.kExp", "b.bogusField", 1),
        lean_src.replace("betaNum := 123", "bogusSpecField := 123", 1),
        # 9-18: Syntax, operator-precedence, arity, type, projection, struct-field-type, and trailing-op mutations:
        lean_src.replace("natLt 6600 (3 * 2209)", "natLt true (3 * 2209)", 1),
        lean_src.replace("64 + t * p8 * p8", "true + t * p8 * p8", 1),
        lean_src.replace("natLt 40 88", "natLt 40", 1),
        lean_src.replace("64 + t * p8 * p8", "64 t + p8 * p8", 1),
        lean_src.replace("loOK && hiOK && machinOK", "loOK hiOK && machinOK", 1),
        lean_src.replace("loOK && hiOK && machinOK", "42", 1),
        lean_src.replace("Nat.beq (tot.1 + targetNeg) tot.2", "Nat.beq (tot.1 + targetNeg.1) tot.2", 1),
        lean_src.replace("(rangeList 7).all checkWatsonLoAt", "(7).all checkWatsonLoAt", 1),
        lean_src.replace("betaNum := 123", "betaNum := true", 1),
        lean_src.replace("loOK && hiOK && machinOK", "loOK && hiOK &&", 1),
        # 19-20: Semantic kernel-evaluation mutations (unguarded Nat subtraction underflow & false theorem):
        lean_src.replace("let d := 362880", "let d := 0 - 1 + 362880", 1),
        lean_src.replace("natLt 40 88", "natLt 88 40", 1),
    ]
    for idx, mutated in enumerate(bad_mutations):
        assert mutated != lean_src, f"Self-test mutation {idx} did not modify Lean source"
        caught = False
        try:
            audit_lean_identifiers_and_scopes(mutated)
            parse_typecheck_and_eval_lean_source(mutated)
        except AssertionError:
            caught = True
        assert caught, f"Static Lean checker + AST evaluator failed to catch mutation {idx}"


def assert_zero_floats_in_self() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    forbidden = "fl" + "oat"
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == forbidden:
            raise AssertionError(f"Floating literal {node.value} found at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == forbidden:
            raise AssertionError(f"Identifier {forbidden} found at line {node.lineno}")
        if isinstance(node, ast.FormattedValue) and isinstance(node.format_spec, ast.JoinedStr):
            spec = "".join(
                part.value for part in node.format_spec.values if isinstance(part, ast.Constant) and isinstance(part.value, str)
            )
            if any(ch in spec for ch in ("f", "F", "e", "E", "g", "G")):
                raise AssertionError(f"Float format spec {spec!r} found at line {node.lineno}")


def main() -> None:
    assert_zero_floats_in_self()
    rg_res = verify_all_64_coboundaries_and_bijection()

    assert mirror_sec1_watson()
    assert mirror_sec2_dia()
    assert mirror_sec3_saw()
    assert mirror_sec4_mark()
    assert check_strip_3type_repaired(CERT_0468)
    assert check_strip_3type_repaired(CERT_0472)
    assert mirror_sec6_strong()
    assert mirror_sec7_rg_entry()
    assert mirror_sec8_chromatic()

    here = Path(__file__).resolve().parent
    lean_path = here / "CruxCarbon3.lean"
    lean_path.write_text(LEAN_SOURCE, encoding="utf-8")
    n_lines = len(LEAN_SOURCE.splitlines())
    assert n_lines <= 580, f"Lean file too long: {n_lines}"
    for bad_tok in ("sorry", "native" + "_decide", " match ", "\nmatch ", " : Int", "Bool.beq", "nat" + "Eq"):
        assert bad_tok not in LEAN_SOURCE, f"Forbidden token {bad_tok!r} in Lean source"
    disk_lean = lean_path.read_text(encoding="utf-8")
    ident_audit = audit_lean_identifiers_and_scopes(disk_lean)
    ast_eval = parse_typecheck_and_eval_lean_source(disk_lean)
    verify_lean_identifier_audit_self_tests(LEAN_SOURCE)

    cert = {
        "section": "Section 5 & Lean Mirror: Center-Orbit 64-Sector RG Repair & CruxCarbon3.lean (Fields 1-8)",
        "rg_64_sector_repair": rg_res,
        "lean_mirror_checks": {
            "lean_file": "carbon3/CruxCarbon3.lean",
            "line_count": n_lines,
            "static_identifier_audit": ident_audit,
            "lean_ast_typecheck_and_eval": ast_eval,
            "negative_mutation_self_tests_passed": 20,
            "field1Sec1Watson": True,
            "field2Sec2Dia": True,
            "field3Sec3Saw": True,
            "field4Sec4Mark": True,
            "field5Sec5RgAndStrip": True,
            "field6Sec6Strong": True,
            "field7Sec7RgEntry": True,
            "field8Sec8Chromatic": True,
            "full_strip_3type_and_irx_verified": True,
            "lean_status": "PENDING EXTERNAL LEAN 4.36.0 RECEIPT (not claimed Lean-checked)",
        },
        "all_checks_passed": True,
    }

    out_path = here / "crux3_sec5_rg_and_lean_certificate.json"
    out_path.write_text(json.dumps(cert, indent=2) + "\n", encoding="utf-8")
    print(f"PASS: Section 5 RG 64-sector repair + {n_lines}-line CruxCarbon3.lean (Fields 1-8) AST-typechecked & evaluated.")


if __name__ == "__main__":
    main()
