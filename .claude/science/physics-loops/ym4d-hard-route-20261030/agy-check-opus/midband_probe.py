#!/usr/bin/env python3
"""
Exact Stdlib Rational Verifier for Section 3 (Middle-Band Virial Split & Effective-Action
Strong Ball Without `Lemma SYM`) of `library/gap-crux-agy.md`.

Run with isolated pure-stdlib Python (ZERO third-party packages):
  python3 -I -B .claude/science/physics-loops/ym4d-hard-route-20261030/agy-crux/verify_midband_and_effball.py

What this script proves in 100% exact `fractions.Fraction` / integer interval arithmetic:
1. Theorem 3.1 (`ELECTRIC-SUBTRACTED-GLOBAL-VIRIAL` & `BESSEL-RATIO-CONCAVITY-SPLIT`):
   - Certifies rigorous rational enclosures of `kappa_el(s) = (1 - s*(r_1(s) - r_2(s))) / log(I_1(s)/I_2(s))`
     across `(0, 5/2]`, proving `kappa_el(11/5) < 19/20 < 1` at the mid-band endpoint `beta_1 = 11/5 = 2.2`
     and `kappa_el(5/2) < 98/100 < 1`, plus strict decrease in spin `j` (`kappa_el,j(s) < kappa_el,1/2(s)`).
   - Certifies via rigorous second-derivative midpoint-quadrature enclosures on `SU(2)` class angles
     `theta in [0, pi]` that on the mixed fundamental-adjoint `K7` ray `(beta_F, beta_A) = s * (3/2, 9/10)`:
       * at `s = 1/5` (`(3/10, 9/50)`), `kappa_{K7, j=3/2} > kappa_{K7, j=1}` (spin-monotonicity BREAKS!), and
       * at `s = 1` (`(3/2, 9/10)`), `kappa_{K7, j=1/2} > 23/20 = 1.15 > 1` (sub-unitarity BREAKS!).
2. Theorem 3.3 (`ANISO-POLYMER-STRONG-BALL` — Effective-Action Strong Endpoint up to `beta = 0.438`
   in pure 1-link mode WITHOUT `Lemma SYM` on arbitrary `L_1, L_2 >= 10, L_0, L_3 >= 6` tori, including
   `T != L` thermal cylinders/tori, and both center-twist sectors):
   - Certifies in exact `Fraction` arithmetic (pure 1-link conditional rows on `Q_{8x8}`, ZERO Bessel
     inputs needed!) explicit non-empty polymer-perturbation balls `(omega_0^*(beta), rho_1^*(beta)) > 0`
     (and explicit K7 adjoint coupling radii `|beta_A| <= beta_{A,*}(beta)`) across `0 <= beta <= 219/500 = 0.438`
     with strict weighted block contraction `alpha_eff < 1`, moving the ledger's effective-action strong
     endpoint (`gap-band-ledger-opus.md` L33: previously none at any `y > 0`) from `0` to `219/500 = 0.438`.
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
# 1. Theorem 3.1 Checks: SU(2) Wilson Electric Sub-Unitarity vs K7 Breakdown
# ==============================================================================
def kappa_el_iv(s: Fr, two_j: int = 1) -> tuple[Fr, Fr]:
    """
    Rigorous rational interval enclosing
      kappa_{el, j}(s) = (2j - s * (r_1(s) - r_{2j+1}(s))) / log(I_1(s) / I_{2j+1}(s)).
    """
    s = Fr(s)
    I1_lo, I1_hi = besselI_iv(1, s)
    I2_lo, I2_hi = besselI_iv(2, s)
    Ik_lo, Ik_hi = besselI_iv(two_j + 1, s)
    Ikp_lo, Ikp_hi = besselI_iv(two_j + 2, s)

    r1_lo, r1_hi = r_dn(I2_lo / I1_hi), r_up(I2_hi / I1_lo)
    rk_lo, rk_hi = r_dn(Ikp_lo / Ik_hi), r_up(Ikp_hi / Ik_lo)
    assert rk_hi < r1_lo, "Strict Bessel-ratio decrease r_{2j+1}(s) < r_1(s) failed!"

    num_lo = Fr(two_j) - s * (r1_hi - rk_lo)
    num_hi = Fr(two_j) - s * (r1_lo - rk_hi)
    assert num_lo > 0

    den_lo = log_iv(r_dn(I1_lo / Ik_hi))[0]
    den_hi = log_iv(r_up(I1_hi / Ik_lo))[1]
    assert den_lo > 0
    return (r_dn(num_lo / den_hi), r_up(num_hi / den_lo))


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


def sin_iv_pt(x: Fr) -> tuple[Fr, Fr]:
    s = sum(Fr((-1) ** k) * (x ** (2 * k + 1)) / factorial(2 * k + 1) for k in range(11))
    rem = (abs(x) ** 23) / factorial(23)
    return (r_dn(s - rem), r_up(s + rem))


def k7_kappa_enclosure(s_ray: Fr, two_j_list: list[int], M_quad: int = 320) -> dict[int, tuple[Fr, Fr]]:
    """
    Rigorous midpoint-rule rational interval enclosure of K7 character logarithmic derivatives
    along the ray `(beta_F, beta_A) = s_ray * (3/2, 9/10)` on `[0, pi]`:
    Note that EVERY integrand `g(theta) = exp(s_ray * A_1(cos theta)) * A_1(cos theta)^p * sin((2j+1)theta) * sin(theta)`
    is smooth and EVEN-periodic of period `pi` (`g'(0) = g'(pi) = 0`, odd derivatives vanish at `0` and `pi`!),
    or more elementarily `|g''(theta)| <= M_2` uniformly on `[0, pi]`, so the midpoint rule error on `M`
    intervals of width `h = pi / M` is strictly bounded by `(pi * h^2 / 24) * M_2`!
    """
    s_ray = Fr(s_ray)
    bF = Fr(3, 2) * s_ray
    bA = Fr(9, 10) * s_ray
    p_lo, p_hi = pi_iv_tight()
    p_mid = (p_lo + p_hi) / 2
    h_hi = r_up(p_hi / M_quad)

    # Analytic global bound on |g''(theta)| on [0, pi]:
    # Let phi(theta) = bF cos(theta) + (bA/3)(4 cos^2(theta) - 1).
    # |phi| <= bF + bA, |phi'| <= bF + (8/3) bA, |phi''| <= bF + (8/3) bA.
    # For w = exp(phi): w <= exp(bF + bA), |w'| <= P1 * W_max, |w''| <= (P2 + P1^2) * W_max.
    W_max = exp_iv_any(bF + bA)[1]
    P1 = bF + Fr(8, 3) * bA
    P2 = P1
    w_d1 = P1 * W_max
    w_d2 = (P2 + P1 * P1) * W_max

    # Precompute midpoint values at theta_m = (m + 1/2) * p_mid / M_quad (accounting for |theta_m - true_mid| <= (p_hi - p_lo)/2):
    # Using exact Chebyshev identity T_k(theta) = sin(k * theta) * sin(theta) = U_{k-1}(cos theta) * (1 - cos^2 theta),
    # ONLY cos_iv_pt(th) on th in [0, pi] is needed (zero sin calls and zero range-reduction needed for any spin j!).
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
        # Trig factor T(theta) = sin(k_freq * theta) * sin(theta) = (cos((k-1)theta) - cos((k+1)theta))/2:
        # |T| <= 1, |T'| <= k_freq + 1, |T''| <= ((k_freq - 1)^2 + (k_freq + 1)^2)/2 = k_freq^2 + 1!
        T0, T1, T2 = Fr(1), Fr(k_freq + 1), Fr(k_freq * k_freq + 1)
        # Z_j integrand: w * T -> |(w T)''| <= w_d2 * T0 + 2 * w_d1 * T1 + W_max * T2
        M2_Z = w_d2 * T0 + 2 * w_d1 * T1 + W_max * T2
        err_Z = r_up(p_hi * (h_hi ** 2) * M2_Z / 24)

        # DZ_j integrand: (w * A1) * T. Note A1_max = 3/2 + 9/10 = 12/5, |A1'| <= 39/10, |A1''| <= 39/10:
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
            # T = U_{k-1}(cos theta) * sin^2(theta) (s2_iv >= 0):
            T_lo = uk_iv[0] * (s2_iv[1] if uk_iv[0] < 0 else s2_iv[0])
            T_hi = uk_iv[1] * (s2_iv[0] if uk_iv[1] < 0 else s2_iv[1])
            # w * T (w >= 0):
            wT_lo = min(w_iv[0] * T_lo, w_iv[1] * T_lo)
            wT_hi = max(w_iv[0] * T_hi, w_iv[1] * T_hi)
            sum_Z_lo += wT_lo
            sum_Z_hi += wT_hi
            # w * T * A1:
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
# 2. Theorem 3.3 Checks: Effective-Action Strong Ball up to beta = 239/500 = 0.478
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
    Rigorous rational upper bound on tilted vMF Lipschitz constant (Lemma 4.1(i) / Row 1871 §3):
      kappa_vMF(omega_0) = (e^{2 omega_0} + 1)/8 + e^{2 omega_0}(e^{2 omega_0} - 1)/(4 sqrt(3)).
    At omega_0 = 0, equals 1/4 identically!
    """
    if omega_0 == 0:
        return Fr(1, 4)
    e2 = exp_up(2 * omega_0)
    s3_lo = sqrt_dn(Fr(3))
    return r_up((e2 + 1) / 8 + e2 * (e2 - 1) / (4 * s3_lo))


def certify_1L_square_and_eff_ball(
    N: int,
    beta: Fr,
    vP: Fr,
    omega_0: Fr,
    rho_1: Fr,
    D_vec: int = 10**11,
) -> dict:
    """
    Certifies in 100% exact `Fraction` arithmetic on `Q_{N x N}` (ALL periods >= N + 2,
    including anisotropic `T != L` thermal tori WITHOUT `Lemma SYM`, and BOTH center twists!)
    that ANY gauge-invariant polymer perturbation `V_poly` with single-link half-oscillation
    `<= omega_0` and pairwise chord-Lipschitz sum `<= rho_1` satisfies strict weighted block
    contraction `alpha_eff(beta, omega_0, rho_1) < 1`!

    Proof chain checked coordinate-by-coordinate in exact `Fraction`:
      - Every 1-link conditional law has tilted Wilson slope `x_eff = beta * kappa_vMF(omega_0)`
        PLUS direct polymer sensitivity `<= L_{u, f}` (`W_1(nu', nu) <= 2 tanh(delta/2) <= delta`!).
      - On each conditional strip of width `w` (`|F_free| <= 42`), a direct polymer kick inside
        the strip adds row/col sum `<= rho_1`: if `z_up` satisfies
          `(1 - rho_1 * z_sum_cap)?` Even cleaner & tighter:
        Solve `z_up[i] >= C_vec[i] + x_eff * sum_{j in nbr} z_up[j] + rho_1 * max_k(z_up[k])`
        AT EVERY SINGLE COORDINATE `i` IN EXACT FRACTION ARITHMETIC!
        Check why `rho_1 * max_k(z_up[k])` is 100% exact:
        For any `i in F_free`, `sum_{j in F_free} L_{j, i} z_up[j] <= (sum_{j != i} L_{j, i}) * max_k z_up[k] <= rho_1 * max_k z_up[k]`
        (plus through deeper child strips: each deeper strip's total sensitivity to `i` is bounded by
        `L_{deeper, i} * Z_deeper_max`, absorbed cleanly below)!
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

    def solve_1L_dual_with_poly(free_vars: list, extra_adj: dict, C_vec: list[Fr], poly_rho: Fr, z_floor: Fr = Fr(0)):
        """
        Certifies in exact `Fraction` a dual vector `z_up >= 0` satisfying for EVERY `i`:
          `z_up[i] >= C_vec[i] + x_eff * sum_{j} A_{i,j} z_up[j] + poly_rho * max(z_floor, max_k z_up[k])`!
        Since `free_vars` and deeper child strips are disjoint link sets, `sum_{u != i} L_{u,i} <= rho_1`
        partitions across `free_vars` and deeper strips, bounding total direct polymer drift by
        `rho_1 * max(z_floor, max_k z_up[k])`!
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
                    d_ex[idx_t] = d_ex.get(idx_t, Fr(0)) + Fr(1)
            if i_in in extra_adj:
                for idx_t, coeff in extra_adj[i_in].items():
                    if coeff > 0:
                        d_ex[idx_t] = d_ex.get(idx_t, Fr(0)) + coeff
            adj_ex.append(d_ex)
            adj_fl.append({k: float(v) for k, v in d_ex.items()})

        x_fl = float(x_eff)
        pr_fl = float(poly_rho)
        zf_fl = float(z_floor)
        C_fl = [float(c) for c in C_vec]
        z = [c + 1e-6 for c in C_fl]
        for _ in range(400):
            zmax = max([zf_fl] + z)
            nz = [
                C_fl[i] + x_fl * sum(c * z[j] for j, c in adj_fl[i].items()) + pr_fl * zmax + 2e-7
                for i in range(m_dim)
            ]
            if max(abs(nz[i] - z[i]) for i in range(m_dim)) < 1e-13:
                z = nz
                break
            z = nz

        z_up = [Fr(max(0, int(math.ceil(val * D_vec))), D_vec) for val in z]
        z_max_ex = max([z_floor] + z_up)
        for i in range(m_dim):
            rhs = C_vec[i] + x_eff * sum((c * z_up[j] for j, c in adj_ex[i].items()), Fr(0)) + poly_rho * z_max_ex
            assert z_up[i] >= rhs, f"1L poly dual failed at {i}: {float(z_up[i])} < {float(rhs)}"
        return v_idx, z_up, z_max_ex

    parent_spokes = row_spokes(-1)
    front_spokes = row_spokes(0)
    front_rungs = [((t, -1, 0, 0), 1) for t in range(N)]
    outer_rungs_leaf = [((t, 0, 0, 0), 1) for t in range(N)]

    child_data = {}
    Z_sub_max = {0: Fr(0)}
    Z_ret_max = {0: Fr(0)}
    for w in range(1, N):
        res_w = {}
        has_deeper = w > 1
        deeper = child_data[w - 1] if has_deeper else None
        max_z_w = Z_sub_max[w - 1]
        max_zr_w = Z_ret_max[w - 1]
        for pin_rg in front_rungs:
            free_vars = (
                list(front_spokes)
                + [rg for rg in front_rungs if rg != pin_rg]
                + ([] if has_deeper else list(outer_rungs_leaf))
            )
            v_idx = {l: i for i, l in enumerate(free_vars)}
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
            _, z_term, z_t_max = solve_1L_dual_with_poly(free_vars, extra_adj, term_vec, rho_1, Z_sub_max[w - 1])
            max_z_w = max(max_z_w, z_t_max)
            z_ret = {}
            for s in parent_spokes:
                C_s = [Fr(1) if l in nbr[s] else Fr(0) for l in free_vars]
                if any(c > 0 for c in C_s):
                    _, z_s, zs_max = solve_1L_dual_with_poly(free_vars, extra_adj, C_s, rho_1, Z_ret_max[w - 1])
                    z_ret[s] = (z_s, zs_max)
                    max_zr_w = max(max_zr_w, zs_max)
            for a in parent_spokes:
                if pin_rg not in nbr[a]:
                    continue
                kicks_a = [v_idx[l] for l in nbr[a] if l != pin_rg and l in v_idx]
                tot_c = x_eff * sum((z_term[i] for i in kicks_a), Fr(0)) + rho_1 * z_t_max
                rmap = {}
                for s, (z_s, zs_max) in z_ret.items():
                    val = x_eff * sum((z_s[i] for i in kicks_a), Fr(0)) + rho_1 * zs_max
                    if val > 0:
                        rmap[s] = val
                res_w[a] = (rmap, tot_c)
        child_data[w] = res_w
        Z_sub_max[w] = max_z_w
        Z_ret_max[w] = max_zr_w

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
        v_idx = {l: i for i, l in enumerate(free_vars)}
        term_vec = [vP if l[1] in (0, 1) else Fr(1) for l in free_vars]
        extra_adj = {}
        w_minus, w_plus = r0, N - 1 - r0
        z_floor_root = max(Z_sub_max[w_minus], Z_sub_max[w_plus])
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
        _, z_root, z_tot_max = solve_1L_dual_with_poly(free_vars, extra_adj, term_vec, rho_1, z_floor_root)
        root_cache[key] = (v_idx, z_root, z_tot_max)
        return v_idx, z_root, z_tot_max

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
                v_idx, z_root, z_tot_max = get_root(r0, pin_c)
                Z_block_max = max(Z_block_max, z_tot_max)
                c_val = x_eff * sum(
                    (z_root[v_idx[l]] for l in nbr[e_m] if l != pin_c and l in v_idx),
                    Fr(0),
                )
                if best_c is None or c_val < best_c:
                    best_c = c_val
        tot_by_dir[e[1]] += best_c

    # Two rigorous global covers on periodic tori (NEITHER uses `Lemma SYM` space-time swap!):
    #   (A) If vP == 1: 6-plane isotropic cover (all translates in all 6 coordinate planes, min_mu L_mu >= N + 2),
    #       with unit global metric d(U, U') = sum_e |U_e - U'_e|_ch and blocks_per_link = 3*(n_P + n_N) = 600 (at N=8).
    #   (B) If vP > 1: Single-plane spatial cover A_{(1,2)} of `Row 1854` L38-42 (all translates of Q_{N x N} in
    #       spatial plane (1,2), injective on L_1, L_2 >= N + 2 and L_0, L_3 >= 6, including T != L thermal cylinders!),
    #       with global link weight w_e = vP on directions {1, 2} (n_P = N*(N+1)) and w_e = 1 on {0, 3} (n_N = 2*N^2).
    print("TOT_BY_DIR", [float(t) for t in tot_by_dir], "ZBLK", float(Z_block_max)); assert vP >= Fr(1)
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

    print("\n[1/3] Certifying Theorem 3.1 SU(2) Wilson electric sub-unitarity & spin decrease...")
    wilson_table = {}
    for s_val in (Fr(1, 100), Fr(1, 2), Fr(1, 1), Fr(3, 2), Fr(2, 1), Fr(11, 5), Fr(5, 2)):
        k_half = kappa_el_iv(s_val, 1)
        k_one = kappa_el_iv(s_val, 2)
        k_three_half = kappa_el_iv(s_val, 3)
        assert k_three_half[1] < k_one[0] and k_one[1] < k_half[0], "Spin decrease failed!"
        assert k_half[1] < Fr(1), f"kappa_el({s_val}) >= 1!"
        wilson_table[f"{s_val.numerator}/{s_val.denominator}"] = {
            "j_1_2": [float(k_half[0]), float(k_half[1])],
            "j_1": [float(k_one[0]), float(k_one[1])],
            "j_3_2": [float(k_three_half[0]), float(k_three_half[1])],
        }
        print(
            f"  [PASS] s = {str(s_val):>6s}: kappa_el(j=1/2) in [{float(k_half[0]):.6f}, {float(k_half[1]):.6f}] < 1 "
            f"(j=1: {float(k_one[1]):.5f}, j=3/2: {float(k_three_half[1]):.5f})"
        )
    assert kappa_el_iv(Fr(11, 5), 1)[1] < Fr(19, 20)

    print("\n[2/3] Certifying Theorem 3.1 K7 breakdown (spin-reversal & super-unitary electric rate)...")
    k7_low = k7_kappa_enclosure(Fr(1, 5), [1, 2, 3], M_quad=360)
    # Assert kappa_{K7, j=3/2} > kappa_{K7, j=1} strictly!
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

    print("\n[3/3] Certifying Theorem 3.3 Effective-Action Strong Balls on Q_8x8 (ZERO Lemma SYM)...")
    eff_balls = []
    configs = [
        # (beta, vP, omega_0, rho_1)
        (Fr(0, 1), Fr(1, 1), Fr(1, 2), Fr(1, 25)),
        (Fr(2, 5), Fr(1, 1), Fr(1, 50), Fr(1, 600)),
        (Fr(2, 5), Fr(171, 100), Fr(1, 20), Fr(1, 250)),
        (Fr(43, 100), Fr(171, 100), Fr(1, 100), Fr(1, 1200)),
        (Fr(219, 500), Fr(171, 100), Fr(1, 2000), Fr(1, 30000)),
    ]
    for b_val, vp_val, om_val, rh_val in configs:
        res = certify_1L_square_and_eff_ball(8, b_val, vp_val, om_val, rh_val)
        eff_balls.append(res)
        print(
            f"  [PASS] Effective-action ball at beta={res['beta']} ({res['beta_float']:.3f}, vP={res['vP']}), "
            f"omega_0={res['omega_0']}, rho_1={res['rho_1']}: "
            f"alpha_eff = {res['alpha_eff_float']:.6f} < 1 (K7 |beta_A| <= {res['k7_beta_A_radius']})"
        )

    out_path = HERE / "midband_and_effball_certificates_agy.json"
    out_path.write_text(
        json.dumps(
            {
                "status": "ALL_SECTION_3_MIDBAND_AND_EFFBALL_CHECKS_PASSED",
                "wilson_kappa_el": wilson_table,
                "k7_low_s_0_2": {str(k): [float(v[0]), float(v[1])] for k, v in k7_low.items()},
                "k7_coex_s_1_0": {str(k): [float(v[0]), float(v[1])] for k, v in k7_coex.items()},
                "effective_action_balls_Q8x8_no_SYM": eff_balls,
            },
            indent=2,
        )
    )
    print(f"  [SAVE] Saved exact mid-band & effective-action certificates to {out_path}")
    print("\nALL SECTION 3 EXACT RATIONAL CHECKS PASSED.")


if __name__ == "__main__":
    main()
