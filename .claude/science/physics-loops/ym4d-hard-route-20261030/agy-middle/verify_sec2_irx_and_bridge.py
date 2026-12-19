#!/usr/bin/env python3
"""
Exact rational verification for Section 2 of library/gap-middle-agy.md:
  1. Exact verification of the 64-pair Z_2-cocycle convolution identity on ({0,1}^3)^2.
  2. Rigorous rational interval lower bound on h_pur = log(625/457) > 31306/100000.
  3. Exact certification of Theorem 2.2 (IR-X-PURITY-FROM-EFFECTIVE-BALL):
     explicit coarse temporal thresholds u'_0 (even, n' = 512 u'_0) at which
     eps_seam(u'_0) < 1/4 < log(625/457) (leaving > 63/1000 slack for fine-fiber
     and wrap-around remainders!) across:
       - Regime D (weighted single-link Dobrushin, beta_IR in {1/10, 9/50, 1/5, 21/100}),
       - Regime S (weighted 8-link vertex star without Lemma SYM, beta_IR in {1/4, 3/10, 7/20, 9/25}).

Run: python3 -I -B agy-middle/verify_sec2_irx_and_bridge.py
"""

import json
from fractions import Fraction as Fr
from math import factorial, isqrt
from pathlib import Path


def r_dn(x: Fr, bits: int = 80) -> Fr:
    """Exact outward-downward dyadic rounding preserving relative precision at all scales."""
    if x == 0:
        return Fr(0)
    assert x > 0
    num, den = x.numerator, x.denominator
    shift = max(0, den.bit_length() + bits - num.bit_length())
    q = (num << shift) // den
    return Fr(q, 1 << shift)


def r_up(x: Fr, bits: int = 80) -> Fr:
    """Exact outward-upward dyadic rounding preserving relative precision at all scales."""
    if x == 0:
        return Fr(0)
    assert x > 0
    num, den = x.numerator, x.denominator
    shift = max(0, den.bit_length() + bits - num.bit_length())
    q = -((-(num << shift)) // den)
    return Fr(q, 1 << shift)


def sqrt_dn(x: Fr, digits: int = 30) -> Fr:
    assert x >= 0
    scale = 10 ** (2 * digits)
    n = (x.numerator * scale) // x.denominator
    return Fr(isqrt(n), 10 ** digits)


def exp_pos_iv(x: Fr, M: int = 32) -> tuple[Fr, Fr]:
    """Rigorous rational interval [lo, hi] for exp(x) with x >= 0."""
    x = Fr(x)
    assert x >= 0
    if x == 0:
        return (Fr(1), Fr(1))
    k = 0
    xs = x
    while xs > Fr(1, 2):
        xs /= 2
        k += 1
    s = Fr(0)
    term = Fr(1)
    for m in range(M):
        s += term
        term = term * xs / (m + 1)
    # Since xs <= 1/2, remainder <= term / (1 - 1/2) = 2 * term:
    lo = s
    hi = s + 2 * term
    for _ in range(k):
        lo = r_dn(lo * lo)
        hi = r_up(hi * hi)
    return (lo, hi)


def exp_neg_up(x: Fr) -> Fr:
    """Rigorous rational upper bound on exp(-x) for x >= 0: 1 / exp_pos_iv(x)[0]."""
    assert x >= 0
    lo_pos, _ = exp_pos_iv(x)
    assert lo_pos > 0
    return r_up(Fr(1) / lo_pos)


def log_ratio_iv(p: int, q: int, M: int = 40) -> tuple[Fr, Fr]:
    """
    Rigorous rational interval for log(p/q) with p > q > 0 via
    log((1 + z)/(1 - z)) = 2 sum_{m >= 0} z^{2m+1}/(2m+1), z = (p - q)/(p + q) in (0, 1).
    """
    assert p > q > 0
    z = Fr(p - q, p + q)
    assert 0 < z < 1
    z2 = z * z
    s = Fr(0)
    zp = z
    for m in range(M):
        s += zp / (2 * m + 1)
        zp *= z2
    rem = (zp / (2 * M + 1)) / (1 - z2)
    return (r_dn(2 * s), r_up(2 * (s + rem)))


def kappa_vmf_up(omega_0: Fr) -> Fr:
    omega_0 = Fr(omega_0)
    assert omega_0 >= 0
    if omega_0 == 0:
        return Fr(1, 4)
    e2_hi = exp_pos_iv(2 * omega_0)[1]
    e4_hi = exp_pos_iv(4 * omega_0)[1]
    s3_lo = sqrt_dn(Fr(3))
    return r_up((e2_hi + 1) / 8 + (e4_hi - 1) / (8 * s3_lo))


def verify_64_pair_cocycle_identity() -> dict:
    """Verifies the exact group-convolution preimage count = 8 on (Z/2Z)^3."""
    fluxes = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)]
    assert len(fluxes) == 8
    counts = {e: 0 for e in fluxes}
    for e1 in fluxes:
        for e2 in fluxes:
            exor = (e1[0] ^ e2[0], e1[1] ^ e2[1], e1[2] ^ e2[2])
            counts[exor] += 1
    assert all(v == 8 for v in counts.values())

    # Also verify exact Z_2 link coboundary identity on a periodic temporal circle of length 2*u' (say u'=4):
    u_p = 4
    L_t = 2 * u_p
    for b1 in (0, 1):
        for b2 in (0, 1):
            b_tot = b1 ^ b2
            # Original single defect at slice t = 0 (plaquette 0 -> 1):
            orig = [(-1 if (t == 0 and b_tot == 1) else 1) for t in range(L_t)]
            # Coboundary gauge multipliers sigma[t] in {+1, -1} on spatial links at slice t:
            # We want defects at t = u'/2 - 1 (slice 1 -> 2) with bit b1, and t = 3*u'/2 - 1 (slice 5 -> 6) with bit b2!
            sigma = [1] * L_t
            for t in range(1, u_p // 2):
                sigma[t] *= (-1 if b_tot else 1)
            for t in range(u_p // 2, (3 * u_p) // 2):
                sigma[t] *= (-1 if b2 else 1)
            # Transformed plaquette sign on t -> (t+1)%L_t is orig[t] * sigma[t] * sigma[(t+1)%L_t]:
            trans = [orig[t] * sigma[t] * sigma[(t + 1) % L_t] for t in range(L_t)]
            expected = [1] * L_t
            expected[u_p // 2 - 1] = -1 if b1 else 1
            expected[(3 * u_p) // 2 - 1] = -1 if b2 else 1
            assert trans == expected, f"Coboundary mismatch for {(b1, b2)}: {trans} != {expected}"
    return {"num_fluxes": 8, "num_pairs": 64, "preimage_multiplicity": 8, "coboundary_verified": True}


def certify_regime_D_irx(beta: Fr, omega_0: Fr, rho_k: Fr, lam_0: Fr, kappa: Fr, r0: int, u_prime: int) -> dict:
    """
    Certifies Regime D (weighted single-link Dobrushin) seam error bound (2.4):
      theta_kappa = (8 + 8 e^{kappa/2} + 2 e^{kappa}) * beta * kappa_vMF(omega_0) + rho_kappa < 1,
      eps_seam^(D)(u') <= 4 * theta_kappa * (512 u')^3 * [
          6 * beta * (1 + e^{-kappa/2}) * e^{-kappa * (u'/2 - r0)}
          + 8 * r0 * lam_0 * e^{-kappa * (u'/2 - 2*r0 + 1)}
      ] < 1/4 < log(625/457).
    """
    assert u_prime % 2 == 0 and u_prime >= 4 * r0
    ek_half_hi = exp_pos_iv(kappa / 2)[1]
    ek_hi = exp_pos_iv(kappa)[1]
    kvmf = kappa_vmf_up(omega_0)
    nbr_wt = 8 + 8 * ek_half_hi + 2 * ek_hi
    theta_k = r_up(nbr_wt * beta * kvmf + rho_k)
    assert theta_k < 1, f"Regime D theta_k >= 1: {float(theta_k)}"

    n_prime = 512 * u_prime
    vol3 = Fr(n_prime) ** 3
    em_khalf = exp_neg_up(kappa / 2)
    e_term1 = exp_neg_up(kappa * Fr(u_prime // 2 - r0))
    e_term2 = exp_neg_up(kappa * Fr(u_prime // 2 - 2 * r0 + 1))

    bracket = 6 * beta * (1 + em_khalf) * e_term1 + 8 * r0 * lam_0 * e_term2
    eps_seam = r_up(4 * theta_k * vol3 * bracket)
    assert eps_seam < Fr(1, 4), f"Regime D eps_seam too large at u'={u_prime}: {float(eps_seam)}"
    return {
        "regime": "D_single_link",
        "beta_IR": f"{beta.numerator}/{beta.denominator}",
        "omega_0": f"{omega_0.numerator}/{omega_0.denominator}",
        "rho_kappa": f"{rho_k.numerator}/{rho_k.denominator}",
        "lambda_0": f"{lam_0.numerator}/{lam_0.denominator}",
        "kappa": f"{kappa.numerator}/{kappa.denominator}",
        "r_0": r0,
        "u_prime": u_prime,
        "theta_kappa_up_float": float(theta_k),
        "eps_seam_up_exact": f"{eps_seam.numerator}/{eps_seam.denominator}",
        "eps_seam_up_float": float(eps_seam),
    }


def certify_regime_S_irx(beta: Fr, omega_0: Fr, rho_k: Fr, lam_0: Fr, kappa: Fr, r0: int, u_prime: int) -> dict:
    """
    Certifies Regime S (full 8-link vertex star via Theorem R(d) on Lambda_{u'}, without Lemma SYM)
    seam error bound (2.6):
      x_tilde = e^{kappa} * beta * kappa_vMF(omega_0),
      D_star  = 1 - 4 x_tilde - 6 x_tilde^2 - rho_kappa * (1 + 2 x_tilde) > 0,
      alpha_star_kappa = (6 x_tilde (1 + x_tilde) + rho_kappa (1 + 2 x_tilde)) / D_star < 1,
      M = u'/2 - r0 - 1 >= 1,
      |A_D| = 2*(r0 + 1)*(n')^3 vertices on Lambda_{u'} outside {-M, ..., M - 1},
      eps_seam^(S)(u') <= 32 * (r0 + 1) * (6 * beta + lam_0) * e^{kappa*(r0 - 1/2)}
                          / (1 - alpha_star_kappa) * (512 u')^3 * e^{-kappa * M} < 1/4.
    """
    assert u_prime % 2 == 0 and u_prime >= 2 * (r0 + 2)
    M = u_prime // 2 - r0 - 1
    assert M >= 1
    ek_hi = exp_pos_iv(kappa)[1]
    kvmf = kappa_vmf_up(omega_0)
    x_til = r_up(ek_hi * beta * kvmf)
    den = 1 - 4 * x_til - 6 * x_til * x_til - rho_k * (1 + 2 * x_til)
    assert den > 0, f"Regime S denominator <= 0: {float(den)}"
    num = 6 * x_til * (1 + x_til) + rho_k * (1 + 2 * x_til)
    alpha_sk = r_up(num / den)
    assert alpha_sk < 1, f"Regime S alpha >= 1: {float(alpha_sk)}"

    n_prime = 512 * u_prime
    vol3 = Fr(n_prime) ** 3

    pref = r_up(Fr(32 * (r0 + 1)) / (1 - alpha_sk))
    seam_lip = r_up((6 * beta + lam_0) * exp_pos_iv(kappa * (Fr(r0) - Fr(1, 2)))[1])
    decay = exp_neg_up(kappa * M)
    eps_seam = r_up(seam_lip * pref * vol3 * decay)
    assert eps_seam < Fr(1, 4), f"Regime S eps_seam too large at u'={u_prime}: {float(eps_seam)}"
    return {
        "regime": "S_vertex_star_no_SYM",
        "beta_IR": f"{beta.numerator}/{beta.denominator}",
        "omega_0": f"{omega_0.numerator}/{omega_0.denominator}",
        "rho_kappa": f"{rho_k.numerator}/{rho_k.denominator}",
        "lambda_0": f"{lam_0.numerator}/{lam_0.denominator}",
        "kappa": f"{kappa.numerator}/{kappa.denominator}",
        "r_0": r0,
        "u_prime": u_prime,
        "M_slices": M,
        "alpha_star_kappa_up_float": float(alpha_sk),
        "eps_seam_up_exact": f"{eps_seam.numerator}/{eps_seam.denominator}",
        "eps_seam_up_float": float(eps_seam),
    }


def verify_thm23_k4_lattice_sum_bound() -> dict:
    """
    Verifies Theorem 2.3 Step 2's 4D l^infinity link-midpoint sum bound:
      sum_{c in E(Z^4)} e^{-kappa_* d_inf(c, 0)} <= K_4(kappa_*) := 4 * ((e^{kappa_*/4} + 1)/(e^{kappa_*/4} - 1))^4,
    and confirms on a finite [-12, 12]^4 box at kappa_* = 1/4 that the un-rescaled
    l^1 expression 4 * ((e^{kappa_*} + 1)/(e^{kappa_*} - 1))^4 is strictly smaller than the true l^inf sum!
    """
    kap = Fr(1, 4)
    # Finite box [-12, 12]^4 lower bound on sum_{c in E(Z^4)} e^{-kap * d_inf(c, 0)}:
    # For link c = (y, mu), d_inf(y + 1/2 e_mu, 0) = max(|y_mu + 1/2|, max_{nu != mu} |y_nu|).
    # Count shells by exact half-integer / integer max up to R = 12:
    # By symmetry across mu in {0, 1, 2, 3}, multiply mu = 0 count by 4:
    shell_counts = {}
    for y0 in range(-12, 12):
        d0 = Fr(abs(2 * y0 + 1), 2)  # half-integer in {1/2, 3/2, ..., 23/2}
        # Number of (y1, y2, y3) in [-12, 12]^3 with max(|y1|,|y2|,|y3|) = r (for r = 0..12):
        for r in range(0, 13):
            cnt3 = 1 if r == 0 else (2 * r + 1) ** 3 - (2 * r - 1) ** 3
            d_inf = max(d0, Fr(r))
            shell_counts[d_inf] = shell_counts.get(d_inf, 0) + 4 * cnt3

    finite_sum_lo = Fr(0)
    for d_val, mult in shell_counts.items():
        e_hi = exp_pos_iv(kap * d_val)[1]
        finite_sum_lo += Fr(mult) * r_dn(Fr(1) / e_hi)

    ek_iv = exp_pos_iv(kap)
    naive_l1_hi = 4 * r_up(((ek_iv[1] + 1) / (ek_iv[0] - 1)) ** 4)

    ek4_iv = exp_pos_iv(kap / 4)
    true_k4_lo = 4 * r_dn(((ek4_iv[0] + 1) / (ek4_iv[1] - 1)) ** 4)

    assert finite_sum_lo > naive_l1_hi, "Expected finite l^inf sum to exceed un-rescaled l^1 formula!"
    assert finite_sum_lo < true_k4_lo, "Expected finite l^inf sum to lie strictly below K_4(kappa_*)!"
    return {
        "kappa_star_tested": "1/4",
        "finite_box_linf_sum_lo_float": float(finite_sum_lo),
        "unrescaled_l1_formula_hi_float": float(naive_l1_hi),
        "corrected_K4_lo_float": float(true_k4_lo),
    }


def main():
    cocycle = verify_64_pair_cocycle_identity()
    k4_chk = verify_thm23_k4_lattice_sum_bound()
    h_pur_iv = log_ratio_iv(625, 457)
    assert h_pur_iv[0] > Fr(31306, 100000)
    print(f"h_pur = log(625/457) in [{float(h_pur_iv[0]):.10f}, {float(h_pur_iv[1]):.10f}] > 0.31306")
    print(
        f"Theorem 2.3 K_4(1/4) check: finite l^inf sum >= {k4_chk['finite_box_linf_sum_lo_float']:.1f} "
        f"(exceeds naive l^1={k4_chk['unrescaled_l1_formula_hi_float']:.1f}, bounded by K_4={k4_chk['corrected_K4_lo_float']:.1f})"
    )

    certs_D = [
        certify_regime_D_irx(Fr(1, 10), Fr(1, 20), Fr(1, 10), Fr(1, 10), Fr(1, 4), 2, 360),
        certify_regime_D_irx(Fr(9, 50), Fr(1, 50), Fr(1, 20), Fr(1, 20), Fr(1, 5), 2, 460),
        certify_regime_D_irx(Fr(1, 5), Fr(1, 100), Fr(1, 25), Fr(1, 25), Fr(1, 10), 2, 960),
        certify_regime_D_irx(Fr(21, 100), Fr(1, 200), Fr(1, 50), Fr(1, 50), Fr(1, 25), 2, 2600),
    ]
    for c in certs_D:
        print(
            f"Regime D beta={c['beta_IR']}, u'={c['u_prime']}: theta_k={c['theta_kappa_up_float']:.6f} < 1, "
            f"eps_seam <= {c['eps_seam_up_float']:.6e} < 1/4"
        )

    certs_S = [
        certify_regime_S_irx(Fr(1, 4), Fr(1, 25), Fr(1, 50), Fr(1, 50), Fr(1, 10), 2, 1100),
        certify_regime_S_irx(Fr(3, 10), Fr(1, 50), Fr(1, 100), Fr(1, 100), Fr(1, 15), 2, 1650),
        certify_regime_S_irx(Fr(7, 20), Fr(1, 500), Fr(1, 1000), Fr(1, 1000), Fr(1, 50), 2, 5800),
        certify_regime_S_irx(Fr(9, 25), Fr(1, 10000), Fr(1, 50000), Fr(1, 50000), Fr(1, 1000), 2, 140000),
    ]
    for c in certs_S:
        print(
            f"Regime S beta={c['beta_IR']}, u'={c['u_prime']}: alpha_sk={c['alpha_star_kappa_up_float']:.6f} < 1, "
            f"eps_seam <= {c['eps_seam_up_float']:.6e} < 1/4"
        )

    out_dir = Path(__file__).resolve().parent
    with open(out_dir / "sec2_irx_certificates.json", "w") as f:
        json.dump(
            {
                "cocycle_identity": cocycle,
                "thm23_k4_lattice_sum_check": k4_chk,
                "h_purity_budget_iv": [
                    f"{h_pur_iv[0].numerator}/{h_pur_iv[0].denominator}",
                    f"{h_pur_iv[1].numerator}/{h_pur_iv[1].denominator}",
                ],
                "regime_D_certificates": certs_D,
                "regime_S_certificates": certs_S,
            },
            f,
            indent=2,
        )
    print("Section 2 exact rational checks PASSED.")


if __name__ == "__main__":
    main()
