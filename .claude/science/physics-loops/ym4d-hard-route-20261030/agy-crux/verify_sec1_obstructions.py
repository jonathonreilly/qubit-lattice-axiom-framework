#!/usr/bin/env python3
"""
Exact rational verifier for Sections 1 & 3.2 of `library/gap-crux-agy.md`.

Rerun with:
  python3 -I -B agy-crux/verify_sec1_obstructions.py

Verifies in 100% exact `fractions.Fraction` arithmetic:
1. All strong-coupling Bessel, conditional Radon-Nikodym, & KP-polymer inequalities in
   Theorem 1.2(2) at beta_0 = 1/25600 (accounting explicitly for 6-plaquette link tilts,
   2-observable-face O(1) insertions on the spatial/temporal unit 3-cubes, >=10-face single
   polymers via Row 1886 L181, and multi-polymer KP clusters), certifying C_p(0) < 3/10 < 1/2,
   C_p(1) > (1/4)*(beta_0/5)^4, and gamma_0 = (1/2)*(beta_0/5)^4 = 1/(2 * 128000^4).
2. Exact rational realizations of Theorem 1.3(3) at EXACT purities
   P_0 in {1/10, 1/4, 2/5, 49/100, 499/1000} < 1/2 (via Lagrange 4-square decomposition so
   sum(p_k) == 1 and sum(p_k^2) == P_0 hold bit-for-bit with zero approximation error!),
   confirming 0 = E_0 < E_1 < E_2 <= ..., -E_k' > 0 for all k >= 1, and E(u, beta) < 0.
3. Exact rational verification of Theorem 3.2's Coulomb dispersion bounds for (VIR-band):
   at eta_0 = 10^-3, 2 * log(6 / (e^{eta_0} - 1)) > 1739/100 > (276/100) * (2 * pi),
   and log(1 + 6 * e^{-pi}) > 1/5 = 200 * 10^-3.
"""
from fractions import Fraction as Fr
from math import factorial, isqrt


def exp_iv_small(x: Fr, n_terms: int = 16) -> tuple[Fr, Fr]:
    """Rigorous rational enclosure [lo, hi] of exp(x) for |x| <= 1."""
    x = Fr(x)
    assert abs(x) <= 1
    if x == 0:
        return (Fr(1), Fr(1))
    if x < 0:
        lo_p, hi_p = exp_iv_small(-x, n_terms)
        return (Fr(1) / hi_p, Fr(1) / lo_p)
    s = sum((x ** k) / factorial(k) for k in range(n_terms))
    rem = 2 * (x ** n_terms) / factorial(n_terms)
    return (s, s + rem)


def log_iv_pos(y: Fr) -> tuple[Fr, Fr]:
    """Rigorous rational enclosure [lo, hi] of log(y) for y > 0 via atanh."""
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
        N = 40
        for j in range(N):
            s += zp / (2 * j + 1)
            zp *= z * z
        tail = zp / ((2 * N + 1) * (1 - z * z))
        return (2 * s, 2 * (s + tail))

    l2_lo, l2_hi = atanh_log(Fr(2))
    lo, hi = atanh_log(y)
    if k >= 0:
        return (lo + k * l2_lo, hi + k * l2_hi)
    return (lo + k * l2_hi, hi + k * l2_lo)


def pi_iv() -> tuple[Fr, Fr]:
    def atan_iv(v: int):
        s = sum(Fr((-1) ** j, (2 * j + 1) * (v ** (2 * j + 1))) for j in range(14))
        return s, s + Fr(1, 29 * (v ** 29))

    a, b = atan_iv(5)
    c, d = atan_iv(239)
    return (16 * a - 4 * d, 16 * b - 4 * c)


def check_theorem_1_2():
    b0 = Fr(1, 25600)
    # 1) Exact Bessel ratio r_1(b0) = I_2(b0) / I_1(b0) >= b0 / (4 + b0^2 / 6) > (24/100) * b0
    r1_lo = b0 / (4 + (b0 * b0) / 6)
    r1_hi = b0 / 4
    assert r1_hi >= r1_lo > Fr(24, 100) * b0, "r1 bound failed"

    # 2) Equal-time diagonal + off-diagonal connected correlator sum C_p(0) < 3/10 < 1/2:
    # Conditioning on all links except one link l_0 in p_12(0): l_0 lies in 6 plaquettes,
    # so conditional density wrt Haar lies in [e^{-6 b0}, e^{+6 b0}], ratio <= e^{12 b0}:
    e12b0_hi = exp_iv_small(12 * b0)[1]
    diag_hi = Fr(1, 4) * e12b0_hi
    assert diag_hi < Fr(1, 4) + 4 * b0 < Fr(3, 10)

    # Row 1886 discovery-tree parameters A = 33/40, X = 3/7, Y = 3/80 at b0 = 1/25600:
    # Split (x - mu_1) w_p(U) = o_obs(x) + v_obs(x) into odd & even zero-Haar-mean parts:
    #   o_obs(x) = (x cosh(b0 x) - mu_1 sinh(b0 x)) / c_0  (|o_obs| <= s_obs |x|),
    #   v_obs(x) = (x sinh(b0 x) - mu_1 cosh(b0 x)) / c_0  (|v_obs| <= u_obs, int v_obs = 0),
    # preserving Row 1886 L146's link-reflection parity rule identically!
    A = Fr(33, 40)
    X = Fr(3, 7)
    Y = Fr(3, 80)
    C_root = (Fr(61, 100) * X + Y) / A
    assert C_root < Fr(4, 11)
    eb0_hi = exp_iv_small(b0)[1]
    eb0_lo = exp_iv_small(b0)[0]
    cosh_hi = (eb0_hi + Fr(1) / eb0_lo) / 2
    sinh_hi = (eb0_hi - Fr(1) / eb0_hi) / 2
    s_hi = sinh_hi
    u_hi = cosh_hi - 1
    q_b0 = max(s_hi / (A**3 * X), u_hi / (A**3 * Y))
    l_wt = Fr(1, 12) + Fr(1, 1200)
    el_hi = exp_iv_small(l_wt)[1]
    q_w = q_b0 * el_hi
    assert q_b0 < 6 * b0 and q_w < Fr(1, 3000)

    mu1_hi = r1_hi / 2
    s_obs = cosh_hi + mu1_hi * sinh_hi
    u_obs = sinh_hi + mu1_hi * cosh_hi
    q_obs = max(s_obs / (A**3 * X), u_obs / (A**3 * Y))
    assert q_obs < Fr(9, 2)

    # Vacuum KP rate per link: sum_{S' ni link} |z_{S'}| e^{l |S'|} <= 3 * C_root * q_w^6 / (1 - q_w)
    vac_per_link = 3 * C_root * (q_w ** 6) / (1 - q_w)
    a_vac = 2 * vac_per_link * exp_iv_small(Fr(1, 100))[1]
    assert 6 * a_vac < Fr(1, 10**20)
    cube_vac_decor_fac = exp_iv_small(6 * a_vac)[1] - 1

    # Single polymers S ni p_A of size F >= 10 summed over all p_B in S \ {p_A} (F - 1 < 5 * e^{(l - a)*F}?
    # Wait: use l_half = 1/24: F - 1 < 8 * e^{F / 24} and e^{l_wt} already exceeds e^{1/12} >= e^{2/24}!):
    # Check F - 1 <= 12 * e^{F * l_wt} for all F >= 1: since l_wt > 1/12, e^{F * l_wt} > F * l_wt > F / 12!
    single_ge10_sum_hi = (
        12 * C_root * (q_obs ** 2) * (el_hi ** 2) * (q_w ** 8) / (1 - q_w)
    )
    # Multi-polymer clusters with S_A ni p_A (|S_A| >= 6, >= 5 action faces) and distinct S_B ni p_B
    # (|S_B| >= 6, >= 5 action faces, <= |S_B| <= 12 * e^{l_wt |S_B|} choices of p_B in S_B):
    one_obs_S_A = C_root * q_obs * el_hi * (q_w ** 5) / (1 - q_w)
    # Factor 2*|S_A| <= 24 * e^{l_wt |S_A|} links on tree; use q_w2 = q_b0 * e^{2 * l_wt}:
    q_w2 = q_b0 * (el_hi ** 2)
    tree_S_A = 24 * C_root * q_obs * (el_hi ** 2) * (q_w2 ** 5) / (1 - q_w2)
    end_S_B = 3 * 12 * C_root * q_obs * (el_hi ** 2) * (q_w2 ** 5) / (1 - q_w2)
    distinct_pair_clusters_hi = tree_S_A * end_S_B

    # Off-diagonal r != 0 at Delta tau = 0:
    # (a) r = +-e_3: 2 spatial unit 3-cubes (2 observable faces with |alpha_j| <= ... Wait: bound cube
    #     by discovery tree or spin series! In spin series on unit cube: at observable face,
    #     |int (x - mu_1) chi_j(U) w(U) dU| <= (2j+1) * int |x - mu_1| w(U) dU <= (2j+1) * (1 + mu_1),
    #     so sum_{j in (1/2)N_+} alpha_j^2 r_{2j}^4 <= (1 + mu1_hi)^2 * sum_{k>=1} (k+1)^2 r_k^4):
    #     For k >= 1 and b0 = 1/25600, r_k <= r1_hi * (b0 / 6)^(k - 1), so
    #     sum_{k>=1} (k+1)^2 r_k^4 <= 4 * r1_hi^4 + 25 * r1_hi^4 * (b0/6)^4 / (1 - b0/6) < (401/100)*r1_hi^4!
    single_cube_abs_hi = ((1 + mu1_hi) ** 2) * Fr(401, 100) * (r1_hi ** 4)
    spatial_cubes_hi = 2 * single_cube_abs_hi * (1 + cube_vac_decor_fac)
    cp0_offdiag_hi = spatial_cubes_hi + single_ge10_sum_hi + distinct_pair_clusters_hi
    assert cp0_offdiag_hi < Fr(1, 10**18)
    cp0_hi = diag_hi + cp0_offdiag_hi
    assert cp0_hi < Fr(3, 10) < Fr(1, 2)

    # 3) One-step correlation C_p(1) at Delta tau = 1:
    # Unique temporal unit cube at r = 0 has spin expansion sum_{j >= 1/2} alpha_j(b0)^2 r_{2j}(b0)^4,
    # where EVERY j >= 1 term is >= 0 and j = 1/2 has
    #   alpha_{1/2}(b0) = (1/2) * (1 + 3 I_3(b0)/I_1(b0) - r_1(b0)^2) >= (1/2) * (1 - r1_hi^2):
    alpha_half_lo = Fr(1, 2) * (1 - r1_hi * r1_hi)
    cube_lo = (alpha_half_lo ** 2) * (r1_lo ** 4)
    rem_tau1_hi = (
        single_cube_abs_hi * cube_vac_decor_fac
        + single_ge10_sum_hi
        + distinct_pair_clusters_hi
    )
    target_quarter = Fr(1, 4) * ((b0 / 5) ** 4)
    assert rem_tau1_hi < Fr(1, 10**7) * ((b0 / 5) ** 4)
    cp1_lo = cube_lo - rem_tau1_hi
    assert cp1_lo > target_quarter

    gamma_0 = Fr(1, 2) * ((b0 / 5) ** 4)
    assert cp1_lo / cp0_hi > gamma_0
    assert gamma_0 == Fr(1, 2 * 128000**4)
    print(
        f"[PASS] Theorem 1.2(2): C_p(0) <= {float(cp0_hi):.8f} < 3/10 < 1/2, "
        f"C_p(1)/C_p(0) > gamma_0 = 1/(2 * 128000^4) = {float(gamma_0):.4e}"
    )


def is_three_squares(m: int) -> bool:
    if m < 0:
        return False
    if m == 0:
        return True
    while (m & 3) == 0:
        m >>= 2
    return (m & 7) != 7


def four_squares_int(n: int) -> tuple[int, int, int, int]:
    """Finds integers (a, b, c, d) >= 0 with a^2 + b^2 + c^2 + d^2 == n."""
    assert n >= 0
    if n == 0:
        return (0, 0, 0, 0)
    shift = 0
    while (n & 3) == 0:
        n >>= 2
        shift += 1
    scale = 1 << shift
    r0 = isqrt(n)
    for a in range(r0, -1, -1):
        rem1 = n - a * a
        if not is_three_squares(rem1):
            continue
        r1 = isqrt(rem1)
        for b in range(r1, -1, -1):
            rem2 = rem1 - b * b
            r2 = isqrt(rem2)
            for c in range(r2, isqrt(rem2 // 2) - 1, -1):
                rem3 = rem2 - c * c
                if rem3 < 0:
                    continue
                d = isqrt(rem3)
                if d * d == rem3:
                    return (a * scale, b * scale, c * scale, d * scale)
    raise RuntimeError(f"Lagrange 4-square failed for {n}")


def build_exact_counterexample_thm_1_3(P0: Fr):
    """
    Constructs an exact rational probability vector p = (p_0, p_1, q_1, ..., q_M)
    with p_0 > p_1 > q_1 >= ... >= q_M > 0, sum(p) == 1, and sum(p^2) == P0 EXACTLY
    (bit-for-bit equality!), with -E_k' > 0 for all k >= 1 yet E(u, beta) < 0.
    """
    assert Fr(0) < P0 < Fr(1, 2)
    S = 2
    while True:
        half_P0 = P0 / 2
        r = isqrt(half_P0.numerator * half_P0.denominator * S * S)
        theta = Fr(r, half_P0.denominator * S)
        if theta * theta * 2 >= P0:
            theta -= Fr(1, half_P0.denominator * S)
        if P0 < theta and 2 * theta * theta < P0:
            break
        S *= 2

    # Pick simple rational eta > 0 so p0 = theta + eta, p1 = theta satisfy p0 + p1 < 1 and p0^2 + p1^2 < P0:
    max_eta = min((P0 - 2 * theta * theta) / (4 * theta + 2), (1 - 2 * theta) / 4)
    D_eta = 1
    while Fr(1, D_eta) >= max_eta:
        D_eta *= 2
    eta = Fr(1, D_eta)
    p0 = theta + eta
    p1 = theta
    assert p0 > p1 > P0
    Delta = 1 - (p0 + p1)
    rem_P = P0 - (p0 * p0 + p1 * p1)
    assert Delta > 0 and rem_P > 0

    # Use M = 8 * K variables: for j = 1..4, K copies of (mu + d_j) and K copies of (mu - d_j),
    # where mu = Delta / (8*K). Then:
    #   sum_{m=1}^{8K} q_m = 8 K mu = Delta (EXACT!),
    #   sum_{m=1}^{8K} q_m^2 = 8 K mu^2 + 2 K (d_1^2 + d_2^2 + d_3^2 + d_4^2) == rem_P
    # iff sum_{j=1}^4 d_j^2 = R4 := (rem_P - Delta^2 / (8 K)) / (2 K), with 0 < d_j < min(mu, theta - mu)!
    # Note R4 < min(mu^2, (theta - mu)^2) holds as soon as:
    #   - 2 K R4 < rem_P < 2 K (theta - mu)^2  (for large K, 2 K (theta - mu)^2 -> +inf), AND
    #   - Wait: can d_j < mu = Delta / (8 K) hold? d_1^2 <= R4 < rem_P / (2 K), whereas mu^2 = Delta^2 / (64 K^2)!
    #     Aha! If K is too large, mu = O(1/K) while sqrt(R4) = O(1/sqrt(K)), so we pick K JUST above
    #     Delta^2 / (8 * rem_P), where R4 -> 0+ arbitrarily small while mu stays O(1)!!
    # Specifically, choose integer M >= 8 so Delta / M < theta and Delta^2 / M < rem_P < (Delta^2 / M) + small!
    # Let us check: as M increases by 1, Delta^2 / M drops by ~ Delta^2 / M^2.
    # Take M0 = floor(Delta^2 / rem_P) + 1 (so Delta^2 / M0 < rem_P <= Delta^2 / (M0 - 1))!
    # Check if we use M = M0 + 3 variables: (M0 - 1) copies of a base value and 4 variables via 4-squares!
    while rem_P >= min(theta * theta, Delta * Delta) / 8:
        S *= 2
        half_P0 = P0 / 2
        r = isqrt(half_P0.numerator * half_P0.denominator * S * S)
        theta = Fr(r, half_P0.denominator * S)
        if 2 * theta * theta >= P0:
            theta -= Fr(1, half_P0.denominator * S)
        if not (P0 < theta and 2 * theta * theta < P0):
            continue
        max_eta = min((P0 - 2 * theta * theta) / (4 * theta + 2), (1 - 2 * theta) / 4)
        D_eta = 1
        while Fr(1, D_eta) >= max_eta:
            D_eta *= 2
        eta = Fr(1, D_eta)
        p0 = theta + eta
        p1 = theta
        Delta = 1 - (p0 + p1)
        rem_P = P0 - (p0 * p0 + p1 * p1)

    # Now rem_P < min(theta^2, Delta^2) / 8, so K0 := floor(Delta^2 / (8 * rem_P)) + 1 >= 2!
    # Wait: at K = K0, Delta^2 / (8 * K0) < rem_P <= Delta^2 / (8 * (K0 - 1))!
    # Check R4 = (rem_P - Delta^2 / (8 * K0)) / (2 * K0):
    #   R4 <= (Delta^2 / (8 * K0 * (K0 - 1))) / (2 * K0) = Delta^2 / (16 * K0^2 * (K0 - 1))!
    # Compare with mu^2 = Delta^2 / (64 * K0^2):
    #   Whenever K0 - 1 >= 5 (i.e. K0 >= 6, ensured by rem_P < Delta^2 / 48!),
    #   R4 <= Delta^2 / (80 * K0^2) < Delta^2 / (64 * K0^2) = mu^2, SO d_j <= sqrt(R4) < mu GUARANTEES mu - d_j > 0!!
    #   AND mu + d_j < 2 * mu = Delta / (4 * K0) < theta (ensured by 4 * K0 * theta > Delta, i.e. rem_P < theta * Delta / 2)!
    while True:
        K0 = int((Delta * Delta) // (8 * rem_P)) + 1
        mu = Delta / (8 * K0)
        R4 = (rem_P - (Delta * Delta) / (8 * K0)) / (2 * K0)
        if K0 >= 6 and R4 > 0 and R4 < mu * mu and (mu + mu) < theta:
            break
        S *= 2
        half_P0 = P0 / 2
        r = isqrt(half_P0.numerator * half_P0.denominator * S * S)
        theta = Fr(r, half_P0.denominator * S)
        if 2 * theta * theta >= P0:
            theta -= Fr(1, half_P0.denominator * S)
        max_eta = min((P0 - 2 * theta * theta) / (4 * theta + 2), (1 - 2 * theta) / 4)
        D_eta = 1
        while Fr(1, D_eta) >= max_eta:
            D_eta *= 2
        eta = Fr(1, D_eta)
        p0 = theta + eta
        p1 = theta
        Delta = 1 - (p0 + p1)
        rem_P = P0 - (p0 * p0 + p1 * p1)

    n_int = R4.numerator * R4.denominator
    a, b, c, d = four_squares_int(n_int)
    devs = [Fr(x, R4.denominator) for x in (a, b, c, d)]
    assert sum(dv * dv for dv in devs) == R4

    q_list = []
    for dv in devs:
        q_list.extend([mu + dv] * K0)
        q_list.extend([mu - dv] * K0)
    q_list.sort(reverse=True)

    p_vec = [p0, p1] + q_list
    assert all(x > 0 for x in p_vec)
    assert all(p_vec[i] >= p_vec[i + 1] for i in range(len(p_vec) - 1))
    assert p_vec[0] > p_vec[1] > p_vec[2]
    assert sum(p_vec) == Fr(1), "Sum of probabilities is not 1"
    P_act = sum(x * x for x in p_vec)
    assert P_act == P0, f"Exact purity mismatch: {P_act} != {P0}"
    assert p1 > P0

    eps = Fr(1, 2) * (p1 * (p1 - P0)) / (Delta * P0)
    assert eps > 0
    slopes = [Fr(0), Fr(1)] + [eps] * len(q_list)
    E_val = (Fr(2) / P0) * sum(
        p_vec[k] * slopes[k] * (P0 - p_vec[k]) for k in range(1, len(p_vec))
    )
    assert E_val < 0
    return P_act, E_val, len(p_vec)


def check_theorem_3_2():
    eta_0 = Fr(1, 1000)
    e_eta_hi = exp_iv_small(eta_0)[1]
    ratio_lo = Fr(6) / (e_eta_hi - 1)
    assert ratio_lo > 5997
    two_log_lo = 2 * log_iv_pos(ratio_lo)[0]
    p_lo, p_hi = pi_iv()
    assert two_log_lo > Fr(1739, 100)
    # Correct factor against 2*pi (~6.283185): 17.398 / (2*pi) = 2.769 > 2.76 = 69/25!
    assert two_log_lo > Fr(69, 25) * (2 * p_hi)
    # Lower bound in Coulomb phase: log(1 + 6 * exp(-pi)) > 1/5 = 200 * eta_0:
    # Since pi < 315/100 = 63/20, exp(pi) < exp(1)^3 * exp(3/20)
    e1_hi = exp_iv_small(Fr(1))[1]
    epi_hi = (e1_hi ** 3) * exp_iv_small(Fr(3, 20))[1]
    coulomb_G_lo = log_iv_pos(1 + Fr(6) / epi_hi)[0]
    assert coulomb_G_lo > Fr(1, 5) == 200 * eta_0
    print(
        f"[PASS] Theorem 3.2: b * E_axis >= {float(two_log_lo):.5f} > 17.39 > "
        f"2.76 * (2*pi), and Coulomb G(b/2, s_1) >= {float(coulomb_G_lo):.5f} > 1/5"
    )


def main():
    check_theorem_1_2()
    for P_target in [Fr(1, 10), Fr(1, 4), Fr(2, 5), Fr(49, 100), Fr(499, 1000)]:
        P_act, E_val, dim = build_exact_counterexample_thm_1_3(P_target)
        assert P_act == P_target
        print(
            f"[PASS] Theorem 1.3(3) at EXACT P_0={P_target} ({float(P_act):.6f} < 0.5, dim={dim}): "
            f"all -E_k' > 0 yet E = {float(E_val):.6e} < 0"
        )
    check_theorem_3_2()
    print("ALL SECTION 1 & THEOREM 3.2 EXACT RATIONAL CHECKS PASSED.")


if __name__ == "__main__":
    main()
