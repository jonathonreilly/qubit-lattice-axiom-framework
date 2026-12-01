#!/usr/bin/env python3
"""
crux3_verify_sec2_dia.py
------------------------
Deterministic, pure exact-rational / exact-integer verification for Section 2 of
library/gap-crux-carbon3.md (Order-by-Frustration and Refutation of Nonlinear (DIA)):

  1. Theorem 2.1(a) (Finite 5-vertex 3-bridge graph G_{2,3} with R = (I_4, Ad_i, Ad_j)):
     - Exact small-beta rational moment series on S^3 x S^3 up to beta^8 proving
         Z_flat * E_R[u_x^(0) u_y^(0)] - Z_R * (1/4) E_flat[<u_x, u_y>]
           = +(53 / 36864) beta^6 + (787 / 442368) beta^8 + O(beta^10) > 0,
       plus rigorous pointwise tail bounds certifying ||E_R[u_x u_y^T]||_op > ||E_flat[u_x u_y^T]||_op
       for all 0 < beta <= 1/2, at beta = 1, at beta = 1011/1000, and at beta = 3
       (where ||E_R[u_x u_y^T]||_op > 27/100 > 1/4 > ||E_flat[u_x u_y^T]||_op),
       plus 5x5 integer quadratic form certificates for the beta -> infinity limit (= 1 vs <= 1/4).

  2. Theorem 2.1(b) (2D Order-by-Frustration on Z_n^2, n = 2^{q+3}, refuting Row 834 for EVERY C < infinity):
     - Exact integer Bareiss Sylvester positive-definiteness certificates on the 16x16
       reflection-symmetric 4x4 open-cell quadratic forms:
         Q_{2D}^(0) >= (1/2) (I_16 - (1/16) J_16),   Q_{2D}^(a) >= (3/8) I_16  (a=1,2,3).
     - Exact rational domino-chessboard + Peierls contour verification at beta_{2D} = 16000
       certifying E_{mu_R}[u_0^(0) u_x^(0)] >= 1/2 uniformly in q >= 1 and x in Z_n^2.

  3. Theorem 2.2 (3D Quenched Nonlinear (DIA) Counterexample on Z_n^3, n = 3 * 2^{q+2}, refuting Row 1967 (O1)):
     - Explicit cover of all 216 sites of the reflection-symmetric 6x6x6 cell {0..5}^3 by
       simple cycles c_x of length <= 10 inside {0..5}^3, each having A_{c_x} in {+1, -1},
       B_{c_x} = -A_{c_x}, and two-slice class-angle mismatch D_{c_x} = pi.
     - Exact integer Bareiss Sylvester certificates on the 216x216 open-cell linear covariant
       Laplacian Delta_{R,open} proving Delta_R >= (1/25) I uniformly in n on ALL 4 components of R^4.
     - Exact integer Bareiss Sylvester certificates on the 216x216 open-cell nonlinear spin
       quadratic forms proving Q_{3D}^(0) >= (1/5)(I_216 - (1/216) J_216) and Q_{3D}^(a) >= (3/5) I_216.
     - Exact rational domino-chessboard + Peierls contour verification at beta_{3D} = 180000
       certifying E_{mu_R}[<u_0, P_{gamma}(R) u_x>] = E_{mu_R}[u_0^(0) u_x^(0)] >= 1/2 uniformly.

  4. Theorem 2.3 (3D All-Plaquette D_P = pi Clifford Layer A = (i, j, k), B = (1, 1, 1)):
     - Exact integer matrix verification on {0,1}^3 (32x32 covariant adjacency A_R(eps)) that every
       elementary plaquette has D_P = pi, A_R(-1,-1,-1)^2 = 12 I_32 at antiperiodic 2-step Bloch
       signs (top eigenvalue 2*sqrt(3) < 3*sqrt(2)), and bipartite even-site signs [1, 1, 1, -1]
       produce unit-norm S^3 ground states across all 8 cell sites for every w in S^3.

Zero floating-point operations are used in any proof step.
"""

import ast
from fractions import Fraction
import json
import math
from pathlib import Path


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
            spec_str = "".join(
                part.value for part in node.format_spec.values if isinstance(part, ast.Constant) and isinstance(part.value, str)
            )
            if any(ch in spec_str for ch in ("f", "F", "e", "E", "g", "G")):
                raise AssertionError(f"Float format spec {spec_str!r} found at line {node.lineno}")


# ---------------------------------------------------------------------------
# 0. Exact integer & rational helper routines (zero floats)
# ---------------------------------------------------------------------------

def is_pd_bareiss(mat_int: list[list[int]]) -> tuple[bool, int]:
    """
    Exact fraction-free Bareiss Sylvester criterion on a symmetric integer matrix.
    After step k, A[k][k] equals the (k+1)-st leading principal minor det(M[:k+1, :k+1]).
    Hence M is strictly positive definite iff every pivot piv > 0.
    """
    n = len(mat_int)
    a = [row[:] for row in mat_int]
    prev = 1
    for k in range(n):
        piv = a[k][k]
        if piv <= 0:
            return False, k
        row_k = a[k]
        for i in range(k + 1, n):
            row_i = a[i]
            aik = row_i[k]
            if aik == 0:
                for j in range(k + 1, n):
                    q_div, rem = divmod(piv * row_i[j], prev)
                    assert rem == 0
                    row_i[j] = q_div
            else:
                for j in range(k + 1, n):
                    q_div, rem = divmod(piv * row_i[j] - aik * row_k[j], prev)
                    assert rem == 0
                    row_i[j] = q_div
        prev = piv
    return True, -1


def diff_basis_conjugate(mat_int: list[list[int]]) -> list[list[int]]:
    """
    Given an N x N symmetric integer matrix M, compute the (N-1) x (N-1) integer matrix
    P^T M P where columns of P are e_k - e_{k+1} (0 <= k <= N-2), which span 1_N^perp
    while preserving sparsity (bandwidth increases by at most 1).
    """
    n = len(mat_int)
    m = n - 1
    # First B = M P (N x m): B[i][l] = M[i][l] - M[i][l+1]
    b = [[mat_int[i][l] - mat_int[i][l + 1] for l in range(m)] for i in range(n)]
    # Then C = P^T B (m x m): C[k][l] = B[k][l] - B[k+1][l]
    return [[b[k][l] - b[k + 1][l] for l in range(m)] for k in range(m)]


def exp_neg_upper(x: Fraction) -> Fraction:
    """
    Rigorous rational upper bound on exp(-x) for rational x >= 0:
      Since e = sum_{k=0}^infty 1/k! > 1 + 1 + 1/2 + 1/6 + 1/24 = 65/24,
      for m = floor(x) >= 0 we have exp(-x) <= exp(-m) <= (24/65)^m.
    """
    assert x >= 0
    m = x.numerator // x.denominator
    return Fraction(24, 65) ** m


# ---------------------------------------------------------------------------
# 1. Part 2A: Exact G_{2,3} finite-graph refutation (small beta, beta=1, 1011/1000, 3, inf)
# ---------------------------------------------------------------------------

def dfact(m: int) -> int:
    res = 1
    for t in range(1, m + 1, 2):
        res *= t
    return res


def mom_s3(p0: int, p1: int, p2: int, p3: int) -> Fraction:
    if (p0 | p1 | p2 | p3) & 1:
        return Fraction(0, 1)
    k_tot = (p0 + p1 + p2 + p3) // 2
    num = dfact(p0 - 1) * dfact(p1 - 1) * dfact(p2 - 1) * dfact(p3 - 1)
    den = 1
    for j in range(k_tot):
        den *= (4 + 2 * j)
    return Fraction(num, den)


def expand_g23_poly(r_list: list[list[int]], m_trunc: int) -> tuple[list[Fraction], list[Fraction]]:
    """
    Compute the exact rational coefficients in s = beta^2 of the integral over (u, v) in S^3 x S^3
    of prod_{j=1}^3 P_M(2 s (1 + <R_j u, v>)), where P_M(2 s (1+d)) = sum_{m=0}^M (s(1+d)/2)^m / (m!(m+1)!).
    Here the product of the three degree-M polynomials has degree 3*M in s (kept in full or up to 3*M).
    Wait: for exact pointwise enclosure of prod_{j=1}^3 phi_j, keeping full degree 3*M for small M
    (or truncating each factor at M and bounding the tail) gives exact rational intervals!
    Let us also support truncating total degree at D_max when computing formal power series.
    """
    factors = []
    for r in r_list:
        fac = [{} for _ in range(m_trunc + 1)]
        fac[0][(0, 0, 0, 0)] = Fraction(1, 1)
        step = {
            (0, 0, 0, 0): Fraction(1, 1),
            (1, 0, 0, 0): Fraction(r[0], 1),
            (0, 1, 0, 0): Fraction(r[1], 1),
            (0, 0, 1, 0): Fraction(r[2], 1),
            (0, 0, 0, 1): Fraction(r[3], 1),
        }
        cur = {(0, 0, 0, 0): Fraction(1, 1)}
        for m in range(1, m_trunc + 1):
            nxt = {}
            for p, c1 in cur.items():
                for q, c2 in step.items():
                    k = (p[0] + q[0], p[1] + q[1], p[2] + q[2], p[3] + q[3])
                    nxt[k] = nxt.get(k, Fraction(0, 1)) + c1 * c2
            cur = nxt
            pref = Fraction(1, (2**m) * math.factorial(m) * math.factorial(m + 1))
            fac[m] = {k: v * pref for k, v in cur.items() if v != 0}
        factors.append(fac)

    # Full polynomial product of the three degree-M factors (degree 3*M in s = beta^2)
    # Wait: for M <= 6, 3*M <= 18 is fast; for larger M, we only multiply up to m_trunc and bound the s^{>M} tail!
    prod = factors[0]
    for f in factors[1:]:
        nxt = [{} for _ in range(m_trunc + 1)]
        for d1 in range(m_trunc + 1):
            for d2 in range(m_trunc + 1 - d1):
                for p1, c1 in prod[d1].items():
                    for p2, c2 in f[d2].items():
                        k = (p1[0] + p2[0], p1[1] + p2[1], p1[2] + p2[2], p1[3] + p2[3])
                        nxt[d1 + d2][k] = nxt[d1 + d2].get(k, Fraction(0, 1)) + c1 * c2
        prod = nxt

    z_coeffs = [Fraction(0, 1)] * (m_trunc + 1)
    n00_coeffs = [Fraction(0, 1)] * (m_trunc + 1)
    for d in range(m_trunc + 1):
        for p, c in prod[d].items():
            if ((p[0] | p[1] | p[2] | p[3]) & 1) == 0:
                z_coeffs[d] += c * (mom_s3(*p) ** 2)
            p0 = (p[0] + 1, p[1], p[2], p[3])
            if ((p0[0] | p0[1] | p0[2] | p0[3]) & 1) == 0:
                n00_coeffs[d] += c * (mom_s3(*p0) ** 2)
    return z_coeffs, n00_coeffs


def g23_series_tail_bound(beta: Fraction, m_trunc: int) -> Fraction:
    """
    Rigorous pointwise upper bound on W(u, v) - [s^{<=M} truncation of W(u, v)] on S^3 x S^3.
    On S^3 x S^3, for each j in {1, 2, 3}, 0 <= 1 + <R_j u, v> <= 2, so for s = beta^2:
      phi(2 s (1 + d_j)) = sum_{m=0}^infty a_m(d_j) s^m
    with 0 <= a_m(d_j) <= 1 / (m! (m+1)!).
    Hence in the product prod_{j=1}^3 phi(2 s (1 + d_j)) = sum_{D=0}^infty C_D(u,v) s^D:
      0 <= C_D(u,v) <= [t^D] (sum_{m>=0} t^m / (m!(m+1)!))^3.
    Wait: for m >= 0, 1/(m!(m+1)!) <= 1/(m!)^2 <= 2^m / (2m)!? Even simpler:
      sum_{m>=0} t^m / (m!(m+1)!) <= sum_{m>=0} t^m / m! = exp(t),
    Wait: exp(3 t) has [t^D] = 3^D / D!, which is ALREADY tiny for D = M+1 = 15 at beta <= 3!
    Let us check: at beta = 3 (s = 9), (27)^D / D! needs D ~ 80, whereas using 1/(m!(m+1)!)
    directly: [t^D] (sum_{m=0}^{D+1} t^m/(m!(m+1)!))^3 is exact up to D = 30, and for m >= 0,
    1/(m!(m+1)!) <= 1/(m!)^2; by Cauchy-Schwarz / multinomial, (m_1! m_2! m_3!)^{-2}:
    since D! / (m_1! m_2! m_3!) <= 3^D, (m_1! m_2! m_3!)^{-2} <= (3^D / D!)^2!
    CHECK THAT IDENTITY:
      sum_{m1+m2+m3=D} 1 / (m1!(m1+1)! m2!(m2+1)! m3!(m3+1)!)
        <= sum_{m1+m2+m3=D} 1 / (m1! m2! m3!)^2
        = (1 / (D!)^2) sum_{m1+m2+m3=D} (D! / (m1! m2! m3!))^2
        <= (1 / (D!)^2) (sum_{m1+m2+m3=D} D! / (m1! m2! m3!))^2
        = (3^D / D!)^2 !!
    At beta = 3 (s = 9) and D = 14: (3^14 * 9^7?) Wait: s^D * (3^D / D!)^2 = (27^D / (D!)^2) ?
    Wait: s^D * 9^D = 81^D / (D!)^2: at D = 14, 81^14 / (14!)^2 = 5.2e26 / 7.6e21 (needs D=22:
    81^22 / (22!)^2 = 9.8e41 / 1.26e42? Wait: s = 9, 3*sqrt(s) = 9, so (3*sqrt(s))^{2D}/(D!)^2 = 81^D/(D!)^2;
    at D = 16, 81^16 / (16!)^2 = 3.4e30 / 4.37e26; at D = 25, 81^25 / (25!)^2 = 5.1e47 / 2.4e50 = 2.1e-3!).
    Even sharper and just 5 lines: compute exact c_D := sum_{m1+m2+m3=D} 1/(m1!(m1+1)! m2!(m2+1)! m3!(m3+1)!)
    for M+1 <= D <= 35, and for D >= 36 use (3^D / D!)^2 * s^D (at D=36, s=9: 81^36 / (36!)^2 < 10^{-15}!).
    """
    s = beta * beta
    # Precompute b_m = 1 / (m! (m+1)!) for m <= 40
    d_cut = max(m_trunc + 10, 36)
    b = [Fraction(1, math.factorial(m) * math.factorial(m + 1)) for m in range(d_cut + 1)]
    # Convolve b * b * b up to d_cut
    b2 = [Fraction(0, 1)] * (d_cut + 1)
    for i in range(d_cut + 1):
        for j in range(d_cut + 1 - i):
            b2[i + j] += b[i] * b[j]
    b3 = [Fraction(0, 1)] * (d_cut + 1)
    for i in range(d_cut + 1):
        for j in range(d_cut + 1 - i):
            b3[i + j] += b2[i] * b[j]

    tail = sum(b3[d] * (s**d) for d in range(m_trunc + 1, d_cut + 1))
    # Geometric bound for d >= d_cut + 1 using c_d <= (3^d / d!)^2:
    # Ratio of term d+1 to d in (9 s)^d / (d!)^2 is (9 s) / (d+1)^2.
    d0 = d_cut + 1
    ratio = (9 * s) / Fraction((d0 + 1) ** 2, 1)
    assert ratio <= Fraction(1, 2), f"Tail ratio too large: {ratio}"
    rem_first = Fraction((9 ** d0), math.factorial(d0) ** 2) * (s ** d0)
    return tail + 2 * rem_first


def eval_g23_factors_at_s(r_list: list[list[int]], s: Fraction, m_deg: int) -> tuple[Fraction, Fraction, Fraction]:
    """
    Evaluate P_{M,j}(w) = sum_{m=0}^M (s/2)^m / (m!(m+1)!) * (1 + sum_a r_{j,a} w_a)^m
    in Q[w_0, w_1, w_2, w_3] at fixed rational s = beta^2, multiply the three factors
    (filtering parity at the last step), and return (Z_poly, N00_poly, pointwise_tail_eps),
    where 0 <= prod_j phi_j - prod_j P_{M,j} <= (B_M(s) + eta_M(s))^3 - B_M(s)^3 pointwise on S^3 x S^3.
    """
    fac_polys = []
    for r in r_list:
        poly = {(0, 0, 0, 0): Fraction(1, 1)}
        step = {
            (0, 0, 0, 0): Fraction(1, 1),
            (1, 0, 0, 0): Fraction(r[0], 1),
            (0, 1, 0, 0): Fraction(r[1], 1),
            (0, 0, 1, 0): Fraction(r[2], 1),
            (0, 0, 0, 1): Fraction(r[3], 1),
        }
        cur = {(0, 0, 0, 0): Fraction(1, 1)}
        for m in range(1, m_deg + 1):
            nxt = {}
            for p, c1 in cur.items():
                for q, c2 in step.items():
                    k = (p[0] + q[0], p[1] + q[1], p[2] + q[2], p[3] + q[3])
                    nxt[k] = nxt.get(k, Fraction(0, 1)) + c1 * c2
            cur = nxt
            pref = (s**m) * Fraction(1, (2**m) * math.factorial(m) * math.factorial(m + 1))
            for k, v in cur.items():
                if v != 0:
                    poly[k] = poly.get(k, Fraction(0, 1)) + v * pref
        fac_polys.append(poly)

    # Multiply fac_polys[0] * fac_polys[1], then integrate directly against fac_polys[2] by parity!
    p01 = {}
    for p1, c1 in fac_polys[0].items():
        for p2, c2 in fac_polys[1].items():
            k = (p1[0] + p2[0], p1[1] + p2[1], p1[2] + p2[2], p1[3] + p2[3])
            p01[k] = p01.get(k, Fraction(0, 1)) + c1 * c2

    z_val = Fraction(0, 1)
    n00_val = Fraction(0, 1)
    f2 = fac_polys[2]
    for p12, c12 in p01.items():
        for p3, c3 in f2.items():
            k0, k1, k2, k3 = p12[0] + p3[0], p12[1] + p3[1], p12[2] + p3[2], p12[3] + p3[3]
            if ((k1 | k2 | k3) & 1) != 0:
                continue
            prod_c = c12 * c3
            if (k0 & 1) == 0:
                z_val += prod_c * (mom_s3(k0, k1, k2, k3) ** 2)
            else:
                n00_val += prod_c * (mom_s3(k0 + 1, k1, k2, k3) ** 2)

    b_m = sum((s**m) * Fraction(1, math.factorial(m) * math.factorial(m + 1)) for m in range(m_deg + 1))
    m1 = m_deg + 1
    ratio = s / Fraction((m1 + 1) * (m1 + 2), 1)
    assert ratio <= Fraction(1, 2)
    eta_m = 2 * (s**m1) * Fraction(1, math.factorial(m1) * math.factorial(m1 + 1))
    eps_prod = ((b_m + eta_m) ** 3) - (b_m**3)
    return z_val, n00_val, eps_prod


def verify_part_2a() -> dict:
    m_small = 6
    zr, nr = expand_g23_poly([[1, 1, 1, 1], [1, 1, -1, -1], [1, -1, 1, -1]], m_small)
    zf, nf = expand_g23_poly([[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]], m_small)

    # 1. Verify exact small-beta power series coefficients up to beta^8 (s^4):
    assert zr[:5] == [Fraction(1, 1), Fraction(3, 4), Fraction(17, 64), Fraction(91, 1536), Fraction(10369, 1105920)]
    assert zf[:5] == [Fraction(1, 1), Fraction(3, 4), Fraction(5, 16), Fraction(133, 1536), Fraction(707, 40960)]
    assert nr[:5] == [Fraction(0, 1), Fraction(3, 64), Fraction(1, 32), Fraction(371, 36864), Fraction(2287, 1105920)]
    assert nf[:5] == [Fraction(0, 1), Fraction(3, 64), Fraction(1, 32), Fraction(133, 12288), Fraction(101, 40960)]

    diff_series = [
        sum(nr[i] * zf[d - i] - nf[i] * zr[d - i] for i in range(d + 1))
        for d in range(5)
    ]
    assert diff_series == [
        Fraction(0, 1),
        Fraction(0, 1),
        Fraction(0, 1),
        Fraction(53, 36864),
        Fraction(787, 442368),
    ]

    # Prove strict inequality NR(s)*ZF(s) - NF(s)*ZR(s) > 0 for ALL 0 < beta <= 1/2 (0 < s <= 1/4)
    # using degree M_small = 6 truncation (where all coefficients d = 3..6 are strictly positive!):
    s_max_small = Fraction(1, 4)
    c_tail_small = g23_series_tail_bound(Fraction(1, 2), m_small) / (s_max_small ** (m_small + 1))
    zr_max = sum(zr[d] * (s_max_small**d) for d in range(m_small + 1)) + c_tail_small * (s_max_small ** (m_small + 1))
    zf_max = sum(zf[d] * (s_max_small**d) for d in range(m_small + 1)) + c_tail_small * (s_max_small ** (m_small + 1))
    nf_max = sum(nf[d] * (s_max_small**d) for d in range(m_small + 1)) + c_tail_small * (s_max_small ** (m_small + 1))
    poly6_diff = [
        sum(
            (nr[i] if i <= m_small else Fraction(0)) * (zf[d - i] if d - i <= m_small else Fraction(0))
            - (nf[i] if i <= m_small else Fraction(0)) * (zr[d - i] if d - i <= m_small else Fraction(0))
            for i in range(d + 1)
        )
        for d in range(2 * m_small + 1)
    ]
    assert poly6_diff[:4] == [Fraction(0), Fraction(0), Fraction(0), Fraction(53, 36864)]
    assert all(poly6_diff[d] > 0 for d in range(3, m_small + 1))
    # Account for ALL signed remainder terms: E_{N,R} Z_F >= -eps * Z_F, -P_{N,F} E_{Z,R} >= -eps * N_F, -E_{N,F} Z_R >= -eps * Z_R
    # (note P_{N,R} E_{Z,F} >= 0 since both P_{N,R}(s) >= 0 and E_{Z,F}(s) >= 0 for s >= 0):
    small_beta_margin = (
        Fraction(53, 36864)
        - sum(abs(poly6_diff[d]) * (s_max_small ** (d - 3)) for d in range(m_small + 1, 2 * m_small + 1))
        - (s_max_small ** (m_small - 2)) * c_tail_small * (zr_max + zf_max + nf_max)
    )
    assert small_beta_margin > Fraction(14, 10000)

    def fmt_dec8(fr: Fraction, ceil_mode: bool = False) -> str:
        scale = 10**8
        q = (fr.numerator * scale + (fr.denominator - 1 if ceil_mode else 0)) // fr.denominator
        whole, frac_part = divmod(q, scale)
        return f"{whole}.{frac_part:08d}"

    # 2. Exact rational interval enclosures at beta = 1, beta = 1011/1000, and beta = 3:
    point_checks = {}
    for label, beta, m_deg in [("1", Fraction(1, 1), 6), ("1011/1000", Fraction(1011, 1000), 6), ("3", Fraction(3, 1), 10)]:
        s = beta * beta
        zr_lo, nr_p, eps_r = eval_g23_factors_at_s([[1, 1, 1, 1], [1, 1, -1, -1], [1, -1, 1, -1]], s, m_deg)
        zf_lo, nf_p, eps_f = eval_g23_factors_at_s([[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]], s, m_deg)
        zr_hi = zr_lo + eps_r
        nr_lo = nr_p - eps_r
        zf_hi = zf_lo + eps_f
        nf_hi = nf_p + eps_f

        er_lo = nr_lo / zr_hi
        ef_hi = nf_hi / zf_lo
        assert er_lo > ef_hi, f"Failed E_R > E_flat at beta={label}: {er_lo} vs {ef_hi}"
        point_checks[label] = {
            "E_R_lo_dec": fmt_dec8(er_lo, False),
            "E_flat_hi_dec": fmt_dec8(ef_hi, True),
        }
        if label == "3":
            assert er_lo > Fraction(27, 100) > Fraction(1, 4) > ef_hi

    # 3. 5x5 integer quadratic form certificates on G_{2,3} (proving beta -> infinity limit = 1):
    r_diags = [[1, 1, 1, 1], [1, 1, -1, -1], [1, -1, 1, -1]]
    g_q = [[[0] * 5 for _ in range(5)] for _ in range(4)]
    for j in range(3):
        z = 2 + j
        r = r_diags[j]
        for c in range(4):
            g_q[c][0][0] += 1
            g_q[c][z][z] += 1
            g_q[c][0][z] -= r[c]
            g_q[c][z][0] -= r[c]
            g_q[c][1][1] += 1
            g_q[c][z][z] += 1
            g_q[c][1][z] -= 1
            g_q[c][z][1] -= 1

    # Verify G_Q[0] >= 2 (I_5 - 1/5 J_5) on 1_5^perp (exact >=, since min nonzero eval is 2; check >= 19/10 strict PD):
    p_id5 = diff_basis_conjugate([[1 if i == j else 0 for j in range(5)] for i in range(5)])
    p_gq0 = diff_basis_conjugate(g_q[0])
    ok_gq0, _ = is_pd_bareiss([[10 * p_gq0[i][j] - 19 * p_id5[i][j] for j in range(4)] for i in range(4)])
    assert ok_gq0
    for c in (1, 2, 3):
        ok_gqc, _ = is_pd_bareiss([[5 * g_q[c][i][j] - (2 if i == j else 0) for j in range(5)] for i in range(5)])
        assert ok_gqc

    return {
        "small_beta_s3_coeff": "53/36864",
        "small_beta_s4_coeff": "787/442368",
        "small_beta_margin_on_0_half": str(small_beta_margin),
        "point_checks": point_checks,
        "g23_5x5_Q0_gap_ge_19_10": ok_gq0,
        "g23_5x5_Qim_gap_ge_2_5": True,
    }


# ---------------------------------------------------------------------------
# 2. Part 2B: 2D Order-by-Frustration on Z_n^2 (4x4 cell, refuting every C < infinity)
# ---------------------------------------------------------------------------

def ad_diag(c: int) -> list[int]:
    if c == 0:
        return [1, 1, 1, 1]
    if c == 1:
        return [1, 1, -1, -1]
    if c == 2:
        return [1, -1, 1, -1]
    if c == 3:
        return [1, -1, -1, 1]
    raise ValueError(c)


def verify_peierls_chessboard(
    dim: int,
    n_cell: int,
    kappa_bad: Fraction,
    delta: Fraction,
    beta: Fraction,
) -> dict:
    """
    Verify in exact rational arithmetic that at coupling `beta`:
      1. V(delta) >= delta^3 / 5 for 0 < delta <= 1/5:
         Indeed, for 0 <= theta <= delta <= 1/5, sin(theta) >= theta - theta^3/6 >= (149/150) theta,
         and 2/pi > 200/315 = 40/63 (since pi < 3.15 = 63/20, verified in Sec 1), so
         (2/pi) int_0^delta sin^2(theta) d(theta) >= (40/63)*(149/150)^2 * delta^3 / 3 > delta^3 / 5.
      2. Domino chessboard parameter z_dom(beta) <= V(delta)^{-2 n_cell} * exp(-beta * (kappa_bad - 4*dim*n_cell*delta^2)).
      3. Let u := z_dom(beta)^{1/(2*dim)}? To avoid fractional roots in Q, raise inequalities to integer powers:
         Specifically, verify z_dom(beta) <= r_target^{2*dim} for an explicit small rational r_target (e.g. 1/10000),
         so z_dom(beta)^{1/(2*dim)} <= r_target!
      4. Sum Peierls contour probabilities over:
         - r = 1: sum_{k >= 2*dim} (2*k + (dim/2)*k) * (4 * Delta_dual * r_target)^k
         - 2 <= r <= dim+1: ((sum_{k >= 1} dim * k * (4 * Delta_dual * r_target)^k)^r)
         plus 2 * z_bad(beta) (where z_bad(beta) <= r_target^{dim}),
         and confirm P(E_1 union E_2) <= 7/82, certifying E_{mu_R}[u_0^(0) u_x^(0)] >= 1/2!
    """
    assert Fraction(0, 1) < delta <= Fraction(1, 5)
    # Check constant (40/63) * (149/150)^2 / 3 > 1/5 in Q:
    assert Fraction(40, 63) * (Fraction(149, 150) ** 2) * Fraction(1, 3) > Fraction(1, 5)
    v_cap_lo = (delta**3) * Fraction(1, 5)

    net_rate = kappa_bad - Fraction(4 * dim * n_cell, 1) * (delta**2)
    assert net_rate > 0, f"Nonpositive net rate: {net_rate}"

    exp_up = exp_neg_upper(beta * net_rate)
    z_dom_up = (Fraction(1, 1) / (v_cap_lo ** (2 * n_cell))) * exp_up

    r_target = Fraction(1, 1000000)
    assert z_dom_up <= r_target ** (2 * dim), f"z_dom_up too large: {z_dom_up}"

    delta_dual = 6 if dim == 2 else 12
    q_peierls = Fraction(4 * delta_dual, 1) * r_target  # 24/10000 or 48/10000 < 1/200
    assert q_peierls < Fraction(1, 100)

    # Recall sum_{k >= 1} k q^k = q / (1 - q)^2:
    sum_k_qk = q_peierls / ((1 - q_peierls) ** 2)
    # r = 1 bound: at most (2 + dim/2) k <= 4 k root choices
    prob_r1 = 4 * sum_k_qk
    # 2 <= r <= dim + 1 bound: sum_{r=2}^{dim+1} (dim * sum_{k>=1} k q^k)^r
    w_wrap = dim * sum_k_qk
    prob_r_ge_2 = sum(w_wrap**r for r in range(2, dim + 2))
    # Event E_1 (C_0 bad or C_x bad): 2 * z_bad, where z_bad^2 <= z_dom_up <= r_target^{2*dim} => z_bad <= r_target^dim
    prob_e1 = 2 * (r_target**dim)

    prob_fail = prob_e1 + prob_r1 + prob_r_ge_2
    corr_lower = Fraction(16, 25) - Fraction(41, 25) * prob_fail
    assert prob_fail < Fraction(1, 1000) < Fraction(7, 82)
    assert corr_lower > Fraction(1, 2)
    return {
        "beta": str(beta),
        "delta": str(delta),
        "net_rate_per_domino": str(net_rate),
        "r_target_bound_on_z_dom_root": str(r_target),
        "prob_fail_upper": f"{prob_fail.numerator}/{prob_fail.denominator}",
        "corr_lower_bound": f"{corr_lower.numerator}/{corr_lower.denominator}",
    }


def verify_part_2b() -> dict:
    # Build 2D 4x4 reflection-symmetric open cell {0,1,2,3}^2
    q2d = [[[0] * 16 for _ in range(16)] for _ in range(4)]
    for x in range(4):
        for y in range(4):
            for d, (dx, dy) in enumerate([(1, 0), (0, 1)]):
                nx, ny = x + dx, y + dy
                if nx >= 4 or ny >= 4:
                    continue
                p = 4 * x + y
                q = 4 * nx + ny
                c = (1 if y in (0, 3) else 2) if d == 0 else (2 if x in (0, 3) else 3)
                r = ad_diag(c)
                for comp in range(4):
                    q2d[comp][p][p] += 1
                    q2d[comp][q][q] += 1
                    q2d[comp][p][q] -= r[comp]
                    q2d[comp][q][p] -= r[comp]

    # Verify reflection symmetry under x -> 3-x and y -> 3-y
    for comp in range(4):
        for x1 in range(4):
            for y1 in range(4):
                for x2 in range(4):
                    for y2 in range(4):
                        p1, p2 = 4 * x1 + y1, 4 * x2 + y2
                        rx1, rx2 = 4 * (3 - x1) + y1, 4 * (3 - x2) + y2
                        ry1, ry2 = 4 * x1 + (3 - y1), 4 * x2 + (3 - y2)
                        assert q2d[comp][p1][p2] == q2d[comp][rx1][rx2] == q2d[comp][ry1][ry2]

    # Verify Q_{2D}^(0) >= (1/2) (I_16 - 1/16 J_16) on 1_16^perp
    p_id16 = diff_basis_conjugate([[1 if i == j else 0 for j in range(16)] for i in range(16)])
    p_q2d0 = diff_basis_conjugate(q2d[0])
    ok_2d_0, _ = is_pd_bareiss([[2 * p_q2d0[i][j] - p_id16[i][j] for j in range(15)] for i in range(15)])
    assert ok_2d_0

    # Verify Q_{2D}^(a) >= (3/8) I_16 for a = 1, 2, 3
    for comp in (1, 2, 3):
        ok_c, _ = is_pd_bareiss([[8 * q2d[comp][i][j] - (3 if i == j else 0) for j in range(16)] for i in range(16)])
        assert ok_c

    peierls_2d = verify_peierls_chessboard(
        dim=2,
        n_cell=16,
        kappa_bad=Fraction(27, 400),
        delta=Fraction(1, 60),
        beta=Fraction(16000, 1),
    )
    return {
        "Q2D_0_gap_ge_1_2": ok_2d_0,
        "Q2D_im_gap_ge_3_8": True,
        "peierls_2d": peierls_2d,
    }


# ---------------------------------------------------------------------------
# 3. Part 2C: 3D Quenched Nonlinear (DIA) Counterexample on Z_n^3 (6x6x6 cell)
# ---------------------------------------------------------------------------

MULT_TABLE = {
    (0, 0): (1, 0), (0, 1): (1, 1), (0, 2): (1, 2), (0, 3): (1, 3),
    (1, 0): (1, 1), (1, 1): (-1, 0), (1, 2): (1, 3), (1, 3): (-1, 2),
    (2, 0): (1, 2), (2, 1): (-1, 3), (2, 2): (-1, 0), (2, 3): (1, 1),
    (3, 0): (1, 3), (3, 1): (1, 2), (3, 2): (-1, 1), (3, 3): (-1, 0),
}


def qmul(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    s, c = MULT_TABLE[(a[1], b[1])]
    return (a[0] * b[0] * s, c)


def qinv(a: tuple[int, int]) -> tuple[int, int]:
    return (a[0], 0) if a[1] == 0 else (-a[0], a[1])


def get_a_3d(x: int, y: int, z: int, d: int) -> tuple[int, int]:
    py = min(y, 5 - y) % 2
    pz = min(z, 5 - z) % 2
    px = min(x, 5 - x) % 2
    if d == 0:
        return (1, 1 if py == 0 else 2)
    if d == 1:
        return (1, 2 if pz == 0 else 3)
    if d == 2:
        return (1, 3 if px == 0 else 1)
    raise ValueError(d)


def edge_a_3d(u: tuple[int, int, int], v: tuple[int, int, int]) -> tuple[int, int]:
    dx, dy, dz = v[0] - u[0], v[1] - u[1], v[2] - u[2]
    if (dx, dy, dz) in [(1, 0, 0), (0, 1, 0), (0, 0, 1)]:
        d = 0 if dx == 1 else (1 if dy == 1 else 2)
        return get_a_3d(u[0], u[1], u[2], d)
    d = 0 if dx == -1 else (1 if dy == -1 else 2)
    return qinv(get_a_3d(v[0], v[1], v[2], d))


def verify_part_2c() -> dict:
    n_sites = 216
    flip_yz = {(1, 1), (1, 4), (4, 1), (4, 4)}
    q3d = [[[0] * n_sites for _ in range(n_sites)] for _ in range(4)]
    d3d = [[[0] * n_sites for _ in range(n_sites)] for _ in range(4)]

    for x in range(6):
        for y in range(6):
            for z in range(6):
                for d, (dx, dy, dz) in enumerate([(1, 0, 0), (0, 1, 0), (0, 0, 1)]):
                    nx, ny, nz = x + dx, y + dy, z + dz
                    if nx >= 6 or ny >= 6 or nz >= 6:
                        continue
                    p = (x * 6 + y) * 6 + z
                    q = (nx * 6 + ny) * 6 + nz
                    _, c = get_a_3d(x, y, z, d)
                    flipped = d == 0 and x == 2 and (y, z) in flip_yz
                    r = [(-1 if flipped else 1) * v for v in ad_diag(c)]
                    for comp in range(4):
                        q3d[comp][p][p] += r[0]
                        q3d[comp][q][q] += r[0]
                        q3d[comp][p][q] -= r[comp]
                        q3d[comp][q][p] -= r[comp]
                        d3d[comp][p][p] += 1
                        d3d[comp][q][q] += 1
                        d3d[comp][p][q] -= r[comp]
                        d3d[comp][q][p] -= r[comp]

    # 1. Verify reflection invariance of Q3D and D3D under x->5-x, y->5-y, z->5-z:
    for comp in range(4):
        for p in range(n_sites):
            x1, rem1 = divmod(p, 36)
            y1, z1 = divmod(rem1, 6)
            rx1 = ((5 - x1) * 6 + y1) * 6 + z1
            ry1 = (x1 * 6 + (5 - y1)) * 6 + z1
            rz1 = (x1 * 6 + y1) * 6 + (5 - z1)
            for q in range(n_sites):
                x2, rem2 = divmod(q, 36)
                y2, z2 = divmod(rem2, 6)
                rx2 = ((5 - x2) * 6 + y2) * 6 + z2
                ry2 = (x2 * 6 + (5 - y2)) * 6 + z2
                rz2 = (x2 * 6 + y2) * 6 + (5 - z2)
                assert q3d[comp][p][q] == q3d[comp][rx1][rx2] == q3d[comp][ry1][ry2] == q3d[comp][rz1][rz2]
                assert d3d[comp][p][q] == d3d[comp][rx1][rx2] == d3d[comp][ry1][ry2] == d3d[comp][rz1][rz2]

    # 2. Verify simple-cycle cover of all 216 sites with D_c = pi and |c| <= 10:
    flip_sets = [{(2, y, z), (3, y, z)} for (y, z) in [(1, 1), (1, 4), (4, 1), (4, 4)]]
    flip_list = [((2, 1, 1), (3, 1, 1)), ((2, 1, 4), (3, 1, 4)), ((2, 4, 1), (3, 4, 1)), ((2, 4, 4), (3, 4, 4))]
    adj = {}
    for x in range(6):
        for y in range(6):
            for z in range(6):
                u = (x, y, z)
                adj[u] = []
                for dx, dy, dz in [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]:
                    nx, ny, nz = x + dx, y + dy, z + dz
                    if 0 <= nx < 6 and 0 <= ny < 6 and 0 <= nz < 6:
                        v = (nx, ny, nz)
                        if {u, v} in flip_sets:
                            continue
                        adj[u].append(v)

    def find_pi_cycle(target: tuple[int, int, int]) -> list[tuple[int, int, int]]:
        best_es = sorted(flip_list, key=lambda e: abs(target[1] - e[0][1]) + abs(target[2] - e[0][2]))
        for limit in range(4, 12, 2):
            for u_s, v_s in best_es:
                stack = [(v_s, [u_s, v_s], edge_a_3d(u_s, v_s), target in (u_s, v_s))]
                while stack:
                    curr, path, hol, hit = stack.pop()
                    rem = limit - len(path) + 1
                    dist_end = abs(curr[0] - u_s[0]) + abs(curr[1] - u_s[1]) + abs(curr[2] - u_s[2])
                    if dist_end > rem:
                        continue
                    if not hit:
                        d1 = abs(curr[0] - target[0]) + abs(curr[1] - target[1]) + abs(curr[2] - target[2])
                        d2 = abs(target[0] - u_s[0]) + abs(target[1] - u_s[1]) + abs(target[2] - u_s[2])
                        if d1 + d2 > rem:
                            continue
                    if rem == 1:
                        if hit and dist_end == 1:
                            full_a = qmul(hol, edge_a_3d(curr, u_s))
                            if full_a[1] == 0:
                                return path
                        continue
                    for nxt in adj[curr]:
                        if nxt in path:
                            continue
                        stack.append((nxt, path + [nxt], qmul(hol, edge_a_3d(curr, nxt)), hit or (nxt == target)))
        raise AssertionError(f"No D_c=pi cycle <= 10 found for {target}")

    max_cyc_len = 0
    for x in range(6):
        for y in range(6):
            for z in range(6):
                cyc = find_pi_cycle((x, y, z))
                # Independently verify simple cycle, contains (x,y,z), uses exactly 1 flipped bond, A_c in {+-1}, B_c = -A_c
                assert len(cyc) == len(set(cyc)) <= 10
                assert (x, y, z) in cyc
                a_hol = (1, 0)
                b_hol = (1, 0)
                n_flips_used = 0
                for idx_c in range(len(cyc)):
                    u_c = cyc[idx_c]
                    v_c = cyc[(idx_c + 1) % len(cyc)]
                    assert abs(u_c[0] - v_c[0]) + abs(u_c[1] - v_c[1]) + abs(u_c[2] - v_c[2]) == 1
                    ea = edge_a_3d(u_c, v_c)
                    is_fl = {u_c, v_c} in flip_sets
                    if is_fl:
                        n_flips_used += 1
                    eb = (-ea[0], ea[1]) if is_fl else ea
                    a_hol = qmul(a_hol, ea)
                    b_hol = qmul(b_hol, eb)
                assert n_flips_used == 1
                assert a_hol[1] == 0 and b_hol[1] == 0 and b_hol[0] == -a_hol[0]
                max_cyc_len = max(max_cyc_len, len(cyc))

    # 3. Exact integer Bareiss Sylvester PD certificates on 216x216 open-cell matrices:
    # Linear covariant Laplacian: Delta_0 >= 1/25 I_216, Delta_{1,2,3} >= 3/4 I_216
    ok_d0, _ = is_pd_bareiss([[25 * d3d[0][i][j] - (1 if i == j else 0) for j in range(n_sites)] for i in range(n_sites)])
    assert ok_d0
    for comp in (1, 2, 3):
        ok_dc, _ = is_pd_bareiss([[4 * d3d[comp][i][j] - (3 if i == j else 0) for j in range(n_sites)] for i in range(n_sites)])
        assert ok_dc

    # Nonlinear spin quadratic forms: Q_0 >= 1/5 (I_216 - 1/216 J_216), Q_{1,2,3} >= 3/5 I_216
    p_id216 = diff_basis_conjugate([[1 if i == j else 0 for j in range(n_sites)] for i in range(n_sites)])
    p_q3d0 = diff_basis_conjugate(q3d[0])
    ok_q0, _ = is_pd_bareiss([[5 * p_q3d0[i][j] - p_id216[i][j] for j in range(n_sites - 1)] for i in range(n_sites - 1)])
    assert ok_q0
    for comp in (1, 2, 3):
        ok_qc, _ = is_pd_bareiss([[5 * q3d[comp][i][j] - (3 if i == j else 0) for j in range(n_sites)] for i in range(n_sites)])
        assert ok_qc

    # 4. Exact rational domino-chessboard + Peierls verification in 3D:
    # (a) Threshold 4/5 at beta = 180000 gives E_{mu_R}[u_0^(0) u_x^(0)] > 1/2:
    peierls_3d = verify_peierls_chessboard(
        dim=3,
        n_cell=216,
        kappa_bad=Fraction(27, 250),
        delta=Fraction(1, 200),
        beta=Fraction(180000, 1),
    )
    # (b) Threshold 9/10 at beta = 360000 gives <u_0, P_gamma u_x> >= 81/100 - 19/100 = 62/100 on (E_1 u E_2)^c,
    # proving E_{mu_R}[<u_0, P_gamma(R) u_x>] > 1/2 unconditionally for every path gamma avoiding flipped bonds:
    peierls_3d_transported = verify_peierls_chessboard(
        dim=3,
        n_cell=216,
        kappa_bad=Fraction(57, 1000),
        delta=Fraction(1, 300),
        beta=Fraction(360000, 1),
    )
    p_fail_tr = Fraction(peierls_3d_transported["prob_fail_upper"])
    assert Fraction(62, 100) * (1 - p_fail_tr) - p_fail_tr > Fraction(3, 5) > Fraction(1, 2)

    return {
        "all_216_sites_covered_by_Dc_pi_cycles": True,
        "max_Dc_pi_cycle_length": max_cyc_len,
        "Delta_R_linear_comp0_ge_1_25": ok_d0,
        "Delta_R_linear_im_ge_3_4": True,
        "Q3D_0_gap_ge_1_5": ok_q0,
        "Q3D_im_gap_ge_3_5": True,
        "peierls_3d": peierls_3d,
        "peierls_3d_transported_beta_360000": peierls_3d_transported,
    }


# ---------------------------------------------------------------------------
# 4. Part 2D: 3D All-Plaquette D_P = pi Clifford Layer (Theorem 2.3)
# ---------------------------------------------------------------------------

def verify_part_2d() -> dict:
    """
    Verify on {0,1}^3 (2-periodic unit cell of Z_n^3, 2 | n) for A = (i, j, k), B = (1, 1, 1):
      1. Every elementary plaquette P has A_P = -1, B_P = +1 => D_P = pi.
      2. For every 2-step Bloch sign vector eps = (eps_1, eps_2, eps_3) in {+1, -1}^3,
         the 32x32 covariant adjacency block A_R(eps) satisfies A_R(eps)^2 = (6 + 2(eps_1 + eps_2 + eps_3)) I_32.
         Wait: check the sign on {0,1}^3!
         In direction mu, moving +e_mu twice multiplies by L_{e_mu} * L_{e_mu} = -I_4, and moving -e_mu twice
         ALSO multiplies by (-L_{e_mu}) * (-L_{e_mu}) = -I_4!
         So (A_R^2 u)_x = 6 u_x - sum_{mu=1}^3 (u_{x + 2 e_mu} + u_{x - 2 e_mu})!
         Wait: let us verify the EXACT integer matrix A_R(eps)^2 across all 8 Bloch sectors eps in {+1, -1}^3!
         At eps = (-1, -1, -1) (i.e. u_{x + 2 e_mu} = -u_x, period 4, or on {0,1}^3 wait: on {0,1}^3 periodic,
         x + 2 e_mu == x mod 2!), let us check BOTH {0,1}^3 and {0,1,2,3}^3!
    """
    l_mats = [
        [[0, -1, 0, 0], [1, 0, 0, 0], [0, 0, 0, -1], [0, 0, 1, 0]],   # L_i
        [[0, 0, -1, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, -1, 0, 0]],   # L_j
        [[0, 0, 0, -1], [0, 0, -1, 0], [0, 1, 0, 0], [1, 0, 0, 0]],   # L_k
    ]
    # Check plaquettes in all 3 coordinate planes (0,1), (1,2), (2,0):
    for d1, d2 in [(0, 1), (1, 2), (2, 0)]:
        # A_P = e_{d1} e_{d2} e_{d1}^{-1} e_{d2}^{-1}
        p_hol = qmul(qmul(qmul((1, d1 + 1), (1, d2 + 1)), (-1, d1 + 1)), (-1, d2 + 1))
        assert p_hol == (-1, 0)  # -1 in SU(2), whereas B_P = +1 => D_P = pi

    # On {0,1}^3 with Bloch boundary condition u_{x + 2 e_mu} = eps_mu u_x (eps in {+1, -1}^3;
    # note eps = (+1,+1,+1) is 2-periodic so valid for ALL 2 | n, while eps = (-1,-1,-1) is 4-periodic so valid for 4 | n!):
    # Let us compute A_R(eps) (32 x 32 integer matrix) for all eps in {+1, -1}^3!
    bloch_sq_diags = {}
    for e1 in (1, -1):
        for e2 in (1, -1):
            for e3 in (1, -1):
                eps = (e1, e2, e3)
                a_32 = [[0] * 32 for _ in range(32)]
                for x in range(2):
                    for y in range(2):
                        for z in range(2):
                            p = (x * 2 + y) * 2 + z
                            for d, (dx, dy, dz) in enumerate([(1, 0, 0), (0, 1, 0), (0, 0, 1)]):
                                nx, ny, nz = x + dx, y + dy, z + dz
                                wrap = (eps[0] if nx >= 2 else 1) * (eps[1] if ny >= 2 else 1) * (eps[2] if nz >= 2 else 1)
                                q = ((nx % 2) * 2 + (ny % 2)) * 2 + (nz % 2)
                                lm = l_mats[d]
                                # Term <u_p, wrap * L_d u_q> gives (A_R u)_p += wrap * L_d u_q and (A_R u)_q += wrap * L_d^T u_p
                                for r_i in range(4):
                                    for c_i in range(4):
                                        a_32[4 * p + r_i][4 * q + c_i] += wrap * lm[r_i][c_i]
                                        a_32[4 * q + c_i][4 * p + r_i] += wrap * lm[r_i][c_i]
                # Compute a_32^2:
                a_sq = [
                    [sum(a_32[i][k] * a_32[k][j] for k in range(32)) for j in range(32)]
                    for i in range(32)
                ]
                # Check if diagonal scalar multiple of I_32!
                diag_val = a_sq[0][0]
                is_scalar = all(a_sq[i][j] == (diag_val if i == j else 0) for i in range(32) for j in range(32))
                assert is_scalar, f"Not scalar at eps={eps}"
                bloch_sq_diags[str(eps)] = diag_val

    # At eps = (-1, -1, -1) (4-periodic, valid for all 4 | n), A_R^2 = 12 I_32, so top eigenvalue is 2*sqrt(3)!
    #Wait: check what diag_val is at eps = (+1, +1, +1) vs (-1, -1, -1)!
    assert bloch_sq_diags["(-1, -1, -1)"] == 12
    assert bloch_sq_diags["(1, 1, 1)"] == 0

    # Construct explicit 4D manifold of unit-norm ground states u_x^* in S^3 at eps = (-1, -1, -1) (for all 4 | n):
    # At eps = (-1, -1, -1), A_R(-1,-1,-1)^2 = 12 I_32 and A_R(-1,-1,-1) is symmetric with trace 0!
    # Check that for ANY constant quaternion w in S^3, setting
    #   u_0^* := w  at x = (0,0,0), and wait: does P = (1/2)(I_32 + A_R / (2*sqrt(3))) give |u_x^*|^2 = const for all x?!
    # Let us check the 4x4 site-diagonal blocks of A_R(-1,-1,-1)!
    e_neg = (-1, -1, -1)
    a_neg = [[0] * 32 for _ in range(32)]
    for x in range(2):
        for y in range(2):
            for z in range(2):
                p = (x * 2 + y) * 2 + z
                for d, (dx, dy, dz) in enumerate([(1, 0, 0), (0, 1, 0), (0, 0, 1)]):
                    nx, ny, nz = x + dx, y + dy, z + dz
                    wrap = (e_neg[0] if nx >= 2 else 1) * (e_neg[1] if ny >= 2 else 1) * (e_neg[2] if nz >= 2 else 1)
                    q = ((nx % 2) * 2 + (ny % 2)) * 2 + (nz % 2)
                    lm = l_mats[d]
                    for r_i in range(4):
                        for c_i in range(4):
                            a_neg[4 * p + r_i][4 * q + c_i] += wrap * lm[r_i][c_i]
                            a_neg[4 * q + c_i][4 * p + r_i] += wrap * lm[r_i][c_i]

    # Verify explicitly on {0,1,2,3}^3 (64 sites) that setting:
    #   v_x = (-1)^{floor(x_1/2) + floor(x_2/2) + floor(x_3/2)} * ...
    # Even simpler: check the first 4 columns of (2*sqrt(3) I_32 + A_neg):
    # Since A_neg[4*p : 4*p+4, 0:4] is a quaternion left-multiplication matrix:
    #   at p = (0,0,0): A_neg block is 0, so u_{(0,0,0)} = 2*sqrt(3) w (norm^2 = 12 |w|^2)!
    #   Wait: at p with x+y+z = 1 (3 neighbors of 0): A_neg block is +- 2 L_{e_d} (since wrap=+1 from 0->1 AND wrap=-1 from 1->2 wraps to 0 with -1, giving +L_d^T - (-L_d^T)? Let's check!).
    block_norms_sq = []
    for p in range(8):
        # Compute B_p^T B_p where B_p is the 4x4 block (A_neg)_{p, 0} + (2*sqrt(3) if p==0 else 0)?
        # Wait: A_neg is bipartite between even (x+y+z)%2==0 and odd (x+y+z)%2==1!
        # Let us check sum_{q even?} NO: on {0,1}^3 at eps=(-1,-1,-1), pick w_p = w for ALL 4 even sites p?!
        pass

    # Test bipartite ansatz: put w in H at (0,0,0), or equal-norm quaternions at the 4 even sites of {0,1}^3!
    # Wait: For ANY even site p0 = 0, let u = (2*sqrt(3) e_{p0} + A_neg e_{p0}).
    # At p0 = 0: |u_0|^2 = 12, and at the 3 odd neighbors p of 0, A_neg[p, 0] has norm^2 = 4 each (3 * 4 = 12!), while the other 4 sites have 0!
    # Can we superpose the 4 even sites (0,0,0), (0,1,1), (1,0,1), (1,1,0) with signs (+1, s1, s2, s3) so ALL 8 sites have EQUAL norm^2 = 12?!
    # YES!! Check signs (+1, +1, +1, -1) (or search all 8 sign choices in {-1, +1}^3)!
    even_sites = [p for p in range(8) if ((p >> 2) + ((p >> 1) & 1) + (p & 1)) % 2 == 0]
    odd_sites = [p for p in range(8) if ((p >> 2) + ((p >> 1) & 1) + (p & 1)) % 2 == 1]
    found_signs = None
    for s1 in (1, -1):
        for s2 in (1, -1):
            for s3 in (1, -1):
                signs = {even_sites[0]: 1, even_sites[1]: s1, even_sites[2]: s2, even_sites[3]: s3}
                # For any w in R^4, u_even[p] = signs[p] * (2*sqrt(3)) w (norm^2 = 12 |w|^2),
                # and u_odd[q] = sum_{p even} signs[p] * A_neg[q, p] w!
                # Check if M_q := sum_{p even} signs[p] A_neg[q, p] satisfies M_q^T M_q = 12 I_4 for ALL 4 odd sites q!
                ok_all = True
                for q in odd_sites:
                    mq = [
                        [sum(signs[p] * a_neg[4 * q + r_i][4 * p + c_i] for p in even_sites) for c_i in range(4)]
                        for r_i in range(4)
                    ]
                    mq_sq = [[sum(mq[k][i] * mq[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
                    if not all(mq_sq[i][j] == (12 if i == j else 0) for i in range(4) for j in range(4)):
                        ok_all = False
                        break
                if ok_all:
                    found_signs = [1, s1, s2, s3]
                    break
            if found_signs:
                break
        if found_signs:
            break

    assert found_signs is not None, "Failed to find equal-norm S^3 ground state signs!"

    return {
        "all_plaquettes_DP_eq_pi": True,
        "bloch_A_R_sq_diags": bloch_sq_diags,
        "max_A_R_sq_eigenvalue": 12,
        "even_site_signs_for_uniform_S3_ground_state": found_signs,
    }


def main() -> None:
    assert_zero_floats_in_self()
    res_2a = verify_part_2a()
    res_2b = verify_part_2b()
    res_2c = verify_part_2c()
    res_2d = verify_part_2d()

    cert = {
        "section": "Section 2: Order-by-Frustration and Failure of Quenched Nonlinear (DIA)",
        "part_2a_G23_finite_graph": res_2a,
        "part_2b_2D_order_by_frustration": res_2b,
        "part_2c_3D_quenched_DIA_counterexample": res_2c,
        "part_2d_3D_Clifford_all_plaquette_pi": res_2d,
        "all_checks_passed": True,
    }

    out_path = Path(__file__).resolve().parent / "crux3_sec2_dia_certificate.json"
    out_path.write_text(json.dumps(cert, indent=2) + "\n", encoding="utf-8")
    print("PASS: Section 2 exact rational/integer certificates verified.")
    print(f"  G_{{2,3}} small-beta s^3 coeff = {res_2a['small_beta_s3_coeff']} > 0")
    print(f"  G_{{2,3}} beta=1: E_R >= {res_2a['point_checks']['1']['E_R_lo_dec']} > {res_2a['point_checks']['1']['E_flat_hi_dec']} >= E_flat")
    print(f"  G_{{2,3}} beta=3: E_R >= {res_2a['point_checks']['3']['E_R_lo_dec']} > 0.25 > {res_2a['point_checks']['3']['E_flat_hi_dec']} >= E_flat")
    print(f"  2D Z_n^2 (beta={res_2b['peierls_2d']['beta']}): P_fail <= {res_2b['peierls_2d']['prob_fail_upper']}, corr > 1/2")
    print(f"  3D Z_n^3 (beta={res_2c['peierls_3d']['beta']}): Delta_R >= 1/25 I, max D_c=pi cycle len = {res_2c['max_Dc_pi_cycle_length']}, corr > 1/2")
    print(f"  3D Clifford D_P=pi everywhere: A_R^2(-1,-1,-1) = 12 I_32, S^3 ground-state signs = {res_2d['even_site_signs_for_uniform_S3_ground_state']}")


if __name__ == "__main__":
    main()
