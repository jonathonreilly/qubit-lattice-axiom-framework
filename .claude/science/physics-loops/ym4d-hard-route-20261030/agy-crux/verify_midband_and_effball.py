#!/usr/bin/env python3
"""
Exact Stdlib Rational Verifier for Section 3 (Middle-Band Virial Split & Effective-Action
Strong Balls Without `Lemma SYM`) of `library/gap-crux-agy.md`.

Run with isolated pure-stdlib Python (ZERO third-party packages):
  python3 -I -B agy-crux/verify_midband_and_effball.py

What this script proves in 100% exact `fractions.Fraction` / integer interval arithmetic:
1. Theorem 3.1 (`ELECTRIC-SUBTRACTED-GLOBAL-VIRIAL` & `BESSEL-RATIO-SPIN-SPLIT`):
   - Certifies across the ENTIRE continuous half-open interval `s in (0, 5/2]` (analytically on
     `(0, 1/10]` and via 240 contiguous monotone Bessel interval bins on `[1/10, 5/2]`) that
     `kappa_{el, 3/2}(s) < kappa_{el, 1}(s) < kappa_{el, 1/2}(s) < 1`, with
     `kappa_{el, 1/2}(11/5) < 19/20 < 1` at `beta_1 = 11/5 = 2.2` and `kappa_{el, 1/2}(5/2) < 98/100`.
   - Certifies via second-derivative midpoint-quadrature enclosures on `SU(2)` class angles
     `theta in [0, pi]` that on the mixed fundamental-adjoint `K7` ray `(beta_F, beta_A) = s * (3/2, 9/10)`:
       * at `s = 1/5` (`(3/10, 9/50)`), `kappa_{K7, j=3/2} > kappa_{K7, j=1}` (spin-monotonicity BREAKS!), and
       * at `s = 1` (`(3/2, 9/10)`), `kappa_{K7, j=1/2} > 23/20 = 1.15 > 1` (sub-unitarity BREAKS!).
2. Theorem 3.3 (`ANISO-POLYMER-STRONG-BALL` — Effective-Action Strong Endpoint Without `Lemma SYM`):
   - Part A (Pure hand-proved 8-link star block, all periods >= 3, both twists, `T != L` allowed):
     verifies the closed-form rational condition `12 x_eff^2 + 10 x_eff + 2 rho_1 (1 + 2 x_eff) < 1`
     up to `beta_* = (sqrt(37) - 5)/3 = 0.36092...` (explicit balls at `beta = 7/20 = 0.350` and `9/25 = 0.360`).
   - Part B (Exact `Q_{8x8}` nested-strip verifier, `L_1, L_2 >= 10, L_0, L_3 >= 6`, both twists, `T != L`
     allowed, ZERO `Lemma SYM`, accounting for ALL downward, upward, front-rung, sibling `C_+ <-> C_-`,
     and exterior-to-interior polymer couplings): certifies explicit effective-action balls across
     `0 <= beta <= 219/500 = 0.438` and up to `beta = 9/20 = 0.450`.
"""

import json
import math
from fractions import Fraction as Fr
from math import factorial, isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent

DEN_IV = 10**30


def r_dn(x: Fr, D: int = DEN_IV) -> Fr:
    res = Fr((x.numerator * D) // x.denominator, D)
    assert res <= x
    return res


def r_up(x: Fr, D: int = DEN_IV) -> Fr:
    res = Fr(-((-x.numerator * D) // x.denominator), D)
    assert res >= x
    return res


def sqrt_dn(x: Fr, S: int = 10**20) -> Fr:
    assert x >= 0
    r = isqrt(x.numerator * x.denominator * S * S)
    res = Fr(r, x.denominator * S)
    assert res * res <= x
    return res


def sqrt_up(x: Fr, S: int = 10**20) -> Fr:
    assert x >= 0
    val = x.numerator * x.denominator * S * S
    r = isqrt(val)
    if r * r < val:
        r += 1
    res = Fr(r, x.denominator * S)
    assert res * res >= x
    return res


def besselI_iv(n: int, x: Fr, n_terms: int = 40) -> tuple[Fr, Fr]:
    x = Fr(x)
    assert x > 0
    h = (x / 2) ** 2
    t = ((x / 2) ** n) / factorial(n)
    s = Fr(0)
    for k in range(n_terms):
        s += t
        t = t * h / ((k + 1) * (k + 1 + n))
    ratio = h / ((n_terms + 1) * (n_terms + 1 + n))
    assert 0 <= ratio < Fr(1, 2)
    return (r_dn(s), r_up(s + t / (1 - ratio)))


def log_iv(y: Fr) -> tuple[Fr, Fr]:
    """Rigorous rational interval for log(y), y > 0, via atanh reduction."""
    y = Fr(y)
    assert y > 0
    k = 0
    while y > 2:
        y /= 2
        k += 1
    while y < 1:
        y *= 2
        k -= 1

    def atanh_log(m: Fr):
        z = (m - 1) / (m + 1)
        s = Fr(0)
        zp = z
        N = 50
        for j in range(N):
            s += zp / (2 * j + 1)
            zp *= z * z
        tail = zp / ((2 * N + 1) * (1 - z * z))
        return (2 * s, 2 * (s + tail))

    l2_lo, l2_hi = atanh_log(Fr(2))
    lo, hi = atanh_log(y)
    if k >= 0:
        return (r_dn(lo + k * l2_lo), r_up(hi + k * l2_hi))
    return (r_dn(lo + k * l2_hi), r_up(hi + k * l2_lo))


def exp_up(x: Fr, n_terms: int = 28) -> Fr:
    x = Fr(x)
    assert 0 <= x <= 2
    s = Fr(0)
    t = Fr(1)
    for k in range(n_terms):
        s += t
        t = t * x / (k + 1)
    assert 2 * x <= n_terms + 1
    return r_up(s + 2 * t)


def exp_iv_any(x: Fr) -> tuple[Fr, Fr]:
    """Rigorous rational interval [lo, hi] for exp(x), |x| <= 6."""
    if x == 0:
        return (Fr(1), Fr(1))
    if x < 0:
        lo_p, hi_p = exp_iv_any(-x)
        return (r_dn(Fr(1) / hi_p), r_up(Fr(1) / lo_p))
    k_sc = 0
    y = Fr(x)
    while y > Fr(1, 2):
        y /= 2
        k_sc += 1
    s = sum((y ** k) / factorial(k) for k in range(20))
    rem = 2 * (y ** 20) / factorial(20)
    lo, hi = r_dn(s), r_up(s + rem)
    for _ in range(k_sc):
        lo, hi = r_dn(lo * lo), r_up(hi * hi)
    return (lo, hi)


# ==============================================================================
# 1. Theorem 3.1 Checks: Continuous (0, 5/2] SU(2) Wilson vs K7 Breakdown
# ==============================================================================
def kappa_el_bin_iv(s_lo: Fr, s_hi: Fr, two_j: int = 1) -> tuple[Fr, Fr]:
    """
    Rigorous rational interval enclosing kappa_{el, j}(s) for ALL s in [s_lo, s_hi] subset (0, inf),
    using exact monotonicity of I_n(s) (increasing), r_n(s) = I_{n+1}(s)/I_n(s) (increasing), and
    log(I_1(s)/I_{2j+1}(s)) (strictly decreasing since d/ds log(I_1/I_k) = r_1 - r_k - (k-1)/s < 0).
    """
    s_lo, s_hi = Fr(s_lo), Fr(s_hi)
    assert 0 < s_lo <= s_hi

    I1_a = besselI_iv(1, s_lo)
    I2_a = besselI_iv(2, s_lo)
    Ik_a = besselI_iv(two_j + 1, s_lo)
    Ikp_a = besselI_iv(two_j + 2, s_lo)

    if s_hi == s_lo:
        I1_b, I2_b, Ik_b, Ikp_b = I1_a, I2_a, Ik_a, Ikp_a
    else:
        I1_b = besselI_iv(1, s_hi)
        I2_b = besselI_iv(2, s_hi)
        Ik_b = besselI_iv(two_j + 1, s_hi)
        Ikp_b = besselI_iv(two_j + 2, s_hi)

    # r_n(s) is strictly increasing on (0, inf):
    r1_lo = r_dn(I2_a[0] / I1_a[1])
    r1_hi = r_up(I2_b[1] / I1_b[0])
    rk_lo = r_dn(Ikp_a[0] / Ik_a[1])
    rk_hi = r_up(Ikp_b[1] / Ik_b[0])
    assert rk_hi < r1_lo, f"Strict Bessel-ratio separation failed on [{s_lo}, {s_hi}]!"

    # Numerator 2j - s * (r_1(s) - r_{2j+1}(s)): since r_1(s) - r_{2j+1}(s) > 0,
    # s * (r_1(s) - r_{2j+1}(s)) in [s_lo * (r1_lo - rk_hi), s_hi * (r1_hi - rk_lo)]:
    num_lo = Fr(two_j) - s_hi * (r1_hi - rk_lo)
    num_hi = Fr(two_j) - s_lo * (r1_lo - rk_hi)
    assert num_lo > 0

    # Denominator log(I_1(s)/I_{2j+1}(s)) is strictly decreasing on [s_lo, s_hi]:
    # min at s_hi, max at s_lo!
    den_lo = log_iv(r_dn(I1_b[0] / Ik_b[1]))[0]
    den_hi = log_iv(r_up(I1_a[1] / Ik_a[0]))[1]
    assert den_lo > 0
    return (r_dn(num_lo / den_hi), r_up(num_hi / den_lo))


def certify_wilson_continuous_0_to_2_5() -> dict:
    """
    Certifies kappa_{el, 3/2}(s) < kappa_{el, 1}(s) < kappa_{el, 1/2}(s) < 1 for EVERY real
    s in (0, 5/2]:
      - On (0, 1/10]: verifies the exact analytic constants used in the hand proof
        (for s in (0, 1/10], L = log(2/s) >= log(20), kappa_{el,1/2}(s) <= 1/(L + log 2) < 1/3 < 1,
        and cross-multiplied spin gaps (1 - s^2/4)(L + (1/2)log 6) > L + log 2 + s^2/8 and
        (1 - s^2/4)(L + (1/3)log 24) > L + (1/2)log 6 + s^2/8).
      - On [1/10, 5/2]: covers the interval by 240 contiguous bins [m/100, (m+1)/100] (10 <= m < 250)
        using monotone Bessel interval enclosures!
    """
    s0 = Fr(1, 10)
    L_min = log_iv(Fr(20))[0]
    log2_lo, log2_hi = log_iv(Fr(2))
    log6_lo, log6_hi = log_iv(Fr(6))
    log24_lo, _ = log_iv(Fr(24))
    e_lo = exp_iv_any(Fr(1))[0]
    # On s in (0, 1/10], s * log(2/s) <= 1/10 * log(20) (since s log(2/s) increases on (0, 2/e) and 1/10 < 2/e!):
    assert s0 < Fr(2) / exp_iv_any(Fr(1))[1]
    sL_max = s0 * log_iv(Fr(20))[1]
    # Check spin gap j=1/2 > j=1 on ALL s in (0, 1/10]:
    gap_12_lo = (Fr(1, 2) * log6_lo - log2_hi) - (s0 * sL_max / 4) - (s0 * s0 / 4) * (Fr(1, 2) * log6_hi + Fr(1, 2))
    assert gap_12_lo > Fr(15, 100)
    # Check spin gap j=1 > j=3/2 on ALL s in (0, 1/10]:
    gap_23_lo = (Fr(1, 3) * log24_lo - Fr(1, 2) * log6_hi) - (s0 * sL_max / 4) - (s0 * s0 / 4) * (Fr(1, 3) * log_iv(Fr(24))[1] + Fr(1, 2))
    assert gap_23_lo > Fr(10, 100)
    # Check sub-unitarity on ALL s in (0, 1/10]:
    sup_0_to_01 = r_up(Fr(1) / (L_min + log2_lo))
    assert sup_0_to_01 < Fr(3, 10) < Fr(1)

    # Cover [1/10, 5/2] with 480 contiguous bins [m/200, (m+1)/200] for m = 20..499:
    max_k_half = sup_0_to_01
    min_spin_gap_12 = gap_12_lo
    min_spin_gap_23 = gap_23_lo
    for m in range(20, 500):
        a = Fr(m, 200)
        b = Fr(m + 1, 200)
        kh = kappa_el_bin_iv(a, b, 1)
        k1 = kappa_el_bin_iv(a, b, 2)
        k32 = kappa_el_bin_iv(a, b, 3)
        assert k32[1] < k1[0] and k1[1] < kh[0], f"Spin decrease failed on bin [{a}, {b}]"
        assert kh[1] < Fr(98, 100) < Fr(1), f"Sub-unitarity failed on bin [{a}, {b}]: {float(kh[1])}"
        max_k_half = max(max_k_half, kh[1])
        min_spin_gap_12 = min(min_spin_gap_12, kh[0] - k1[1])
        min_spin_gap_23 = min(min_spin_gap_23, k1[0] - k32[1])

    # Also record exact benchmark points:
    pts = {}
    for s_val in (Fr(1, 100), Fr(1, 2), Fr(1, 1), Fr(3, 2), Fr(2, 1), Fr(11, 5), Fr(5, 2)):
        kh = kappa_el_bin_iv(s_val, s_val, 1)
        k1 = kappa_el_bin_iv(s_val, s_val, 2)
        k32 = kappa_el_bin_iv(s_val, s_val, 3)
        pts[f"{s_val.numerator}/{s_val.denominator}"] = {
            "j_1_2": [float(kh[0]), float(kh[1])],
            "j_1": [float(k1[0]), float(k1[1])],
            "j_3_2": [float(k32[0]), float(k32[1])],
        }
    assert kappa_el_bin_iv(Fr(11, 5), Fr(11, 5), 1)[1] < Fr(19, 20)
    assert kappa_el_bin_iv(Fr(5, 2), Fr(5, 2), 1)[1] < Fr(98, 100)
    return {
        "continuous_domain": "(0, 5/2]",
        "analytic_prefix": "(0, 1/10]",
        "monotone_bessel_bins": 480,
        "bin_range": "[1/10, 5/2]",
        "sup_kappa_el_half_float": float(max_k_half),
        "min_spin_gap_half_minus_1_float": float(min_spin_gap_12),
        "min_spin_gap_1_minus_3half_float": float(min_spin_gap_23),
        "point_benchmarks": pts,
    }


def pi_iv_tight() -> tuple[Fr, Fr]:
    def atan_iv(v: int):
        s = sum(Fr((-1) ** j, (2 * j + 1) * (v ** (2 * j + 1))) for j in range(18))
        return s, s + Fr(1, 37 * (v ** 37))

    a, b = atan_iv(5)
    c, d = atan_iv(239)
    return (r_dn(16 * a - 4 * d), r_up(16 * b - 4 * c))


def cos_iv_pt(x: Fr) -> tuple[Fr, Fr]:
    s = sum(Fr((-1) ** k) * (x ** (2 * k)) / factorial(2 * k) for k in range(11))
    rem = (x ** 22) / factorial(22)
    return (r_dn(s - rem), r_up(s + rem))


def k7_kappa_enclosure(s_ray: Fr, two_j_list: list[int], M_quad: int = 320) -> dict[int, tuple[Fr, Fr]]:
    """
    Rigorous midpoint-rule rational interval enclosure of K7 character logarithmic derivatives
    along the ray `(beta_F, beta_A) = s_ray * (3/2, 9/10)` on `[0, pi]`.
    """
    s_ray = Fr(s_ray)
    bF = Fr(3, 2) * s_ray
    bA = Fr(9, 10) * s_ray
    p_lo, p_hi = pi_iv_tight()
    p_mid = (p_lo + p_hi) / 2
    h_hi = r_up(p_hi / M_quad)

    W_max = exp_iv_any(bF + bA)[1]
    P1 = bF + Fr(8, 3) * bA
    P2 = P1
    w_d1 = P1 * W_max
    w_d2 = (P2 + P1 * P1) * W_max

    ang_pad = (p_hi - p_lo) / 2
    nodes = []
    for m in range(M_quad):
        th = Fr(2 * m + 1, 2 * M_quad) * p_mid
        c_lo, c_hi = cos_iv_pt(th)
        c_lo = max(Fr(-1), c_lo - ang_pad)
        c_hi = min(Fr(1), c_hi + ang_pad)
        c2_lo = min(c_lo * c_lo, c_hi * c_hi) if (c_lo * c_hi > 0) else Fr(0)
        c2_hi = max(c_lo * c_lo, c_hi * c_hi)
        s2_iv = (max(Fr(0), Fr(1) - c2_hi), min(Fr(1), Fr(1) - c2_lo))
        A1_lo = Fr(3, 2) * c_lo + Fr(9, 10) * (4 * c2_lo - 1) / 3
        A1_hi = Fr(3, 2) * c_hi + Fr(9, 10) * (4 * c2_hi - 1) / 3
        w_lo = exp_iv_any(s_ray * A1_lo)[0]
        w_hi = exp_iv_any(s_ray * A1_hi)[1]
        nodes.append(((c_lo, c_hi), s2_iv, (A1_lo, A1_hi), (w_lo, w_hi)))

    def iv_mul_pair(a: tuple[Fr, Fr], b: tuple[Fr, Fr]) -> tuple[Fr, Fr]:
        ps = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
        return (min(ps), max(ps))

    def chebyshev_U_iv(deg: int, c_iv: tuple[Fr, Fr]) -> tuple[Fr, Fr]:
        if deg == 0:
            return (Fr(1), Fr(1))
        u_prev = (Fr(1), Fr(1))
        two_c = (2 * c_iv[0], 2 * c_iv[1])
        u_curr = two_c
        for _ in range(1, deg):
            t_prod = iv_mul_pair(two_c, u_curr)
            u_next = (t_prod[0] - u_prev[1], t_prod[1] - u_prev[0])
            u_prev, u_curr = u_curr, u_next
        return u_curr

    def integrate_j(two_j: int):
        k_freq = two_j + 1
        T0, T1, T2 = Fr(1), Fr(k_freq + 1), Fr(k_freq * k_freq + 1)
        M2_Z = w_d2 * T0 + 2 * w_d1 * T1 + W_max * T2
        err_Z = r_up(p_hi * (h_hi ** 2) * M2_Z / 24)

        A0, A1p, A2p = Fr(12, 5), Fr(39, 10), Fr(39, 10)
        u_max = W_max * A0
        u_d1 = w_d1 * A0 + W_max * A1p
        u_d2 = w_d2 * A0 + 2 * w_d1 * A1p + W_max * A2p
        M2_DZ = u_d2 * T0 + 2 * u_d1 * T1 + u_max * T2
        err_DZ = r_up(p_hi * (h_hi ** 2) * M2_DZ / 24)

        sum_Z_lo = Fr(0)
        sum_Z_hi = Fr(0)
        sum_DZ_lo = Fr(0)
        sum_DZ_hi = Fr(0)
        for c_iv, s2_iv, A1_iv, w_iv in nodes:
            uk_iv = chebyshev_U_iv(k_freq - 1, c_iv)
            T_lo = uk_iv[0] * (s2_iv[1] if uk_iv[0] < 0 else s2_iv[0])
            T_hi = uk_iv[1] * (s2_iv[0] if uk_iv[1] < 0 else s2_iv[1])
            wT_lo = min(w_iv[0] * T_lo, w_iv[1] * T_lo)
            wT_hi = max(w_iv[0] * T_hi, w_iv[1] * T_hi)
            sum_Z_lo += wT_lo
            sum_Z_hi += wT_hi
            prods = (wT_lo * A1_iv[0], wT_lo * A1_iv[1], wT_hi * A1_iv[0], wT_hi * A1_iv[1])
            sum_DZ_lo += min(prods)
            sum_DZ_hi += max(prods)

        h_lo = r_dn(p_lo / M_quad)
        Z_lo = (sum_Z_lo * (h_hi if sum_Z_lo < 0 else h_lo)) - err_Z
        Z_hi = (sum_Z_hi * (h_lo if sum_Z_hi < 0 else h_hi)) + err_Z
        DZ_lo = (sum_DZ_lo * (h_hi if sum_DZ_lo < 0 else h_lo)) - err_DZ
        DZ_hi = (sum_DZ_hi * (h_lo if sum_DZ_hi < 0 else h_hi)) + err_DZ
        assert Z_lo > 0, f"Non-positive Z_{two_j}: [{float(Z_lo)}, {float(Z_hi)}]"
        cj_iv = (r_dn(Z_lo / k_freq), r_up(Z_hi / k_freq))
        dj_lo = (DZ_lo / Z_lo) if DZ_lo < 0 else (DZ_lo / Z_hi)
        dj_hi = (DZ_hi / Z_hi) if DZ_hi < 0 else (DZ_hi / Z_lo)
        return cj_iv, (r_dn(dj_lo), r_up(dj_hi))

    c0_iv, d0_iv = integrate_j(0)
    out = {}
    for two_j in two_j_list:
        cj_iv, dj_iv = integrate_j(two_j)
        ratio_lo = r_dn(c0_iv[0] / cj_iv[1])
        ratio_hi = r_up(c0_iv[1] / cj_iv[0])
        assert ratio_lo > 1
        deta_lo = log_iv(ratio_lo)[0]
        deta_hi = log_iv(ratio_hi)[1]
        num_lo = s_ray * (dj_iv[0] - d0_iv[1])
        num_hi = s_ray * (dj_iv[1] - d0_iv[0])
        assert num_lo > 0
        out[two_j] = (r_dn(num_lo / deta_hi), r_up(num_hi / deta_lo))
    return out


# ==============================================================================
# 2. Theorem 3.3 Checks: Star Hand Ball & Repaired Q_{8x8} Effective-Action Ball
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


def neighbors_4d(l):
    x, m = l
    return {
        l2
        for n in range(4)
        if n != m
        for p in (plaq4(x, m, n), plaq4(sub4(x, E4[n]), m, n))
        for l2 in p
        if l2 != l
    }


def kappa_vmf_tilted_up(omega_0: Fr) -> Fr:
    """
    Rigorous rational upper bound on tilted vMF Lipschitz constant (Lemma 3.3a(1) / Row 1871 §2
    `Theorem V` + `Lemma V-Var` for general measurable psi with half-oscillation <= omega_0):
      kappa_vMF(omega_0) = (e^{2 omega_0} + 1)/8 + (e^{4 omega_0} - 1)/(8 sqrt(3)).
    At omega_0 = 0, equals 1/4 identically!
    """
    omega_0 = Fr(omega_0)
    assert omega_0 >= 0
    if omega_0 == 0:
        return Fr(1, 4)
    e2 = exp_iv_any(2 * omega_0)[1]
    e4 = exp_iv_any(4 * omega_0)[1]
    s3_lo = sqrt_dn(Fr(3))
    return r_up((e2 + 1) / 8 + (e4 - 1) / (8 * s3_lo))


def certify_hand_star_eff_ball(beta: Fr, omega_0: Fr, rho_1: Fr) -> dict:
    """
    Verifies the pure hand-proved 8-link star effective-action ball (Theorem 3.3(A), all periods >= 3,
    both twists, `T != L` allowed without `Lemma SYM` since every link has 2 endpoints -> `n_e == 2`):
      alpha_star_eff = (6 x_eff (1 + x_eff) + rho_1 (1 + 2 x_eff)) / (1 - 4 x_eff - 6 x_eff^2 - rho_1 (1 + 2 x_eff)) < 1
      iff 12 x_eff^2 + 10 x_eff + 2 rho_1 (1 + 2 x_eff) < 1.
    """
    beta, omega_0, rho_1 = Fr(beta), Fr(omega_0), Fr(rho_1)
    x_eff = r_up(beta * kappa_vmf_tilted_up(omega_0))
    den = 1 - 4 * x_eff - 6 * x_eff * x_eff - rho_1 * (1 + 2 * x_eff)
    assert den > 0, f"Star denominator non-positive: {float(den)}"
    num = 6 * x_eff * (1 + x_eff) + rho_1 * (1 + 2 * x_eff)
    alpha = num / den
    assert 12 * x_eff * x_eff + 10 * x_eff + 2 * rho_1 * (1 + 2 * x_eff) < 1
    assert alpha < 1
    k7_rad = min(omega_0 / 4, rho_1 / 24)
    return {
        "beta": f"{beta.numerator}/{beta.denominator}",
        "beta_float": float(beta),
        "omega_0": f"{omega_0.numerator}/{omega_0.denominator}",
        "rho_1": f"{rho_1.numerator}/{rho_1.denominator}",
        "alpha_star_eff": f"{alpha.numerator}/{alpha.denominator}",
        "alpha_star_eff_float": float(alpha),
        "margin_float": float(1 - alpha),
        "k7_beta_A_radius": f"{k7_rad.numerator}/{k7_rad.denominator}",
    }


def certify_1L_square_and_eff_ball(
    N: int,
    beta: Fr,
    vP: Fr,
    omega_0: Fr,
    rho_1: Fr,
    D_vec: int = 10**11,
) -> dict:
    """
    Certifies in 100% exact `Fraction` arithmetic on `Q_{N x N}` (ALL periods >= N + 2 in the square
    plane and >= 6 in normal directions, including `T != L` thermal tori WITHOUT `Lemma SYM`, and
    BOTH center twists) that ANY gauge-invariant polymer perturbation `V_poly` in `B_poly(omega_0, rho_1)`
    satisfies strict weighted block contraction `alpha_eff(beta, omega_0, rho_1) < 1`.

    Exact multi-level Lyapunov system (accounts for ALL downward, upward, front-rung, sibling
    `C_+ <-> C_-`, and exterior-to-interior polymer couplings):
      - At each strip width `w in 1..N-1` (`S_w = F_w u S_{w-1}`), certifies three linear basis
        supersolutions on `S_w`:
          * `term`: cost `w_u` on all `u in S_w`,
          * `unit`: cost `1` on all `u in S_w` (absorbs upward polymer returns `S_{w-1} -> F_w` and
            sibling/root polymer kicks `rho_1 * M_root * 1`),
          * `ret[s]` (`s in parent_spokes`): cost `x_eff * 1_{u in F_w n nbr(s)}` on `F_w` and `0` on `S_{w-1}`,
        where at width `w > 1`, EVERY `i in F_w` (both spokes and rungs!) pays `+ rho_1 * M_w` with
        `M_w >= max(max_{i in F_w} Y_i, M_deep(Y))`, and `M_deep(Y)` includes upward polymer returns
        `(alpha_unit + rho_1 * max_{i in F_w} Y_i) * M_{w-1}^{unit}` as well as Wilson returns!
      - At the root `B = F_root u C_- u C_+`, certifies `(Z_root, M_root)` satisfying BOTH
        `M_root >= max(max_{i in F_root} Z_i, M_{branch,-}, M_{branch,+})` AND the exact root
        inequalities at every `i in F_root` (including `rho_1 * M_root * W_{w_sigma}^{unit}(i)` and
        `+ rho_1 * M_root` on every root spoke and boundary rung!).
    """
    beta = Fr(beta)
    vP = Fr(vP)
    omega_0 = Fr(omega_0)
    rho_1 = Fr(rho_1)
    x_eff = r_up(beta * kappa_vmf_tilted_up(omega_0))

    Q = {(i, j, 0, 0) for i in range(N) for j in range(N)}
    B = {l for v in Q for m in range(4) for l in ((v, m), (sub4(v, E4[m]), m))}
    P = {
        p
        for (v, m) in B
        for n in range(4)
        if n != m
        for p in (plaq4(v, m, n), plaq4(sub4(v, E4[n]), m, n))
    }
    Ev = sorted({l for p in P for l in p if l not in B})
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

    def solve_coupled_strip_system(
        free_vars: list,
        base_c: list[Fr],
        wilson_ret_adj: dict[int, dict[int, Fr]],
        unit_w_vec: list[Fr],
        deep_M_const: Fr,
        deep_M_unit: Fr,
        deep_sup_sum_ret: Fr,
    ) -> tuple[dict, list[Fr], Fr]:
        """
        Certifies in 100% exact `Fraction` arithmetic a vector `Y_up >= 0` on `free_vars` and scalar
        `M_up >= 0` satisfying simultaneously:
          1. `Y_max := max_{i} Y_up[i]`,
          2. `M_deep := deep_M_const + (rho_1 * deep_M_unit + deep_sup_sum_ret) * Y_max`,
          3. `M_up >= max(Y_max, M_deep)`,
          4. For EVERY `0 <= i < m_dim`:
             `Y_up[i] >= base_c[i] + x_eff * sum_{j in nbr_F(i)} Y_up[j] + sum_j wilson_ret_adj[i][j] * Y_up[j]`
             `           + rho_1 * Y_max * unit_w_vec[i] + rho_1 * M_up`!
        """
        m_dim = len(free_vars)
        v_idx = {l: i for i, l in enumerate(free_vars)}
        adj_ex = []
        adj_fl = []
        for i_in, l_in in enumerate(free_vars):
            d_ex = {}
            for l_t in nbr[l_in]:
                if l_t != l_in and l_t in v_idx:
                    idx_t = v_idx[l_t]
                    d_ex[idx_t] = d_ex.get(idx_t, Fr(0)) + x_eff
            if i_in in wilson_ret_adj:
                for idx_t, coeff in wilson_ret_adj[i_in].items():
                    if coeff > 0:
                        d_ex[idx_t] = d_ex.get(idx_t, Fr(0)) + coeff
            adj_ex.append(d_ex)
            adj_fl.append({k: float(v) for k, v in d_ex.items()})

        pr_fl = float(rho_1)
        bc_fl = [float(c) for c in base_c]
        uw_fl = [float(u) for u in unit_w_vec]
        dmc_fl = float(deep_M_const)
        dmu_fl = float(deep_M_unit)
        dssr_fl = float(deep_sup_sum_ret)

        y = [c + 1e-6 for c in bc_fl]
        M_fl = max([dmc_fl] + y)
        for _ in range(500):
            ymax = max(y) if y else 0.0
            m_deep = dmc_fl + (pr_fl * dmu_fl + dssr_fl) * ymax
            nM = max(ymax, m_deep) + 2e-7
            ny = [
                bc_fl[i]
                + sum(c * y[j] for j, c in adj_fl[i].items())
                + pr_fl * ymax * uw_fl[i]
                + pr_fl * nM
                + 2e-7
                for i in range(m_dim)
            ]
            if max(max(abs(ny[i] - y[i]) for i in range(m_dim)), abs(nM - M_fl)) < 1e-13:
                y, M_fl = ny, nM
                break
            y, M_fl = ny, nM

        Y_up = [Fr(max(0, int(math.ceil(val * D_vec))), D_vec) for val in y]
        Y_max_ex = max(Y_up) if Y_up else Fr(0)
        M_deep_ex = deep_M_const + (rho_1 * deep_M_unit + deep_sup_sum_ret) * Y_max_ex
        M_up = max(Fr(max(0, int(math.ceil(M_fl * D_vec))), D_vec), Y_max_ex, M_deep_ex)
        assert M_up >= Y_max_ex and M_up >= M_deep_ex
        for i in range(m_dim):
            rhs = (
                base_c[i]
                + sum((c * Y_up[j] for j, c in adj_ex[i].items()), Fr(0))
                + rho_1 * Y_max_ex * unit_w_vec[i]
                + rho_1 * M_up
            )
            assert Y_up[i] >= rhs, (
                f"Coupled strip dual failed at {i}: {float(Y_up[i])} < {float(rhs)}"
            )
        return v_idx, Y_up, M_up

    parent_spokes = row_spokes(-1)
    front_spokes = row_spokes(0)
    front_rungs = [((t, -1, 0, 0), 1) for t in range(N)]
    outer_rungs_leaf = [((t, 0, 0, 0), 1) for t in range(N)]

    def strip_unfixed_links(w: int) -> set:
        links = set()
        for r in range(w):
            links.update(row_spokes(r))
            links.update(((t, r - 1, 0, 0), 1) for t in range(N))
        links.update(((t, w - 1, 0, 0), 1) for t in range(N))
        return links

    # Bottom-up induction across strip widths w = 1..N-1:
    child_data = {}
    for w in range(1, N):
        has_deeper = w > 1
        deeper = child_data[w - 1] if has_deeper else None
        # Explicitly assert that NO link in parent_spokes has any Wilson neighbor in S_{w-1}:
        if has_deeper:
            s_deep = {((c0, c1 + 1, c2, c3), d) for (c0, c1, c2, c3), d in strip_unfixed_links(w - 1)}
            for s_par in parent_spokes:
                assert nbr[s_par].isdisjoint(s_deep), f"Parent spoke {s_par} touched S_{w-1}!"

        per_pin = {}
        # Global (pin-independent) response caps M_w for external polymer kicks into S_w:
        # Use pin_rg_default = front_rungs[0] when an external non-parent link kicks S_w!
        for pin_rg in front_rungs:
            free_vars = (
                list(front_spokes)
                + [rg for rg in front_rungs if rg != pin_rg]
                + ([] if has_deeper else list(outer_rungs_leaf))
            )
            m_dim = len(free_vars)
            v_idx = {l: i for i, l in enumerate(free_vars)}

            wilson_ret_adj = {}
            unit_w_vec = [Fr(0)] * m_dim
            deep_M_term_const = Fr(0)
            deep_M_unit_const = Fr(0)
            deep_sup_sum_ret = Fr(0)

            if has_deeper:
                def_entry = deeper["default_caps"]
                deep_M_term_const = def_entry["M_term"]
                deep_M_unit_const = def_entry["M_unit"]
                deep_sup_sum_ret = def_entry["sup_sum_ret"]
                for l_in in front_spokes:
                    i_in = v_idx[l_in]
                    l_sh = ((l_in[0][0], l_in[0][1] - 1, l_in[0][2], l_in[0][3]), l_in[1])
                    sp_entry = deeper["by_spoke"][l_sh]
                    unit_w_vec[i_in] = sp_entry["W_unit"]
                    wilson_ret_adj[i_in] = {
                        v_idx[((rc0, rc1 + 1, rc2, rc3), rd)]: coeff
                        for ((rc0, rc1, rc2, rc3), rd), coeff in sp_entry["W_ret"].items()
                    }

            # (1) `unit` basis (`c_u == 1` on all of S_w):
            unit_base = [Fr(1)] * m_dim
            if has_deeper:
                for l_in in front_spokes:
                    l_sh = ((l_in[0][0], l_in[0][1] - 1, l_in[0][2], l_in[0][3]), l_in[1])
                    unit_base[v_idx[l_in]] += deeper["by_spoke"][l_sh]["W_unit"]
            _, Y_unit, M_unit = solve_coupled_strip_system(
                free_vars,
                unit_base,
                wilson_ret_adj,
                unit_w_vec,
                deep_M_unit_const,
                deep_M_unit_const,
                deep_sup_sum_ret,
            )

            # (2) `term` basis (`c_u == w_u` on all of S_w):
            term_base = [vP if l[1] in (0, 1) else Fr(1) for l in free_vars]
            if has_deeper:
                for l_in in front_spokes:
                    l_sh = ((l_in[0][0], l_in[0][1] - 1, l_in[0][2], l_in[0][3]), l_in[1])
                    term_base[v_idx[l_in]] += deeper["by_spoke"][l_sh]["W_term"]
            _, Y_term, M_term = solve_coupled_strip_system(
                free_vars,
                term_base,
                wilson_ret_adj,
                unit_w_vec,
                deep_M_term_const,
                deep_M_unit_const,
                deep_sup_sum_ret,
            )

            # (3) `ret[s]` basis (`c^{(s)}_u = x_eff * 1_{u in F_w n nbr(s)}` on F_w, 0 on S_{w-1}):
            Y_ret_map = {}
            M_ret_map = {}
            for s in parent_spokes:
                C_s = [x_eff if l in nbr[s] else Fr(0) for l in free_vars]
                if any(c > 0 for c in C_s):
                    _, Y_s, M_s = solve_coupled_strip_system(
                        free_vars,
                        C_s,
                        wilson_ret_adj,
                        unit_w_vec,
                        Fr(0),
                        deep_M_unit_const,
                        deep_sup_sum_ret,
                    )
                    Y_ret_map[s] = Y_s
                    M_ret_map[s] = M_s

            # Exact pointwise sup over ALL v in S_w of sum_{s in parent_spokes} Y_s(v):
            front_sum_ret = [
                sum((Y_s[i] for Y_s in Y_ret_map.values()), Fr(0))
                for i in range(m_dim)
            ]
            max_front_sum_ret = max(front_sum_ret) if front_sum_ret else Fr(0)
            if has_deeper:
                max_sp_sum_ret = max(front_sum_ret[v_idx[sp]] for sp in front_spokes)
                sum_M_s = sum(M_ret_map.values(), Fr(0))
                deep_sum_ret_cap = (
                    rho_1 * sum_M_s * deep_M_unit_const
                    + max_sp_sum_ret * deep_sup_sum_ret
                )
                sup_sum_ret_pin = max(max_front_sum_ret, deep_sum_ret_cap)
            else:
                sup_sum_ret_pin = max_front_sum_ret

            per_pin[pin_rg] = (
                v_idx,
                Y_term,
                M_term,
                Y_unit,
                M_unit,
                Y_ret_map,
                sup_sum_ret_pin,
            )

        # Take max over all pins so M_term, M_unit, sup_sum_ret bound EVERY pin choice uniformly!
        unif_M_term = max(per_pin[rg][2] for rg in front_rungs)
        unif_M_unit = max(per_pin[rg][4] for rg in front_rungs)
        unif_sup_sum_ret = max(per_pin[rg][6] for rg in front_rungs)
        by_spoke = {}
        for a in parent_spokes:
            pin_a = next(rg for rg in front_rungs if rg in nbr[a])
            v_idx, Y_term, _, Y_unit, _, Y_ret_map, _ = per_pin[pin_a]
            kicks_a = [v_idx[l] for l in nbr[a] if l != pin_a and l in v_idx]
            W_term_a = x_eff * sum((Y_term[i] for i in kicks_a), Fr(0))
            W_unit_a = x_eff * sum((Y_unit[i] for i in kicks_a), Fr(0))
            W_ret_a = {}
            for s, Y_s in Y_ret_map.items():
                val = x_eff * sum((Y_s[i] for i in kicks_a), Fr(0))
                if val > 0:
                    W_ret_a[s] = val
            by_spoke[a] = {
                "W_term": W_term_a,
                "W_unit": W_unit_a,
                "W_ret": W_ret_a,
            }

        child_data[w] = {
            "default_caps": {
                "M_term": unif_M_term,
                "M_unit": unif_M_unit,
                "sup_sum_ret": unif_sup_sum_ret,
            },
            "by_spoke": by_spoke,
        }

    def swap01(l):
        (c0, c1, c2, c3), d = l
        return ((c1, c0, c2, c3), 1 if d == 0 else (0 if d == 1 else d))

    def shift_row(l, dr: int):
        (c0, c1, c2, c3), d = l
        return ((c0, c1 + dr, c2, c3), d)

    plaq_of_ev = {e: next(p for p in P if e in p) for e in Ev}
    root_cache = {}
    Z_block_max = Fr(0)

    def get_root(r0: int, pin_c):
        key = (r0, pin_c)
        if key in root_cache:
            return root_cache[key]
        sp_r0 = row_spokes(r0)
        rungs_minus = [((t, -1, 0, 0), 1) for t in range(N)] if r0 == 0 else []
        rungs_plus = [((t, N - 1, 0, 0), 1) for t in range(N)] if r0 == N - 1 else []
        free_vars = [l for l in (sp_r0 + rungs_minus + rungs_plus) if l != pin_c]
        m_dim = len(free_vars)
        v_idx = {l: i for i, l in enumerate(free_vars)}

        w_minus, w_plus = r0, N - 1 - r0

        def ref_y(l):
            (c0, c1, c2, c3), d0 = l
            return (
                ((c0, r0 - 2 - c1, c2, c3), 1)
                if d0 == 1
                else ((c0, r0 - 1 - c1, c2, c3), d0)
            )

        # Explicitly verify Wilson non-adjacency between (F_root \ sp_r0) and child strips,
        # and between C_- and C_+:
        c_plus_links = {shift_row(l, r0 + 1) for l in strip_unfixed_links(w_plus)} if w_plus > 0 else set()
        c_minus_links = {ref_y(l) for l in strip_unfixed_links(w_minus)} if w_minus > 0 else set()
        for l_bd in (rungs_minus + rungs_plus):
            assert nbr[l_bd].isdisjoint(c_plus_links | c_minus_links)
        for l_p in c_plus_links:
            assert nbr[l_p].isdisjoint(c_minus_links)

        base_c = [vP if l[1] in (0, 1) else Fr(1) for l in free_vars]
        wilson_ret_adj = {}
        unit_M_coeff = [Fr(0)] * m_dim

        # Branch response cap parameters (M_term, M_unit, sup_sum_ret) for C_+ and C_-:
        branches_caps = []
        if w_plus > 0:
            ch_p = child_data[w_plus]
            caps_p = ch_p["default_caps"]
            branches_caps.append((caps_p["M_term"], caps_p["M_unit"], caps_p["sup_sum_ret"]))
            for l_in in sp_r0:
                if l_in not in v_idx:
                    continue
                i_in = v_idx[l_in]
                ent = ch_p["by_spoke"][shift_row(l_in, -r0 - 1)]
                base_c[i_in] += ent["W_term"]
                unit_M_coeff[i_in] += ent["W_unit"]
                d = wilson_ret_adj.setdefault(i_in, {})
                for l_ret_m1, coeff in ent["W_ret"].items():
                    l_ret = shift_row(l_ret_m1, r0 + 1)
                    if l_ret in v_idx:
                        idx_r = v_idx[l_ret]
                        d[idx_r] = d.get(idx_r, Fr(0)) + coeff

        if w_minus > 0:
            ch_m = child_data[w_minus]
            caps_m = ch_m["default_caps"]
            branches_caps.append((caps_m["M_term"], caps_m["M_unit"], caps_m["sup_sum_ret"]))
            for l_in in sp_r0:
                if l_in not in v_idx:
                    continue
                i_in = v_idx[l_in]
                ent = ch_m["by_spoke"][ref_y(l_in)]
                base_c[i_in] += ent["W_term"]
                unit_M_coeff[i_in] += ent["W_unit"]
                d = wilson_ret_adj.setdefault(i_in, {})
                for l_ret_m1, coeff in ent["W_ret"].items():
                    l_ret = ref_y(l_ret_m1)
                    if l_ret in v_idx:
                        idx_r = v_idx[l_ret]
                        d[idx_r] = d.get(idx_r, Fr(0)) + coeff

        # Solve coupled root system in float, then round UP and verify in 100% exact Fraction!
        adj_ex = []
        adj_fl = []
        for i_in, l_in in enumerate(free_vars):
            d_ex = {}
            for l_t in nbr[l_in]:
                if l_t != l_in and l_t in v_idx:
                    idx_t = v_idx[l_t]
                    d_ex[idx_t] = d_ex.get(idx_t, Fr(0)) + x_eff
            if i_in in wilson_ret_adj:
                for idx_t, coeff in wilson_ret_adj[i_in].items():
                    if coeff > 0:
                        d_ex[idx_t] = d_ex.get(idx_t, Fr(0)) + coeff
            adj_ex.append(d_ex)
            adj_fl.append({k: float(v) for k, v in d_ex.items()})

        pr_fl = float(rho_1)
        bc_fl = [float(c) for c in base_c]
        umc_fl = [float(u) for u in unit_M_coeff]
        br_fl = [(float(mc), float(mu), float(ssr)) for mc, mu, ssr in branches_caps]
        z = [c + 1e-6 for c in bc_fl]
        M_fl = max(z)
        for _ in range(600):
            zmax = max(z)
            cand_M = [zmax]
            for mc_f, mu_f, ssr_f in br_fl:
                cand_M.append(mc_f + pr_fl * M_fl * mu_f + zmax * ssr_f)
            nM = max(cand_M) + 2e-7
            nz = [
                bc_fl[i]
                + sum(c * z[j] for j, c in adj_fl[i].items())
                + pr_fl * nM * (1.0 + umc_fl[i])
                + 2e-7
                for i in range(m_dim)
            ]
            if max(max(abs(nz[i] - z[i]) for i in range(m_dim)), abs(nM - M_fl)) < 1e-13:
                z, M_fl = nz, nM
                break
            z, M_fl = nz, nM

        Z_root = [Fr(max(0, int(math.ceil(val * D_vec))), D_vec) for val in z]
        Z_root_max = max(Z_root)
        M_root = max(Fr(max(0, int(math.ceil(M_fl * D_vec))), D_vec), Z_root_max)
        # Assert M_root >= max(Z_root) AND M_root >= M_branch for EVERY child branch in exact Fraction!
        assert M_root >= Z_root_max
        for mc_ex, mu_ex, ssr_ex in branches_caps:
            m_br_ex = mc_ex + rho_1 * M_root * mu_ex + Z_root_max * ssr_ex
            assert M_root >= m_br_ex, f"Root branch cap failed: {float(M_root)} < {float(m_br_ex)}"

        # Assert exact root inequality at EVERY i in F_root:
        for i in range(m_dim):
            rhs = (
                base_c[i]
                + sum((c * Z_root[j] for j, c in adj_ex[i].items()), Fr(0))
                + rho_1 * M_root * (Fr(1) + unit_M_coeff[i])
            )
            assert Z_root[i] >= rhs, f"Root dual failed at {i}: {float(Z_root[i])} < {float(rhs)}"

        root_cache[key] = (v_idx, Z_root, M_root, c_plus_links | c_minus_links)
        return root_cache[key]

    tot_by_dir = [Fr(0), Fr(0), Fr(0), Fr(0)]
    for e in Ev:
        p = plaq_of_ev[e]
        in_B = [l for l in p if l in B]
        ib = [l for l in in_B if l[0] in Q and add4(l[0], E4[l[1]]) in Q]
        ax_cands = [ib[0][1]] if len(ib) == 1 else [0, 1]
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
            touched = [l for l in in_B_m if l in active_cands]
            for pin_c in touched:
                v_idx, z_root, M_root, child_links_u = get_root(r0, pin_c)
                # Verify exterior event link e_m has ZERO Wilson neighbors in C_- u C_+:
                assert nbr[e_m].isdisjoint(child_links_u)
                Z_block_max = max(Z_block_max, M_root)
                c_val = x_eff * sum(
                    (z_root[v_idx[l]] for l in nbr[e_m] if l != pin_c and l in v_idx),
                    Fr(0),
                )
                if best_c is None or c_val < best_c:
                    best_c = c_val
        tot_by_dir[e[1]] += best_c

    assert vP >= Fr(1)
    n_P = N * (N + 1)
    n_N = 2 * N * N
    assert sum(1 for l in B if l[1] == 0) == n_P
    assert sum(1 for l in B if l[1] == 2) == n_N
    blocks_6plane = 3 * n_P + 3 * n_N

    if vP == Fr(1):
        cover_mode = "6plane_unit_weight"
        alpha_wilson_tilted = Fr(3, 2) * sum(tot_by_dir, Fr(0)) / blocks_6plane
        poly_cover_factor = Fr(1)
        alpha_eff = alpha_wilson_tilted + Z_block_max * rho_1
    else:
        cover_mode = "1plane_spatial_weighted"
        q_P = max(tot_by_dir[0], tot_by_dir[1]) / (n_P * vP)
        q_N = max(tot_by_dir[2], tot_by_dir[3]) / n_N
        alpha_wilson_tilted = max(q_P, q_N)
        poly_cover_factor = Fr(max(n_P, n_N), 1) / min(n_P * vP, Fr(n_N))
        alpha_eff = alpha_wilson_tilted + poly_cover_factor * Z_block_max * rho_1

    assert alpha_eff < 1, f"Effective-action contraction failed: alpha_eff = {float(alpha_eff)} >= 1"

    k7_rad = min(omega_0 / 4, rho_1 / 24)
    return {
        "N": N,
        "cover_mode": cover_mode,
        "vP": f"{vP.numerator}/{vP.denominator}",
        "n_P": n_P,
        "n_N": n_N,
        "beta": f"{beta.numerator}/{beta.denominator}",
        "beta_float": float(beta),
        "omega_0": f"{omega_0.numerator}/{omega_0.denominator}",
        "rho_1": f"{rho_1.numerator}/{rho_1.denominator}",
        "Z_block_max_float": float(Z_block_max),
        "alpha_wilson_tilted_float": float(alpha_wilson_tilted),
        "alpha_eff": f"{alpha_eff.numerator}/{alpha_eff.denominator}",
        "alpha_eff_float": float(alpha_eff),
        "margin_float": float(1 - alpha_eff),
        "k7_beta_A_radius": f"{k7_rad.numerator}/{k7_rad.denominator}",
        "k7_beta_A_radius_float": float(k7_rad),
    }


def main():
    print("=" * 78)
    print("SECTION 3 EXACT RATIONAL VERIFIER: MIDDLE-BAND VIRIAL & EFFECTIVE-ACTION BALL")
    print("=" * 78)

    print("\n[1/4] Certifying Theorem 3.1 SU(2) Wilson continuous (0, 5/2] sub-unitarity & spin decrease...")
    wilson_cont = certify_wilson_continuous_0_to_2_5()
    print(
        f"  [PASS] Continuous s in (0, 5/2] ({wilson_cont['monotone_bessel_bins']} bins + analytic (0, 1/10]): "
        f"sup kappa_el(j=1/2) <= {wilson_cont['sup_kappa_el_half_float']:.6f} < 1, "
        f"min(k_1/2 - k_1) >= {wilson_cont['min_spin_gap_half_minus_1_float']:.5f} > 0, "
        f"min(k_1 - k_3/2) >= {wilson_cont['min_spin_gap_1_minus_3half_float']:.5f} > 0"
    )
    for s_k, vals in wilson_cont["point_benchmarks"].items():
        print(
            f"  [PT]   s = {s_k:>6s}: kappa_el(j=1/2) in [{vals['j_1_2'][0]:.6f}, {vals['j_1_2'][1]:.6f}] < 1 "
            f"(j=1: {vals['j_1'][1]:.5f}, j=3/2: {vals['j_3_2'][1]:.5f})"
        )

    print("\n[2/4] Certifying Theorem 3.1 K7 breakdown (spin-reversal & super-unitary electric rate)...")
    k7_low = k7_kappa_enclosure(Fr(1, 5), [1, 2, 3], M_quad=360)
    assert k7_low[3][0] > k7_low[2][1], (
        f"K7 spin reversal not separated: j=3/2 {k7_low[3]} vs j=1 {k7_low[2]}"
    )
    print(
        f"  [PASS] K7 at (3/10, 9/50): kappa(j=3/2) >= {float(k7_low[3][0]):.5f} > "
        f"{float(k7_low[2][1]):.5f} >= kappa(j=1) (spin-monotonicity BROKEN!)"
    )

    k7_coex = k7_kappa_enclosure(Fr(1, 1), [1, 2], M_quad=480)
    assert k7_coex[1][0] > Fr(23, 20), f"K7 super-unitarity failed: {k7_coex[1]}"
    print(
        f"  [PASS] K7 at (3/2, 9/10):  kappa(j=1/2) in [{float(k7_coex[1][0]):.5f}, {float(k7_coex[1][1]):.5f}] > 23/20 > 1!"
    )

    print("\n[3/4] Certifying Theorem 3.3(A) Pure Hand-Proved Star Effective-Action Balls (periods >= 3, no SYM)...")
    star_balls = []
    for b_st, om_st, rh_st in [
        (Fr(0, 1), Fr(1, 1), Fr(1, 4)),
        (Fr(1, 4), Fr(1, 20), Fr(1, 20)),
        (Fr(7, 20), Fr(1, 200), Fr(1, 500)),
        (Fr(9, 25), Fr(1, 5000), Fr(1, 25000)),
    ]:
        sb = certify_hand_star_eff_ball(b_st, om_st, rh_st)
        star_balls.append(sb)
        print(
            f"  [PASS] Star ball at beta={sb['beta']} ({sb['beta_float']:.3f}), "
            f"omega_0={sb['omega_0']}, rho_1={sb['rho_1']}: alpha_star_eff = {sb['alpha_star_eff_float']:.6f} < 1"
        )

    print("\n[4/4] Certifying Theorem 3.3(B) Repaired Q_8x8 Effective-Action Strong Balls (ZERO Lemma SYM)...")
    eff_balls = []
    configs = [
        # (beta, vP, omega_0, rho_1)
        (Fr(0, 1), Fr(1, 1), Fr(1, 2), Fr(1, 25)),
        (Fr(2, 5), Fr(1, 1), Fr(1, 50), Fr(1, 1000)),
        (Fr(2, 5), Fr(171, 100), Fr(1, 20), Fr(1, 400)),
        (Fr(43, 100), Fr(171, 100), Fr(1, 100), Fr(1, 2000)),
        (Fr(219, 500), Fr(171, 100), Fr(1, 2000), Fr(1, 50000)),
        (Fr(9, 20), Fr(171, 100), Fr(1, 5000), Fr(1, 100000)),
    ]
    for b_val, vp_val, om_val, rh_val in configs:
        res = certify_1L_square_and_eff_ball(8, b_val, vp_val, om_val, rh_val)
        eff_balls.append(res)
        print(
            f"  [PASS] Q_8x8 ball at beta={res['beta']} ({res['beta_float']:.3f}, vP={res['vP']}), "
            f"omega_0={res['omega_0']}, rho_1={res['rho_1']}: "
            f"alpha_eff = {res['alpha_eff_float']:.6f} < 1 (Z_max={res['Z_block_max_float']:.2f}, K7 |beta_A| <= {res['k7_beta_A_radius']})"
        )

    out_path = HERE / "midband_and_effball_certificates_agy.json"
    out_path.write_text(
        json.dumps(
            {
                "status": "ALL_SECTION_3_MIDBAND_AND_EFFBALL_CHECKS_PASSED",
                "wilson_kappa_el_continuous": wilson_cont,
                "k7_low_s_0_2": {str(k): [float(v[0]), float(v[1])] for k, v in k7_low.items()},
                "k7_coex_s_1_0": {str(k): [float(v[0]), float(v[1])] for k, v in k7_coex.items()},
                "effective_action_balls_star_hand_no_SYM": star_balls,
                "effective_action_balls_Q8x8_no_SYM": eff_balls,
            },
            indent=2,
        )
    )
    print(f"  [SAVE] Saved exact mid-band & effective-action certificates to {out_path}")
    print("\nALL SECTION 3 EXACT RATIONAL CHECKS PASSED.")


if __name__ == "__main__":
    main()
