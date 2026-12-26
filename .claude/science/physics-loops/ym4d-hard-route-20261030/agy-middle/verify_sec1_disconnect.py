#!/usr/bin/env python3
"""
Exact rational verification for Section 1 of library/gap-middle-agy.md:
  1. Theorem 1.2 Part 2: Exact Peter-Weyl / Bessel interval certification of
     non-log-linearity on the open 2x2 four-plaquette cell:
     - strictly positive spin-1 (adjoint) Chebyshev coefficient u_1(beta, a) > 0, and
     - strictly negative log-curvature d^2/dc^2 log w_eff(c)|_{c=0} < 0
       (effective negative adjoint curvature at c = 0)
     for one exact-marginal SU(2) straight-pin block step across all 8 benchmark pairs
     (beta, a) in {(1/2,1/2), (1,1), (2,2), (11/5,11/5), (4,4), (8,8), (2,1/2), (4,1)}.

Run: python3 -I -B agy-middle/verify_sec1_disconnect.py
"""

import json
from fractions import Fraction as Fr
from math import factorial
from pathlib import Path


def r_dn(x: Fr, D: int = 10**18) -> Fr:
    return Fr((x.numerator * D) // x.denominator, D)


def r_up(x: Fr, D: int = 10**18) -> Fr:
    return Fr(-((-x.numerator * D) // x.denominator), D)


def bessel_I_iv(n: int, x: Fr, M_terms: int = 45) -> tuple[Fr, Fr]:
    """
    Rigorous rational interval [lo, hi] for modified Bessel I_n(x), x >= 0, n >= 0.
    I_n(x) = sum_{m >= 0} (x/2)^{n + 2m} / (m! (m + n)!).
    For M >= 1 with (x/2)^2 / ((M)(M+n)) < 1/2, tail <= term_M * 2.
    """
    x = Fr(x)
    assert x >= 0 and n >= 0
    if x == 0:
        return (Fr(1), Fr(1)) if n == 0 else (Fr(0), Fr(0))
    half_x = x / 2
    hx2 = half_x * half_x
    while hx2 >= Fr(1, 2) * M_terms * (M_terms + n):
        M_terms += 10
    s = Fr(0)
    term = (half_x ** n) / factorial(n)
    for m in range(M_terms):
        s += term
        term = term * hx2 / ((m + 1) * (m + 1 + n))
    # Geometric ratio r = hx2 / ((M_terms + 1)(M_terms + 1 + n)) < 1/2 => sum_{m >= M} <= 2 * term
    ratio = hx2 / (M_terms * (M_terms + n))
    assert ratio < Fr(1, 2)
    rem = term / (1 - ratio)
    return (r_dn(s), r_up(s + rem))


def iv_add(a: tuple[Fr, Fr], b: tuple[Fr, Fr]) -> tuple[Fr, Fr]:
    return (a[0] + b[0], a[1] + b[1])


def iv_sub(a: tuple[Fr, Fr], b: tuple[Fr, Fr]) -> tuple[Fr, Fr]:
    return (a[0] - b[1], a[1] - b[0])


def iv_mul(a: tuple[Fr, Fr], b: tuple[Fr, Fr]) -> tuple[Fr, Fr]:
    ps = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return (r_dn(min(ps)), r_up(max(ps)))


def iv_div_pos(a: tuple[Fr, Fr], b: tuple[Fr, Fr]) -> tuple[Fr, Fr]:
    assert b[0] > 0
    lo = a[0] / b[1] if a[0] >= 0 else a[0] / b[0]
    hi = a[1] / b[0] if a[1] >= 0 else a[1] / b[1]
    return (r_dn(lo), r_up(hi))


def iv_pow_nonneg(a: tuple[Fr, Fr], p: int) -> tuple[Fr, Fr]:
    assert a[0] >= 0
    return (r_dn(a[0] ** p), r_up(a[1] ** p))


def certify_open_cell_non_loglinearity(beta: Fr, a_stiff: Fr, J_cut: int = 24) -> dict:
    """
    Certifies d^2/dc^2 log w_eff(c)|_{c=0} != 0 (in fact strictly < 0) for
      w_eff(c) / c_0(beta)^4 = 1 + sum_{k >= 2} k * u_{(k-1)/2} * U_{k-1}(c),
    where k = 2j + 1 >= 2, u_j = (I_{2j+1}(beta)/I_1(beta))^4 * (I_{2j+1}(a)/I_1(a))^4,
    and U_m(c) is Chebyshev of second kind:
      U_m(0)    = (-1)^{m/2} if m even else 0,
      U_m'(0)   = (-1)^{(m-1)/2} * (m + 1) if m odd else 0,
      U_m''(0)  = (-1)^{m/2 - 1} * m * (m + 2) if m >= 2 even else 0.
    Wait: let us verify U_m'(0) and U_m''(0) explicitly via the exact recurrence
      U_0(c) = 1, U_1(c) = 2c, U_m(c) = 2c U_{m-1}(c) - U_{m-2}(c)!
    """
    beta, a_stiff = Fr(beta), Fr(a_stiff)
    I1_b = bessel_I_iv(1, beta)
    I1_a = bessel_I_iv(1, a_stiff)

    # Exact Chebyshev derivatives at c = 0 by recurrence:
    U0 = [Fr(1), Fr(0)]
    U1 = [Fr(0), Fr(2)]
    U2 = [Fr(0), Fr(0)]
    for m in range(2, J_cut + 2):
        # U_m(c) = 2c U_{m-1}(c) - U_{m-2}(c)
        # U_m(0) = -U_{m-2}(0)
        # U_m'(0) = 2 U_{m-1}(0) - U_{m-2}'(0)
        # U_m''(0) = 4 U_{m-1}'(0) - U_{m-2}''(0)
        U0.append(-U0[m - 2])
        U1.append(2 * U0[m - 1] - U1[m - 2])
        U2.append(4 * U1[m - 1] - U2[m - 2])

    # Verify first few Chebyshev values at c = 0:
    # m=1 (j=1/2): U_1(c) = 2c -> U0=0, U1=2, U2=0
    # m=2 (j=1):   U_2(c) = 4c^2 - 1 -> U0=-1, U1=0, U2=8
    # m=3 (j=3/2): U_3(c) = 8c^3 - 4c -> U0=0, U1=-4, U2=0
    # m=4 (j=2):   U_4(c) = 16c^4 - 12c^2 + 1 -> U0=1, U1=0, U2=-24
    assert (U0[1], U1[1], U2[1]) == (0, 2, 0)
    assert (U0[2], U1[2], U2[2]) == (-1, 0, 8)
    assert (U0[3], U1[3], U2[3]) == (0, -4, 0)
    assert (U0[4], U1[4], U2[4]) == (1, 0, -24)

    w0_iv = (Fr(1), Fr(1))
    w1_iv = (Fr(0), Fr(0))
    w2_iv = (Fr(0), Fr(0))

    u_ivs = {}
    for k in range(2, J_cut + 1):
        m = k - 1  # m = 2j
        rb = iv_div_pos(bessel_I_iv(k, beta), I1_b)
        ra = iv_div_pos(bessel_I_iv(k, a_stiff), I1_a)
        uk = iv_mul(iv_pow_nonneg(rb, 4), iv_pow_nonneg(ra, 4))
        u_ivs[k] = uk
        coeff = (k * uk[0], k * uk[1])
        if U0[m] != 0:
            term0 = (coeff[0] * U0[m], coeff[1] * U0[m]) if U0[m] > 0 else (coeff[1] * U0[m], coeff[0] * U0[m])
            w0_iv = iv_add(w0_iv, term0)
        if U1[m] != 0:
            term1 = (coeff[0] * U1[m], coeff[1] * U1[m]) if U1[m] > 0 else (coeff[1] * U1[m], coeff[0] * U1[m])
            w1_iv = iv_add(w1_iv, term1)
        if U2[m] != 0:
            term2 = (coeff[0] * U2[m], coeff[1] * U2[m]) if U2[m] > 0 else (coeff[1] * U2[m], coeff[0] * U2[m])
            w2_iv = iv_add(w2_iv, term2)

    # Tail bound for k > J_cut:
    # Since I_{k+1}(x)/I_k(x) <= x / (2k + 2), for k >= J_cut:
    q_b = r_up(beta / (2 * J_cut))
    q_a = r_up(a_stiff / (2 * J_cut))
    q4 = r_up((q_b ** 4) * (q_a ** 4))
    assert q4 < Fr(1, 16), f"Tail ratio too large: {float(q4)}"
    u_last_hi = u_ivs[J_cut][1]
    # For k = J_cut + r (r >= 1): u_k <= u_{J_cut} * q4^r,
    # |U_{k-1}(0)| <= 1, |U_{k-1}'(0)| <= k, |U_{k-1}''(0)| <= k^2 (since |U_m''(0)| <= (m+1)^2? Wait:
    # check exact |U_m''(0)|: for even m = 2r, U_{2r}(\cos\theta) = \sin((2r+1)\theta)/\sin\theta.
    # At c = 0 (\theta = \pi/2): d/dc = -d/d\theta, d^2/dc^2 = d^2/d\theta^2 at \theta = \pi/2!
    # For m = 2r: g(\theta) = \sin((2r+1)\theta)/\sin\theta. At \theta = \pi/2, \sin\theta = 1, \cos\theta = 0,
    # (1/\sin\theta)' = 0, (1/\sin\theta)'' = 1, and \sin((2r+1)\pi/2) = (-1)^r,
    # g''(\pi/2) = (-1)^r (-(2r+1)^2 + 1) = (-1)^{r-1} * 4r(r+1) = (-1)^{m/2 - 1} * m(m+2) < k^2!
    for m_chk in range(2, J_cut + 1):
        assert abs(U0[m_chk]) <= 1
        assert abs(U1[m_chk]) <= m_chk + 1
        assert abs(U2[m_chk]) <= m_chk * (m_chk + 2)

    # Bound sum_{r >= 1} (J + r)^p q4^r using J + r <= J * (1 + r) and sum_{r>=1} r^p q4^r exact:
    # Simpler: sum_{r=1}^{40} explicitly + geometric tail for r > 40 where (J+r)^3 (2*q4)^r -> 0:
    rem0 = Fr(0)
    rem1 = Fr(0)
    rem2 = Fr(0)
    for r in range(1, 30):
        k = J_cut + r
        uk_hi = u_last_hi * (q4 ** r)
        rem0 += k * uk_hi
        rem1 += k * k * uk_hi
        rem2 += k * (k * k - 1) * uk_hi
    # For r >= 30, (k / (k-1))^3 <= (55/54)^3 < 2 and 2 * q4 < 1/8:
    assert 2 * q4 < Fr(1, 4)
    k30 = J_cut + 30
    tail30 = u_last_hi * (q4 ** 30) / (1 - 2 * q4)
    rem0 = r_up(rem0 + k30 * tail30)
    rem1 = r_up(rem1 + (k30 ** 2) * tail30)
    rem2 = r_up(rem2 + (k30 ** 3) * tail30)

    w0_iv = (w0_iv[0] - rem0, w0_iv[1] + rem0)
    w1_iv = (w1_iv[0] - rem1, w1_iv[1] + rem1)
    w2_iv = (w2_iv[0] - rem2, w2_iv[1] + rem2)

    assert u_ivs[2][0] > 0 and u_ivs[3][0] > 0, "Expected strictly positive spin-1/2 and spin-1 coefficients!"
    assert w0_iv[0] > 0, f"w0 not certified positive: {[float(w0_iv[0]), float(w0_iv[1])]}"
    num_iv = iv_sub(iv_mul(w2_iv, w0_iv), iv_mul(w1_iv, w1_iv))
    d2_log_iv = iv_div_pos(num_iv, iv_pow_nonneg(w0_iv, 2))
    assert d2_log_iv[1] < 0, f"d2_log not strictly negative: {[float(d2_log_iv[0]), float(d2_log_iv[1])]}"
    return {
        "beta": f"{beta.numerator}/{beta.denominator}",
        "a": f"{a_stiff.numerator}/{a_stiff.denominator}",
        "u_half_iv": [float(u_ivs[2][0]), float(u_ivs[2][1])],
        "u_one_iv": [float(u_ivs[3][0]), float(u_ivs[3][1])],
        "d2_log_w_at_0_hi_exact": f"{d2_log_iv[1].numerator}/{d2_log_iv[1].denominator}",
        "d2_log_w_at_0_iv_float": [float(d2_log_iv[0]), float(d2_log_iv[1])],
        "effective_beta_A_at_0_iv_float": [float(Fr(3, 8) * d2_log_iv[0]), float(Fr(3, 8) * d2_log_iv[1])],
    }


def main():
    benchmarks = []
    for b, a in [
        (Fr(1, 2), Fr(1, 2)),
        (Fr(1, 1), Fr(1, 1)),
        (Fr(2, 1), Fr(2, 1)),
        (Fr(11, 5), Fr(11, 5)),
        (Fr(4, 1), Fr(4, 1)),
        (Fr(8, 1), Fr(8, 1)),
        (Fr(2, 1), Fr(1, 2)),
        (Fr(4, 1), Fr(1, 1)),
    ]:
        res = certify_open_cell_non_loglinearity(b, a, J_cut=28)
        benchmarks.append(res)
        print(
            f"(beta={res['beta']}, a={res['a']}): d^2/dc^2 log w_eff(0) in "
            f"[{res['d2_log_w_at_0_iv_float'][0]:.6e}, {res['d2_log_w_at_0_iv_float'][1]:.6e}] < 0"
        )

    out_dir = Path(__file__).resolve().parent
    with open(out_dir / "sec1_disconnect_certificates.json", "w") as f:
        json.dump({"open_cell_non_loglinearity": benchmarks}, f, indent=2)
    print("Section 1 exact rational checks PASSED.")


if __name__ == "__main__":
    main()
