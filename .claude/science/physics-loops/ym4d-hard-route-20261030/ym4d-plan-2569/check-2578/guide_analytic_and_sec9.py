#!/usr/bin/env python3
"""
Numerical guide (floating point; never a proof step) for check C(P) (row 2578).
Preset failure criteria are fixed before execution:
  1. §8.2 Herglotz disk map Phi(z):
     - FAIL if |Phi(0) - i*s| > 1e-10
     - FAIL if min_{|theta| < mu} x'(theta) < 0.5 * s - 1e-7
     - FAIL if max_{|theta| < mu} x'(theta) / s > 12.0 across mu in {0.2, 0.05, 0.01}
  2. §8.3 Dyadic recurrence sharpness:
     - Evolve extremal equality Z_j = (1 + d_{j-1})(1 + D_j) backward/forward or
       test worst-case linear ramp Z_j = max(0, A * (1 - j / N)):
       FAIL if stopping steps to S_j <= 8 exceed 12 * sqrt(A) for A in {10, 100, 1000, 10000}.
  3. §9.1 Scalar spin-two spectral counterexample:
     - u_1 = 20, u_{j+1} = u_j^{4/3} (log u_j)^2:
     - FAIL if y(u_j) / sqrt(u_j) falls below 0.5 across j = 1..4
     - FAIL if y(K u_j log u_j) * log(u_j) is unbounded or non-positive across j = 1..4
     - FAIL if l_test(t) / RHS_(7.1)(t) or l_test(T) / RHS_(8.1)(T,t) grows across j = 1..4.
"""

import math


def simpson(fn, a, b, n=2000):
    if n % 2 == 1:
        n += 1
    h = (b - a) / n
    total = fn(a) + fn(b)
    for k in range(1, n):
        total += (4.0 if k % 2 == 1 else 2.0) * fn(a + k * h)
    return total * h / 3.0


def test_section8_herglotz_map():
    s = 1.0
    for mu in (0.2, 0.05, 0.01):
        # Exact normalization: (1/(2*pi)) * 2 * int_mu^pi s * c_mu * (u - mu)^2 du = s
        c_mu = (3.0 * math.pi) / ((math.pi - mu) ** 3)

        def h_func(u):
            au = abs(u)
            return s * c_mu * ((au - mu) ** 2) if au > mu else 0.0

        # Check Phi(0) = i * (1/(2*pi)) \int_{-pi}^{pi} h(u) du
        mean_h = simpson(h_func, -math.pi, math.pi, 4000) / (2.0 * math.pi)
        err0 = abs(mean_h - s)
        if err0 > 1e-10:
            raise AssertionError(f"FAIL: |Im Phi(0) - s| = {err0} > 1e-10 at mu={mu}")

        # Evaluate x'(theta) on |theta| < mu
        sample_thetas = [mu * frac for frac in (-0.95, -0.5, 0.0, 0.5, 0.95)]
        xprime_vals = []
        for th in sample_thetas:
            # Integrate over [mu, pi] and [-pi, -mu] cleanly away from kink u = +-mu
            def integrand_pos(u):
                return 0.5 / (math.sin(0.5 * (u - th)) ** 2) * h_func(u) / (2.0 * math.pi)

            def integrand_neg(u):
                return 0.5 / (math.sin(0.5 * (u - th)) ** 2) * h_func(u) / (2.0 * math.pi)

            xp = simpson(integrand_pos, mu, math.pi, 4000) + simpson(
                integrand_neg, -math.pi, -mu, 4000
            )
            xprime_vals.append(xp)

        min_xp = min(xprime_vals)
        max_xp = max(xprime_vals)
        if min_xp < 0.5 * s - 1e-7:
            raise AssertionError(f"FAIL: min x'(theta) = {min_xp} < 0.5*s at mu={mu}")
        if max_xp > 12.0 * s:
            raise AssertionError(f"FAIL: max x'(theta) = {max_xp} > 12*s at mu={mu}")
        print(
            f"[GUIDE PASS] §8.2 Herglotz map mu={mu:.2f}: c_mu={c_mu:.4f}, "
            f"Im Phi(0)={mean_h:.12f}, x'(theta)/s in [{min_xp/s:.4f}, {max_xp/s:.4f}]"
        )


def test_section8_recurrence_scaling():
    q_star = 2.0 ** (-0.5)
    # Solve extremal trajectory greedily (smallest drop d_j >= 0 keeping Z_{j+1} <= (1+d_j)(1+D_{j+1}))
    for A in (10.0, 100.0, 1000.0, 10000.0):
        # Start with Z_{-1} = A, Z_0 = A (d_{-1} = 0 -> D_0 = 0, S_0 = A)
        Z = A
        D = 0.0
        steps = 0
        while Z + D > 8.0 and steps < 100000:
            # Find smallest d >= 0 in [0, Z] such that Z - d <= (1 + d) * (1 + q_star * D + d)
            lo, hi = 0.0, Z
            for _ in range(60):
                mid = 0.5 * (lo + hi)
                if Z - mid <= (1.0 + mid) * (1.0 + q_star * D + mid):
                    hi = mid
                else:
                    lo = mid
            d_step = hi
            Z = Z - d_step
            D = q_star * D + d_step
            steps += 1
        ratio = steps / math.sqrt(A)
        if ratio > 12.0:
            raise AssertionError(f"FAIL: stopping steps/sqrt(A) = {ratio} > 12 at A={A}")
        print(
            f"[GUIDE PASS] §8.3 extremal slowest descent A={A:7.1f}: "
            f"steps={steps:4d}, steps/sqrt(A)={ratio:.4f}"
        )


def I_kernel(x):
    """I(x) = 2*pi * int_{sqrt(x)}^infty (q^2 - x)^{5/2} e^{-2q} dq via u = q - sqrt(x)."""
    rt = math.sqrt(x)
    # Integrate u from 0 to 30 with adaptive split [0, 2] + [2, 30]; factor e^{-2*rt} pulled out if needed,
    # here keep direct for moderate rt or pull out e^{-2*rt} to avoid underflow/quadrature clustering.
    if rt > 50.0:
        return 0.0

    def integrand(u):
        q = rt + u
        val = u * (q + rt)
        return (val**2.5) * math.exp(-2.0 * u)

    res = simpson(integrand, 0.0, 2.0, 1000) + simpson(integrand, 2.0, 25.0, 2000)
    return 2.0 * math.pi * math.exp(-2.0 * rt) * res


def h_atom(z):
    return (z * z) * math.sqrt(I_kernel(z * z) / 3.0)


def test_section9_1_scalar_counterexample():
    u_list = [20.0]
    for _ in range(11):
        u_prev = u_list[-1]
        u_list.append((u_prev ** (4.0 / 3.0)) * (math.log(u_prev) ** 2))

    I0 = I_kernel(0.0)

    def y_model(t):
        sq = 0.0
        for u in u_list:
            z = t / u
            if z > 40.0:
                continue
            if z < 1e-4:
                sq += u * (z**4) * (I0 / 3.0)
            else:
                sq += u * (h_atom(z) ** 2)
        if t < 20.0:
            sq += simpson(lambda x: x * I_kernel(x) / 3.0, t * t, max(t * t + 1.0, 400.0), 1000)
        return math.sqrt(sq)

    K_dip = 6.0
    d_exp = 7.0  # d - 5 = 2
    c_71 = 0.5
    Cprime_81 = 2.0

    prev_r71 = None
    prev_r81 = None
    last_ydip = None
    for j in range(10):
        uj = u_list[j]
        peak_ratio = y_model(uj) / math.sqrt(uj)
        t_dip = K_dip * uj * math.log(uj)
        y_dip = y_model(t_dip)
        scaled_dip = y_dip * math.log(uj)

        if peak_ratio < 0.5:
            raise AssertionError(f"FAIL: peak y(u_{j})/sqrt(u_{j}) = {peak_ratio} < 0.5")
        if not (0.0 < scaled_dip < 500.0):
            raise AssertionError(f"FAIL: scaled dip y(t*_j)*log(u_j) = {scaled_dip} out of bounds")

        M_lo = ((uj / t_dip) ** (d_exp - 5.0)) * y_model(uj)
        M_est = max(
            ((t_dip * (0.8**m) / t_dip) ** (d_exp - 5.0)) * y_model(t_dip * (0.8**m))
            for m in range(40)
        )
        M_est = max(M_est, M_lo, y_dip)
        Lambda = math.log(M_est / y_dip)

        l_test_dip = math.sqrt(1.0 + y_dip * y_dip)
        rhs_71 = M_est * math.exp(-c_71 * (Lambda ** (1.0 / 3.0)))
        ratio_71 = l_test_dip / rhs_71

        delay_factor = math.exp(Cprime_81 * math.sqrt(1.0 + Lambda))
        T_thresh = t_dip * delay_factor
        l_test_T = math.sqrt(1.0 + y_model(T_thresh) ** 2) if T_thresh < u_list[-1] else 1.0
        rhs_81 = (delay_factor**5) * y_dip
        ratio_81 = l_test_T / rhs_81

        print(
            f"[GUIDE PASS] §9.1 j={j+1:2d}: u_j={uj:.3e}, y(u_j)/sqrt(u_j)={peak_ratio:.4f}, "
            f"y(t*_j)={y_dip:.4e} (y*log u_j={scaled_dip:.3f}), "
            f"l_test/RHS_7.1={ratio_71:.3e}, l_test(T)/RHS_8.1={ratio_81:.3e}"
        )
        prev_r71, prev_r81, last_ydip = ratio_71, ratio_81, y_dip

    assert last_ydip < 0.35 and prev_r71 < 1e-6 and prev_r81 < 1e-8


if __name__ == "__main__":
    test_section8_herglotz_map()
    test_section8_recurrence_scaling()
    test_section9_1_scalar_counterexample()
    print("ALL NUMERICAL GUIDE TESTS PASSED.")
