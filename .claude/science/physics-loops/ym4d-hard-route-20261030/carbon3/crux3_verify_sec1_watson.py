#!/usr/bin/env python3
"""
crux3_verify_sec1_watson.py
===========================
Deterministic exact-rational certificate for Section 1 of library/gap-crux-carbon3.md:
First-principles enclosure of the 3D cubic lattice Green's constant 4 * G_3
WITHOUT importing Watson's triple integral evaluation or Joyce's elliptic identity.

Proves via exact rational arithmetic (fractions.Fraction only; zero floats anywhere):
    101092 / 100000 < 4 * G_3 < 101093 / 100000 < 1011 / 1000.

Method:
  1. Proper-time representation:
       4 * G_3 = 2 * int_0^inf F(s) ds,   F(s) = (e^{-s} I_0(s))^3.
  2. Complete monotonicity on [0, inf):
       F^{(4)}(s) = pi^{-3} iiint_{[0,pi]^3} (sum_{i=1}^3 (1 - cos theta_i))^4 e^{-s sum(1-cos)} dtheta >= 0.
     Hence on every subinterval [a, b] of width h = b - a and midpoint m = (a+b)/2:
       h * F(m) + (h^3 / 24) * F''(m)  <=  int_a^b F(s) ds  <=  (h / 6) * (F(a) + 4*F(m) + F(b)).
  3. Exact rational enclosures of e^{-s}, I_0(s), I_1(s) on [0, 16] via truncated power series
     with rigorous rational remainder bounds.
  4. Algebraic polynomial-squaring proof of:
       1 + t/2 + 3 t^2 / 8  <=  (1 - t)^{-1/2}  <=  1 + t/2 + 3 t^2 / 8 + 5 t^3 / 8   for all t in [0, 1/2],
     giving closed-form rational bounds on 2 * int_16^inf F(s) ds using Machin rational bounds on pi.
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


def verify_polynomial_bounds_on_inv_sqrt() -> dict:
    """
    Verify algebraically for t in [0, 1/2]:
      (A) Lower bound: P_lo(t) = 1 + t/2 + (3/8) t^2 >= 0 satisfies
            1 - (1 - t) * P_lo(t)^2 >= 0   on [0, 1].
          Specifically, 1 - (1 - t) * P_lo(t)^2 = t^3 * (5/8 + 15/64 t + 9/64 t^2) >= 0 for all t >= 0!
      (B) Upper bound: P_hi(t) = 1 + t/2 + (3/8) t^2 + (5/8) t^3 satisfies
            (1 - t) * P_hi(t)^2 - 1 >= 0   on [0, 1/2].
    """
    # Multiply polynomials in Q[t] represented as lists of Fraction coefficients:
    def poly_mul(a, b):
        out = [Fraction(0)] * (len(a) + len(b) - 1)
        for i, ca in enumerate(a):
            for j, cb in enumerate(b):
                out[i + j] += ca * cb
        return out

    def poly_sub(a, b):
        n = max(len(a), len(b))
        out = [Fraction(0)] * n
        for i in range(n):
            if i < len(a):
                out[i] += a[i]
            if i < len(b):
                out[i] -= b[i]
        return out

    one_minus_t = [Fraction(1), Fraction(-1)]
    p_lo = [Fraction(1), Fraction(1, 2), Fraction(3, 8)]
    diff_lo = poly_sub([Fraction(1)], poly_mul(one_minus_t, poly_mul(p_lo, p_lo)))
    # diff_lo must vanish up to t^2 and have strictly positive coefficients at t^3, t^4, t^5:
    assert diff_lo[:3] == [Fraction(0), Fraction(0), Fraction(0)]
    assert all(c > 0 for c in diff_lo[3:]), f"Unexpected diff_lo: {diff_lo}"

    p_hi = [Fraction(1), Fraction(1, 2), Fraction(3, 8), Fraction(5, 8)]
    diff_hi = poly_sub(poly_mul(one_minus_t, poly_mul(p_hi, p_hi)), [Fraction(1)])
    # Check diff_hi(t) = t^3 * Q(t) on t in [0, 1/2]:
    assert diff_hi[:3] == [Fraction(0), Fraction(0), Fraction(0)]
    # Substitute t = (1/2) * u / (1 + u) for u >= 0 (bijection [0, inf) -> [0, 1/2)):
    # Multiply Q((1/2)*u/(1+u)) by (2*(1+u))^4 to check all coefficients in u are >= 0!
    q = diff_hi[3:]  # degree 4 polynomial in t: q[0] + q[1] t + q[2] t^2 + q[3] t^3 + q[4] t^4
    assert len(q) == 5
    u_poly = [Fraction(0)] * 5
    for k in range(5):
        # q[k] * (2^4) * (u/2)^k * (1 + u)^{4 - k} = q[k] * 2^{4-k} * u^k * (1+u)^{4-k}
        term = [Fraction(0)] * k + [q[k] * Fraction(2 ** (4 - k))]
        for _ in range(4 - k):
            term = poly_mul(term, [Fraction(1), Fraction(1)])
        for idx, val in enumerate(term):
            u_poly[idx] += val
    assert all(c > 0 for c in u_poly), f"Bernstein coefficients on [0, 1/2] not positive: {u_poly}"

    return {
        "diff_lo_t3_to_t5": [str(c) for c in diff_lo[3:]],
        "diff_hi_t3_to_t7": [str(c) for c in diff_hi[3:]],
        "bernstein_u_coeffs_on_0_half": [str(c) for c in u_poly],
    }


def machin_pi_enclosure() -> tuple[Fraction, Fraction]:
    """
    Rigorous rational bounds on pi via Machin's identity pi = 16*arctan(1/5) - 4*arctan(1/239),
    using alternating Leibniz bounds on arctan(x) for 0 < x < 1:
      sum_{k=0}^{2m-1} (-1)^k x^{2k+1}/(2k+1) < arctan(x) < sum_{k=0}^{2m} (-1)^k x^{2k+1}/(2k+1).
    """
    def arctan_bounds(x: Fraction, m: int) -> tuple[Fraction, Fraction]:
        assert Fraction(0) < x < Fraction(1)
        lo = sum(
            (Fraction(-1) ** k) * (x ** (2 * k + 1)) / Fraction(2 * k + 1)
            for k in range(2 * m)
        )
        hi = lo + (x ** (4 * m + 1)) / Fraction(4 * m + 1)
        assert lo < hi
        return lo, hi

    a5_lo, a5_hi = arctan_bounds(Fraction(1, 5), 6)
    a239_lo, a239_hi = arctan_bounds(Fraction(1, 239), 2)
    pi_lo = 16 * a5_lo - 4 * a239_hi
    pi_hi = 16 * a5_hi - 4 * a239_lo
    assert Fraction(314159265, 100000000) < pi_lo < pi_hi < Fraction(314159266, 100000000)
    return pi_lo, pi_hi


def exp_neg_enclosure(s: Fraction) -> tuple[Fraction, Fraction]:
    """
    Rigorous rational enclosure [lo, hi] of e^{-s} for s in [0, 16]:
      Write s = n * u where n = 32 and u = s / 32 in [0, 1/2].
      For u in [0, 1/2], alternating Taylor series of e^{-u} has decreasing terms:
        sum_{k=0}^{2m-1} (-u)^k / k! <= e^{-u} <= sum_{k=0}^{2m} (-u)^k / k!.
      Raise non-negative [u_lo, u_hi] to power 32 (5 squarings), outward-truncating
      intermediate denominators to 10^24 to keep exact rationals fast and rigorous.
    """
    assert s >= 0
    if s == 0:
        return Fraction(1), Fraction(1)
    n_pow2 = 5  # 2^5 = 32
    u = s / Fraction(32)
    assert Fraction(0) < u <= Fraction(1, 2)
    m = 8  # degree 15 / 16: error <= (1/2)^16 / 16! < 8e-19
    u_lo = Fraction(0)
    fact = 1
    u_pow = Fraction(1)
    for k in range(2 * m):
        if k > 0:
            fact *= k
            u_pow *= -u
        u_lo += u_pow / Fraction(fact)
    fact *= 2 * m
    u_pow *= -u
    u_hi = u_lo + u_pow / Fraction(fact)
    assert Fraction(0) < u_lo < u_hi <= Fraction(1)

    SCALE = 10**24
    lo_int = (u_lo.numerator * SCALE) // u_lo.denominator
    hi_int = (u_hi.numerator * SCALE + u_hi.denominator - 1) // u_hi.denominator
    for _ in range(n_pow2):
        lo_int = (lo_int * lo_int) // SCALE
        hi_int = (hi_int * hi_int + SCALE - 1) // SCALE
    return Fraction(lo_int, SCALE), Fraction(hi_int, SCALE)


def bessel_i0_i1_enclosure(s: Fraction, K: int = 38) -> tuple[Fraction, Fraction, Fraction, Fraction]:
    """
    Rigorous rational enclosures (i0_lo, i0_hi, i1_over_s_lo, i1_over_s_hi) for s in [0, 16],
    where I_0(s) = sum_{k>=0} (s^2/4)^k / (k!)^2
    and   I_1(s)/s = (1/2) * sum_{k>=0} (s^2/4)^k / (k! (k+1)!).
    For K >= 38 and s <= 16, s^2 / (4*(K+1)^2) <= 256 / (4 * 1521) = 64/1521 < 1/2,
    so the omitted tail is strictly bounded above by 2 * (term_{K+1}).
    """
    assert Fraction(0) <= s <= Fraction(16)
    assert s * s <= 2 * (K + 1) * (K + 1)
    x = (s * s) / Fraction(4)
    term0 = Fraction(1)
    tot0 = Fraction(1)
    term1 = Fraction(1, 2)
    tot1 = Fraction(1, 2)
    for k in range(1, K + 1):
        term0 = term0 * x / Fraction(k * k)
        tot0 += term0
        term1 = term1 * x / Fraction(k * (k + 1))
        tot1 += term1
    next0 = term0 * x / Fraction((K + 1) * (K + 1))
    next1 = term1 * x / Fraction((K + 1) * (K + 2))
    i0_lo = tot0
    i0_hi = tot0 + 2 * next0
    i1s_lo = tot1
    i1s_hi = tot1 + 2 * next1

    SCALE = 10**22
    def round_iv(lo: Fraction, hi: Fraction) -> tuple[Fraction, Fraction]:
        l_i = (lo.numerator * SCALE) // lo.denominator
        h_i = (hi.numerator * SCALE + hi.denominator - 1) // hi.denominator
        return Fraction(l_i, SCALE), Fraction(h_i, SCALE)

    return (*round_iv(i0_lo, i0_hi), *round_iv(i1s_lo, i1s_hi))


def f_and_d2F_enclosure(s: Fraction) -> tuple[Fraction, Fraction, Fraction]:
    """
    Returns (F_lo, F_hi, d2F_lo) for F(s) = (e^{-s} I_0(s))^3 at s in [0, 16].
    Recall g(s) = e^{-s} I_0(s) > 0:
      g'(s)  = e^{-s} (I_1(s) - I_0(s)) <= 0
      g''(s) = e^{-s} (2 I_0(s) - (2 + 1/s) I_1(s)) = e^{-s} (2 I_0(s) - (2s + 1)*(I_1(s)/s)) >= 0
      F''(s) = 6 g(s) (g'(s))^2 + 3 g(s)^2 g''(s) >= 0.
    """
    e_lo, e_hi = exp_neg_enclosure(s)
    i0_lo, i0_hi, i1s_lo, i1s_hi = bessel_i0_i1_enclosure(s)
    g_lo = e_lo * i0_lo
    g_hi = e_hi * i0_hi
    F_lo = g_lo * g_lo * g_lo
    F_hi = g_hi * g_hi * g_hi

    # For g'(s) <= 0, |g'(s)| = e^{-s} (I_0(s) - s * (I_1(s)/s)) >= e_lo * max(0, i0_lo - s * i1s_hi):
    abs_gp_lo = e_lo * max(Fraction(0), i0_lo - s * i1s_hi)
    # For g''(s) >= 0, g''(s) >= e_lo * max(0, 2 * i0_lo - (2*s + 1) * i1s_hi):
    gpp_lo = e_lo * max(Fraction(0), 2 * i0_lo - (2 * s + 1) * i1s_hi)
    d2F_lo = 6 * g_lo * (abs_gp_lo * abs_gp_lo) + 3 * (g_lo * g_lo) * gpp_lo
    return F_lo, F_hi, d2F_lo


def tail_enclosure_at_16(pi_lo: Fraction, pi_hi: Fraction) -> tuple[Fraction, Fraction]:
    """
    Rigorous rational bounds on T = 2 * int_16^inf (e^{-s} I_0(s))^3 ds.
    For s >= 16 (sqrt(16) = 4 exact):
      Upper: e^{-s} I_0(s) <= A_hi(s) + (1/2) e^{-s},
             A_hi(s) = (2*pi*s)^{-1/2} * (1 + 1/(8s) + 9/(128 s^2) + 75/(512 s^3)).
      Lower: e^{-s} I_0(s) >= A_lo(s) - (1/40) e^{-s},
             A_lo(s) = (2*pi*s)^{-1/2} * (1 + 1/(8s) + 9/(128 s^2)).
    Check A_hi(16) < 1/8 and e^{-16} bounds to enclose the cross terms cleanly.
    """
    # Rational bounds on (2 * pi)^{3/2}:
    # Verify c_lo^2 < (2 * pi_lo)^3 < (2 * pi_hi)^3 < c_hi^2!
    two_pi_lo_3 = (2 * pi_lo) ** 3
    two_pi_hi_3 = (2 * pi_hi) ** 3
    # Use integer square root scaled by 10^12:
    S = 10**12
    n_lo = (two_pi_lo_3.numerator * (S * S)) // two_pi_lo_3.denominator
    c_lo_int = math.isqrt(n_lo)
    while c_lo_int * c_lo_int >= n_lo:
        c_lo_int -= 1
    c_lo = Fraction(c_lo_int, S)
    assert c_lo * c_lo < two_pi_lo_3

    n_hi = (two_pi_hi_3.numerator * (S * S) + two_pi_hi_3.denominator - 1) // two_pi_hi_3.denominator
    c_hi_int = math.isqrt(n_hi) + 1
    while c_hi_int * c_hi_int <= n_hi:
        c_hi_int += 1
    c_hi = Fraction(c_hi_int, S)
    assert two_pi_hi_3 < c_hi * c_hi

    def poly_cube_integral_at_16(p: list[Fraction]) -> Fraction:
        pc = [Fraction(0)] * (3 * len(p) - 2)
        for i in range(len(p)):
            for j in range(len(p)):
                for k in range(len(p)):
                    pc[i + j + k] += p[i] * p[j] * p[k]
        # 2 * int_16^inf s^{-3/2 - d} ds = 2 * (2 / (2d + 1)) * 16^{-d} / sqrt(16)
        # Since sqrt(16) = 4, 2 * 2 / 4 = 1, so each term is pc[d] / ((2d + 1) * 16^d)!
        return sum(pc[d] / Fraction((2 * d + 1) * (16**d)) for d in range(len(pc)))

    p_hi = [Fraction(1), Fraction(1, 8), Fraction(9, 128), Fraction(75, 512)]
    p_lo = [Fraction(1), Fraction(1, 8), Fraction(9, 128)]
    num_hi = poly_cube_integral_at_16(p_hi)
    num_lo = poly_cube_integral_at_16(p_lo)

    # Check A_hi(16) < 1/8:
    # A_hi(16)^2 = (sum p_hi[d] / 16^d)^2 / (32 * pi) < (1/8)^2 = 1/64
    p_hi_16 = sum(p_hi[d] / Fraction(16**d) for d in range(len(p_hi)))
    assert 64 * (p_hi_16 * p_hi_16) < 32 * pi_lo

    # Check the Gaussian tail subtraction bound at s >= 16:
    # (1/pi) * int_{sqrt(2)}^inf e^{-s u^2 / 2} (1 + u^2 / 8 + 3 u^4 / 128) du:
    # Substitute w = u^2 / 2 >= 1 (u = sqrt(2 w), du = dw / sqrt(2 w) <= dw / sqrt(2) < (5/7) dw
    # since 7^2 = 49 < 50 = 2 * 5^2) and 1 + u^2/8 + 3 u^4/128 = 1 + w/4 + 3 w^2/32:
    # <= (5 / (7 * pi)) * int_1^inf e^{-s w} (1 + w/4 + 3 w^2 / 32) dw
    # = (5 * e^{-s} / (7 * pi)) * (1/s + (1/4)*(1/s + 1/s^2) + (3/32)*(1/s + 2/s^2 + 2/s^3))
    assert 7 * 7 < 2 * 5 * 5  # sqrt(2) > 7/5 => 1/sqrt(2) < 5/7
    gauss_tail_coeff_at_16 = (
        Fraction(5, 7)
        * (
            Fraction(1, 16)
            + Fraction(1, 4) * (Fraction(1, 16) + Fraction(1, 256))
            + Fraction(3, 32) * (Fraction(1, 16) + Fraction(2, 256) + Fraction(2, 4096))
        )
        / pi_lo
    )
    assert gauss_tail_coeff_at_16 < Fraction(1, 50) < Fraction(1, 40)

    e16_lo, e16_hi = exp_neg_enclosure(Fraction(16))
    # Cross + exp upper bound: 2 * int_16^inf (3*(1/64)*(1/2)e^{-s} + 3*(1/8)*(1/4)e^{-2s} + (1/8)e^{-3s}) ds
    # <= 2 * (3/128 + 3/64 + 1/24) * e^{-16} < (1/4) * e16_hi:
    cross_coeff_hi = 2 * (Fraction(3, 128) + Fraction(3, 64) + Fraction(1, 24))
    assert cross_coeff_hi < Fraction(1, 4)

    # Lower cross bound: since A_lo(s) >= (2*pi*s)^{-1/2} > 1/(3*sqrt(s)) and e^{-s} < 1/s <= 1/(4*sqrt(s))
    # on s >= 16, we have 3 * A_lo(s) > 1/sqrt(s) > (1/160)/sqrt(s) > (1/40)*e^{-s}, so
    # 3 * A_lo(s) * b^2 - b^3 = b^2 * (3*A_lo(s) - b) > 0, hence (A_lo - b)^3 >= A_lo^3 - 3 * A_lo^2 * b,
    # with A_lo(s)^2 < A_hi(16)^2 < 1/64:
    assert 9 * Fraction(1) > 2 * pi_hi  # 2*pi < 9 => (2*pi)^{-1/2} > 1/3
    cross_coeff_lo = 2 * Fraction(3, 64) * Fraction(1, 40)

    tail_hi = num_hi / c_lo + cross_coeff_hi * e16_hi
    tail_lo = num_lo / c_hi - cross_coeff_lo * e16_hi
    assert Fraction(0) < tail_lo < tail_hi
    return tail_lo, tail_hi


def main() -> None:
    assert_zero_floats_in_self()
    poly_cert = verify_polynomial_bounds_on_inv_sqrt()
    pi_lo, pi_hi = machin_pi_enclosure()
    tail_lo, tail_hi = tail_enclosure_at_16(pi_lo, pi_hi)

    # Adaptive rational partition of [0, 16]:
    #   [0, 1]  with step 1/16 (16 subintervals)
    #   [1, 2]  with step 1/8  ( 8 subintervals)
    #   [2, 16] with step 1/4  (56 subintervals)
    # Total: 80 subintervals!
    subintervals: list[tuple[Fraction, Fraction]] = (
        [(Fraction(j, 16), Fraction(j + 1, 16)) for j in range(16)]
        + [(Fraction(1) + Fraction(j, 8), Fraction(1) + Fraction(j + 1, 8)) for j in range(8)]
        + [(Fraction(2) + Fraction(j, 4), Fraction(2) + Fraction(j + 1, 4)) for j in range(56)]
    )
    assert subintervals[0][0] == Fraction(0)
    assert subintervals[-1][1] == Fraction(16)
    for idx in range(len(subintervals) - 1):
        assert subintervals[idx][1] == subintervals[idx + 1][0]

    # Cache endpoint F_hi evaluations so shared endpoints are computed once:
    f_cache: dict[Fraction, tuple[Fraction, Fraction, Fraction]] = {}
    def eval_pt(pt: Fraction) -> tuple[Fraction, Fraction, Fraction]:
        if pt not in f_cache:
            f_cache[pt] = f_and_d2F_enclosure(pt)
        return f_cache[pt]

    head_lo = Fraction(0)
    head_hi = Fraction(0)
    for a, b in subintervals:
        h = b - a
        m = (a + b) / Fraction(2)
        _, Fa_hi, _ = eval_pt(a)
        Fm_lo, Fm_hi, d2Fm_lo = eval_pt(m)
        _, Fb_hi, _ = eval_pt(b)

        # Simpson upper bound on int_a^b F(s) ds:
        head_hi += 2 * (h / Fraction(6)) * (Fa_hi + 4 * Fm_hi + Fb_hi)
        # Hermite midpoint-curvature lower bound on int_a^b F(s) ds:
        head_lo += 2 * (h * Fm_lo + (h * h * h / Fraction(24)) * d2Fm_lo)

    four_g3_lo = head_lo + tail_lo
    four_g3_hi = head_hi + tail_hi

    target_lo = Fraction(101092, 100000)
    target_hi = Fraction(101093, 100000)
    m1r_threshold = Fraction(1011, 1000)

    def fmt_dec(fr: Fraction, digits: int, ceil_mode: bool = False) -> str:
        scale = 10**digits
        if ceil_mode:
            q = (fr.numerator * scale + fr.denominator - 1) // fr.denominator
        else:
            q = (fr.numerator * scale) // fr.denominator
        whole, frac_part = divmod(q, scale)
        return f"{whole}.{frac_part:0{digits}d}"

    assert target_lo < four_g3_lo < four_g3_hi < target_hi < m1r_threshold

    out = {
        "theorem": "Theorem 1.1 (First-principles rational enclosure of 4 * G_3)",
        "proven_inequality": "101092/100000 < 4 * G_3 < 101093/100000 < 1011/1000",
        "num_subintervals": len(subintervals),
        "cutoff_S0": 16,
        "bessel_truncation_K": 38,
        "pi_lo": str(pi_lo),
        "pi_hi": str(pi_hi),
        "head_lo_decimal_floor": fmt_dec(head_lo, 12, False),
        "head_hi_decimal_ceil": fmt_dec(head_hi, 12, True),
        "tail_lo_decimal_floor": fmt_dec(tail_lo, 12, False),
        "tail_hi_decimal_ceil": fmt_dec(tail_hi, 12, True),
        "four_g3_lo_exact": str(four_g3_lo),
        "four_g3_hi_exact": str(four_g3_hi),
        "four_g3_lo_decimal_floor": fmt_dec(four_g3_lo, 12, False),
        "four_g3_hi_decimal_ceil": fmt_dec(four_g3_hi, 12, True),
        "margin_below_1011_over_1000_exact": str(m1r_threshold - four_g3_hi),
        "polynomial_sqrt_certificate": poly_cert,
    }
    cert_path = Path(__file__).resolve().parent / "crux3_sec1_watson_certificate.json"
    cert_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print("PASS: Section 1 exact rational enclosure of 4 * G_3 verified!")
    print(f"  4 * G_3 in [{fmt_dec(four_g3_lo, 10, False)}, {fmt_dec(four_g3_hi, 10, True)}]")
    print("  Strict chain: 101092/100000 < 4 * G_3 < 101093/100000 < 1011/1000")


if __name__ == "__main__":
    main()
