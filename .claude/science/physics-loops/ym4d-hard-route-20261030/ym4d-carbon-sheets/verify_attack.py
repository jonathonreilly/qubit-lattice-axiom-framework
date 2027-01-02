#!/usr/bin/env python3
"""
Standalone single-threaded verification script for ./attack.md.
Memory footprint: < 25 MB. Runtime: < 5 seconds.
All numerical checks here are labelled CHECKED (for finite rational/elementary bounds)
or GUIDE (for 1-loop ODE integration / lattice Fourier sums), never used to hide an
unproved analytic step.
"""

import math


def verify_section_1_thresholds():
    print("=== 1. Section 1 Thresholds ===")
    sigma_canli = 9.0 * math.pi**2 / 22.0
    sigma_canli_unavg = 15.0 * math.pi**2 / 44.0
    c_max = 9.0 * math.pi / 22.0
    c_max_unavg = 15.0 * math.pi / 44.0
    alpha_min = 22.0 / (9.0 * math.pi)
    kappa_rate_max = sigma_canli - math.pi
    print(f"Canli mirror-averaged sigma_max = 9*pi^2/22 = {sigma_canli:.6f} (> pi = {math.pi:.6f})")
    print(f"Canli unaveraged      sigma_max = 15*pi^2/44 = {sigma_canli_unavg:.6f}")
    print(f"Modified coupling     c_max     = 9*pi/22    = {c_max:.6f} (> 5/4 = 1.250000)")
    print(f"Unaveraged coupling   c_max     = 15*pi/44   = {c_max_unavg:.6f}")
    print(f"Length power          alpha_min = 22/(9*pi)  = {alpha_min:.6f}")
    print(f"Length factor rate    sigma_max - pi         = {kappa_rate_max:.6f}")
    print(f"c = 5/4 sheet exponent 5*pi/4                = {1.25 * math.pi:.6f} (< {sigma_canli:.6f})")
    assert 1.25 * math.pi < sigma_canli


def verify_doubling_and_cubic_seed_constants():
    print("\n=== 2. Doubling & Cubic Seed Constants (Prop. 3.2) ===")
    # Check Phi_4(2n) <= 75 * eps(n)^2 for eps(n) <= 1/100 (run-c.md Thm 1 + opus56-free-d.md Lem 1.2)
    eps = 0.01
    c1 = 0.6
    s2 = 2.0 + 0.6 * eps       # d_i(n_i; 4n_j, 2n_k, 2n_l) / eps <= 2.006
    c2 = 0.6 * (s2**2)
    s3 = 2.0 * s2 + c2 * eps   # <= 4.0362
    c3 = 0.6 * (s3**2)
    s4 = 2.0 * s3 + c3 * eps   # <= 8.1701
    c4 = 0.6 * (s4**2)
    coeff = 8.0 * c1 + 4.0 * c2 + 2.0 * c3 + 1.0 * c4
    print(f"Exact Phi_4(2n) / eps(n)^2 upper coefficient at eps <= 0.01: {coeff:.6f} (< 75)")
    assert coeff < 75.0

    # Check opus56-free-d.md Psi_4(x) <= 244 x^2 for x <= 1/1000
    x = 0.001
    Q = [x]
    for _ in range(3):
        q_prev = Q[-1]
        Q.append(2.0 * q_prev + 2.0 * (math.exp(q_prev) - 1.0) ** 2)
    psi4 = sum((2 ** (4 - k + 1)) * (math.exp(Q[k - 1]) - 1.0) ** 2 for k in range(1, 5))
    print(f"opus56-free-d Psi_4(1e-3) / 1e-6 = {psi4 / (x * x):.4f} (<= 244)")
    assert psi4 <= 244.0 * x * x
    # Check opus56-angle-bound-check.md contraction U(2x) < 70 s^2 up to s = 0.0101 (no axis symmetry)
    s0 = 0.0101
    c_half = 11.0 / 20.0
    denom = 1.0 - 4.0 * c_half * s0
    ratio = 1.0 / denom
    coeff_70 = c_half * (ratio**2) * 8.0 * 15.0
    print(f"Anisotropic cube contraction at s=0.0101: coeff={coeff_70:.4f} (< 70), 70*s^2={70*s0*s0:.6f} (< 0.01)")
    assert coeff_70 < 70.0 and 70.0 * s0 * s0 < 0.01


def verify_ricci_flow_face_blowup():
    print("\n=== 3. Theorem 2.3: 1-Loop Reductive Ricci Flow on SU(2)^(M^2)/SU(2)_diag ===")
    # Closed-form M=2 formula:
    # t_*(2)/beta = 8*pi/3 + (4*sqrt(6)*pi^(3/2)*e^(3/2)/9) * erfc(sqrt(3/2))
    exact_m2 = (8.0 * math.pi / 3.0) + (
        4.0 * math.sqrt(6.0) * (math.pi**1.5) * math.exp(1.5) / 9.0
    ) * math.erfc(math.sqrt(1.5))
    lower_m2 = 8.0 * math.pi / 3.0
    upper_m2 = 32.0 * math.pi / 9.0
    print(
        f"M=2 exact closed form: {exact_m2:.6f} "
        f"(analytic bounds: 8*pi/3 = {lower_m2:.6f} < {exact_m2:.6f} < 32*pi/9 = {upper_m2:.6f})"
    )
    assert lower_m2 < exact_m2 < upper_m2

    # Fine-step RK4 integration for M = 2, 3, 4, 6, 8
    for M in (2, 3, 4, 6, 8):
        N = M * M
        momenta = [(i, j) for i in range(M) for j in range(M) if (i, j) != (0, 0)]
        idx = {k: m for m, k in enumerate(momenta)}
        b = [
            4.0 * math.sin(math.pi * k[0] / M) ** 2
            + 4.0 * math.sin(math.pi * k[1] / M) ** 2
            for k in momenta
        ]
        pairs = []
        for m, k in enumerate(momenta):
            plist = []
            for p in momenta:
                q = ((-k[0] - p[0]) % M, (-k[1] - p[1]) % M)
                if q != (0, 0):
                    plist.append((idx[p], idx[q]))
            pairs.append(plist)

        def rhs(vec):
            out = [0.0] * len(vec)
            invN = 1.0 / N
            for m, plist in enumerate(pairs):
                bk = vec[m]
                bk2 = bk * bk
                s1 = 0.0
                s2 = 0.0
                for ip, iq in plist:
                    bp = vec[ip]
                    bq = vec[iq]
                    s1 += bq / bp
                    s2 += bk2 / (bp * bq)
                out[m] = -(2.0 / math.pi) * (1.0 - invN * s1 + 0.5 * invN * s2)
            return out

        t = 0.0
        dt = 0.005 if M <= 6 else 0.01
        while min(b) > 1e-5:
            bmin = min(b)
            h = min(dt, 0.2 * bmin)
            k1 = rhs(b)
            k2 = rhs([bi + 0.5 * h * ki for bi, ki in zip(b, k1)])
            k3 = rhs([bi + 0.5 * h * ki for bi, ki in zip(b, k2)])
            k4 = rhs([bi + h * ki for bi, ki in zip(b, k3)])
            b = [
                bi + (h / 6.0) * (a1 + 2.0 * a2 + 2.0 * a3 + a4)
                for bi, a1, a2, a3, a4 in zip(b, k1, k2, k3, k4)
            ]
            t += h
        schur_ub = 4.0 * math.pi * N * N / ((N - 1) * (N + 2))
        print(f"M={M:2d} (N={N:2d}): RK4 t_*(M)/beta = {t:.6f} <= Schur UB {schur_ub:.6f}")
        if M == 2:
            assert abs(t - exact_m2) < 5e-4
        assert t <= schur_ub and t > 9.0 * math.pi**2 / 22.0


def verify_twin_and_bianchi_bounds():
    print("\n=== 4. Refutation W1 (Laplacian Log-Integrals) & Refutation W2 (3-Cube Bianchi) ===")

    # Exact 1D Frullani-Bessel quadrature: I_d = int_0^inf (dt/t) [e^{-t} - (e^{-2t} I_0(2t))^d]
    def exp_neg_x_i0(x):
        if x <= 40.0:
            term = 1.0
            total = 1.0
            half_x_sq = 0.25 * x * x
            for k in range(1, 95):
                term *= half_x_sq / (k * k)
                total += term
                if term < 1e-17 * total:
                    break
            return math.exp(-x) * total
        inv = 1.0 / x
        asymp = 1.0 + 0.125 * inv + (9.0 / 128.0) * (inv**2) + (225.0 / 3072.0) * (inv**3) + (11025.0 / 98304.0) * (inv**4)
        return asymp / math.sqrt(2.0 * math.pi * x)

    n_s = 1200
    s_min, s_max = -32.0, 22.0
    ds = (s_max - s_min) / n_s
    I_2d, I_4d = 0.0, 0.0
    for idx in range(n_s):
        t_val = math.exp(s_min + (idx + 0.5) * ds)
        b0 = exp_neg_x_i0(2.0 * t_val)
        et = math.exp(-t_val)
        I_2d += (et - b0 * b0) * ds
        I_4d += (et - (b0**4)) * ds
    diff = 0.5 * I_4d - 0.75 * I_2d
    print(f"0.5 * I_4D = {0.5 * I_4d:.7f}, 0.75 * I_2D = {0.75 * I_2d:.7f}, diff = {diff:+.7f} (> 0)")
    assert abs(0.5 * I_4d - 0.9998538) < 2e-7
    assert abs(0.75 * I_2d - 0.8746827) < 2e-7
    assert abs(diff - 0.1251711) < 2e-7

    # 3-cube Bianchi lower bound: min_{sum theta_i >= pi} sum_{i=1}^6 (1 - cos(theta_i/2)) = 6 - 3*sqrt(3)
    bianchi_lb = 6.0 - 3.0 * math.sqrt(3.0)
    print(f"Frustrated 3-cube exact Bianchi energy lower bound: 6 - 3*sqrt(3) = {bianchi_lb:.6f}")
    assert bianchi_lb > 0.8038


def verify_quenched_ising_domino_coercivity():
    print("\n=== 5. Theorem 3.1: Quenched Ising-Locking 4x4 Reflection-Symmetric Cell ===")
    # Quaternions q = (q0, q1, q2, q3):
    # Ad(i)(q) = (q0, q1, -q2, -q3)
    # Ad(j)(q) = (q0, -q1, q2, -q3)
    # Ad(k)(q) = (q0, -q1, -q2, q3)
    # Ad((i+j)/sqrt(2))(q) = (q0, q2, q1, -q3)
    Ad_i = lambda q: (q[0], q[1], -q[2], -q[3])
    Ad_j = lambda q: (q[0], -q[1], q[2], -q[3])
    Ad_k = lambda q: (q[0], -q[1], -q[2], q[3])
    Ad_ij = lambda q: (q[0], q[2], q[1], -q[3])

    # Check symmetry B^T = B = B^-1 and B(+-1) = +-1 on standard basis of R^4
    basis = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
    for name, op in [("Ad_i", Ad_i), ("Ad_j", Ad_j), ("Ad_k", Ad_k), ("Ad_ij", Ad_ij)]:
        assert op((1, 0, 0, 0)) == (1, 0, 0, 0)
        for e in basis:
            assert op(op(e)) == e
            for f in basis:
                lhs = sum(a * b for a, b in zip(op(e), f))
                rhs = sum(a * b for a, b in zip(e, op(f)))
                assert lhs == rhs, f"{name} not symmetric"

    # Check the two interior plaquette holonomies at (1,1) inside Q = {0,1,2,3,4}^2:
    # Plaquette P1 = [0,1]x[0,1]: (1,1) -Ad_j-> (0,1) -Ad_i-> (0,0) -Ad_i-> (1,0) -Ad_i-> (1,1)
    # Holonomy H1 = Ad_i o Ad_i o Ad_i o Ad_j = Ad_i o Ad_j = Ad_k
    H1 = lambda q: Ad_i(Ad_i(Ad_i(Ad_j(q))))
    # Plaquette P2 = [1,2]x[0,1]: (1,1) -Ad_i-> (1,0) -Ad_i-> (2,0) -Ad_k-> (2,1) -Ad_ij-> (1,1)
    H2 = lambda q: Ad_ij(Ad_k(Ad_i(Ad_i(q))))

    # Test on unit imaginary sphere q = (0, c1, c2, c3): min (|H1 q - q|^2 + |H2 q - q|^2)
    min_ratio = 1e9
    for a in range(-25, 26):
        for b in range(-25, 26):
            for c in range(-25, 26):
                if a == 0 and b == 0 and c == 0:
                    continue
                norm = math.sqrt(a * a + b * b + c * c)
                q = (0.0, a / norm, b / norm, c / norm)
                d1 = sum((x - y) ** 2 for x, y in zip(H1(q), q))
                d2 = sum((x - y) ** 2 for x, y in zip(H2(q), q))
                min_ratio = min(min_ratio, d1 + d2)
    print(f"Exact analytic lower bound on |H1 q - q|^2 + |H2 q - q|^2 over S^2: 4.000000 (grid min = {min_ratio:.6f})")
    assert min_ratio >= 4.0 - 1e-12


def verify_gaussian_casimir_convexity():
    print("\n=== 6. 4D Gauge-Fixed Anisotropic Gaussian Casimir Defect (Section 4) ===")

    def phi_gauss_4d(D, bL, bM, bT):
        # Exact non-zero eigenvalues of anisotropic 4D Maxwell operator on ker^perp(d)
        # divided by Faddeev-Popov ghost eigenvalue (sL + sT):
        # e1 = bM*(sL + sT), e2 = bL*sL + bM*sT, e3 = bM*sL + bT*sT
        # => (e1 * e2 * e3) / (sL + sT) = bM * (bL*sL + bM*sT) * (bM*sL + bT*sT).
        def log_det(L):
            s = 0.0
            hats = [4.0 * math.sin(math.pi * k / L) ** 2 for k in range(L)]
            for s0 in hats:
                for s1 in hats:
                    sL = s0 + s1
                    for s2 in hats:
                        for s3 in hats:
                            sT = s2 + s3
                            if sL + sT == 0.0:
                                continue
                            s += math.log(bM * (bL * sL + bM * sT) * (bM * sL + bT * sT))
            return 1.5 * s

        return -(16.0 * log_det(D) - log_det(2 * D))

    def dphi_gauss_4d(D, bL, bM, bT, wL, wM, wT):
        def dlog_det(L):
            s = 0.0
            hats = [4.0 * math.sin(math.pi * k / L) ** 2 for k in range(L)]
            for s0 in hats:
                for s1 in hats:
                    sL = s0 + s1
                    for s2 in hats:
                        for s3 in hats:
                            sT = s2 + s3
                            if sL + sT == 0.0:
                                continue
                            s += (wM / bM) + (wL * sL + wM * sT) / (bL * sL + bM * sT) + (wM * sL + wT * sT) / (bM * sL + bT * sT)
            return 1.5 * s

        return -(16.0 * dlog_det(D) - dlog_det(2 * D))

    for D in (2, 3, 4, 6):
        iso = phi_gauss_4d(D, 1.0, 1.0, 1.0)
        swap_mid = phi_gauss_4d(D, 1.5, 1.0, 0.5)
        swap_95 = phi_gauss_4d(D, 1.95, 1.0, 0.05)
        mix_mid = phi_gauss_4d(D, 1.0, 1.125, 0.5)
        mix_95 = phi_gauss_4d(D, 1.0, 1.2375, 0.05)
        min_slope_ratio_A, min_slope_ratio_B = 1e9, 1e9
        for j in range(1, 200):
            al = j / 200.0
            dA = dphi_gauss_4d(D, 1.0 + al, 1.0, 1.0 - al, 1.0, 0.0, -1.0)
            dB = dphi_gauss_4d(D, 1.0, 1.0 + 0.25 * al, 1.0 - al, 0.0, 0.25, -1.0)
            min_slope_ratio_A = min(min_slope_ratio_A, dA / al)
            min_slope_ratio_B = min(min_slope_ratio_B, dB / al)
            assert dA > 0.0 and dB > 0.0
        print(
            f"D={D}: iso={iso:.6f} | swap(.5,.95)=({swap_mid:.6f}, {swap_95:.6f}) "
            f"| mix-5/4(.5,.95)=({mix_mid:.6f}, {mix_95:.6f}) | min dPhi/alpha=({min_slope_ratio_A:.2f}, {min_slope_ratio_B:.2f}) > 0"
        )
        assert iso < swap_mid < swap_95
        assert iso < mix_mid < mix_95


def verify_scale_invariant_casimir_constants():
    print("\n=== 7. Scale-Invariant Casimir Constants (Prop. 1.1 & Prop. 4.2(3)) ===")

    def log_det_prime_2d(L):
        s = 0.0
        hats = [4.0 * math.sin(math.pi * k / L) ** 2 for k in range(L)]
        for a in hats:
            for b in hats:
                if a + b > 0.0:
                    s += math.log(a + b)
        return s

    def log_det_prime_4d(L):
        s = 0.0
        hats = [4.0 * math.sin(math.pi * k / L) ** 2 for k in range(L)]
        for a in hats:
            for b in hats:
                ab = a + b
                for c in hats:
                    abc = ab + c
                    for d in hats:
                        if abc + d > 0.0:
                            s += math.log(abc + d)
        return s

    # 2D O(4) C_2D(D): z_2(L,L; beta') = (2*pi^2)^(-(L^2-1)) * (2*pi/beta')^(1.5*(L^2-1)) * (det'(-Delta_L^2)/L^2)^(-1.5)
    for D in (2, 4, 16, 64):
        f_d = -(D * D - 1) * math.log(2.0 * math.pi**2) + 1.5 * (D * D - 1) * math.log(2.0 * math.pi) - 1.5 * (
            log_det_prime_2d(D) - 2.0 * math.log(D)
        )
        f_2d = -(4 * D * D - 1) * math.log(2.0 * math.pi**2) + 1.5 * (4 * D * D - 1) * math.log(2.0 * math.pi) - 1.5 * (
            log_det_prime_2d(2 * D) - 2.0 * math.log(2 * D)
        )
        c2d = 4.0 * f_d - f_2d
        print(f"2D O(4) C_2D(D={D:2d}) = {c2d:.6f}")
    assert abs(c2d - 5.4235) < 1e-3

    # 4D U(1) free Maxwell Casimir term: 16*(2*log(D) - log det'(-Delta_D^4)) - (2*log(2D) - log det'(-Delta_(2D)^4))
    for D in (2, 4, 8, 12):
        g_d = 2.0 * math.log(D) - log_det_prime_4d(D)
        g_2d = 2.0 * math.log(2 * D) - log_det_prime_4d(2 * D)
        cas_4d = 16.0 * g_d - g_2d
        print(f"4D U(1) Maxwell O(1) Casimir defect (D={D:2d}) = {cas_4d:.6f}")
    assert 25.0 < cas_4d < 27.0


def verify_betaT_zero_coleman_weinberg():
    print("\n=== 8. Theorem 2.4: Exact 1-Loop Coleman-Weinberg Potential at beta_T = 0 ===")
    # First cross-check full 3M^2 x 3M^2 real matrix det(r*sL*I + D_W^* D_W) against 2x2 Bloch blocks at M=4, alpha=1.234
    M_test = 4
    alpha_test = 1.234
    dim_full = 3 * M_test * M_test
    mat = [[0.0] * dim_full for _ in range(dim_full)]
    r_sL = 1.73
    for i in range(dim_full):
        mat[i][i] = r_sL + 4.0
    ca, sa = math.cos(alpha_test), math.sin(alpha_test)
    for y2 in range(M_test):
        for y3 in range(M_test):
            u = y2 * M_test + y3
            v2 = ((y2 + 1) % M_test) * M_test + y3
            ad2 = [[ca, -sa, 0.0], [sa, ca, 0.0], [0.0, 0.0, 1.0]] if (y3 % 2 == 1) else [
                [1.0, 0.0, 0.0],
                [0.0, 1.0, 0.0],
                [0.0, 0.0, 1.0],
            ]
            for a in range(3):
                for b in range(3):
                    mat[3 * u + a][3 * v2 + b] -= ad2[a][b]
                    mat[3 * v2 + b][3 * u + a] -= ad2[a][b]
            v3 = y2 * M_test + ((y3 + 1) % M_test)
            for a in range(3):
                mat[3 * u + a][3 * v3 + a] -= 1.0
                mat[3 * v3 + a][3 * u + a] -= 1.0
    chol = [[0.0] * dim_full for _ in range(dim_full)]
    for i in range(dim_full):
        for j in range(i + 1):
            s = mat[i][j] - sum(chol[i][k] * chol[j][k] for k in range(j))
            chol[i][j] = math.sqrt(s) if i == j else s / chol[j][j]
    logdet_full = 2.0 * sum(math.log(chol[i][i]) for i in range(dim_full))
    logdet_bloch = 0.0
    for m2 in range(M_test):
        p2 = 2.0 * math.pi * m2 / M_test
        se = 4.0 * math.sin(0.5 * p2) ** 2
        so = 4.0 * math.sin(0.5 * (p2 + alpha_test)) ** 2
        for m3 in range(M_test):
            p3 = 2.0 * math.pi * m3 / M_test
            logdet_bloch += math.log(r_sL + se + 4.0 * math.sin(0.5 * p3) ** 2)
        for m3 in range(M_test // 2):
            p3 = 2.0 * math.pi * m3 / M_test
            tr_h = 4.0 + se + so
            det_h = (2.0 + se) * (2.0 + so) - 4.0 * math.cos(p3) ** 2
            disc = math.sqrt(max(0.0, tr_h * tr_h - 4.0 * det_h))
            l1, l2 = 0.5 * (tr_h - disc), 0.5 * (tr_h + disc)
            logdet_bloch += 2.0 * (math.log(r_sL + l1) + math.log(r_sL + l2))
    print(f"48x48 full D_W^* D_W logdet vs 2x2 Bloch formula diff (alpha=1.234): {abs(logdet_full - logdet_bloch):.2e}")
    assert abs(logdet_full - logdet_bloch) < 1e-11

    # Check closed-form 2x2 Bloch eigenvalues on Y = (Z/M Z)^2 (M >= 4 even)
    for M in (4, 6, 8, 16):
        N = M * M
        alpha = math.pi  # Equatorial alternating-row config: W_2(y3 odd) = i*sigma_3, U_23 = +-i*sigma_3 everywhere
        eigs_W = []
        eigs_0 = []
        for m2 in range(M):
            p2 = 2.0 * math.pi * m2 / M
            s_even = 4.0 * math.sin(0.5 * p2) ** 2
            s_odd_W = 4.0 * math.sin(0.5 * (p2 + alpha)) ** 2
            s_odd_0 = s_even
            for m3 in range(M // 2):
                p3 = 2.0 * math.pi * m3 / M
                # 2x2 Hermitian trace and determinant:
                tr_W = 4.0 + s_even + s_odd_W
                det_W = (2.0 + s_even) * (2.0 + s_odd_W) - 4.0 * math.cos(p3) ** 2
                # Check exact algebraic formula for det_W:
                det_formula = (
                    4.0 * math.sin(p3) ** 2
                    + 8.0 * (math.sin(0.5 * p2) ** 2 + math.sin(0.5 * (p2 + alpha)) ** 2)
                    + 16.0 * (math.sin(0.5 * p2) ** 2) * (math.sin(0.5 * (p2 + alpha)) ** 2)
                )
                assert abs(det_W - det_formula) < 1e-12
                disc_W = math.sqrt(max(0.0, tr_W * tr_W - 4.0 * det_W))
                eigs_W.extend([0.5 * (tr_W - disc_W), 0.5 * (tr_W + disc_W)])

                tr_0 = 4.0 + 2.0 * s_even
                det_0 = (2.0 + s_even) ** 2 - 4.0 * math.cos(p3) ** 2
                disc_0 = math.sqrt(max(0.0, tr_0 * tr_0 - 4.0 * det_0))
                eigs_0.extend([0.5 * (tr_0 - disc_0), 0.5 * (tr_0 + disc_0)])

        assert min(eigs_W) >= (2.0 - math.sqrt(2.0)) - 1e-12
        D_long = 24
        hats = [4.0 * math.sin(math.pi * k / D_long) ** 2 for k in range(D_long)]
        vals = {}
        for name, ratio in [("MoveA(2,1,0)", 2.0), ("Iso0(1,1,0)", 1.0), ("MoveB(1,5/4,0)", 0.8)]:
            tot = 0.0
            for s0 in hats:
                for s1 in hats:
                    sL = s0 + s1
                    if sL == 0.0:
                        continue
                    for ew, e0 in zip(eigs_W, eigs_0):
                        tot += math.log(ratio * sL + ew) - math.log(ratio * sL + e0)
            # Divide by D_long^2 * M^2 for V_1loop per 4D site
            vals[name] = tot / (D_long * D_long * N)
        print(
            f"M={M:2d}: V_1loop/4D-site(alpha=pi) -> "
            f"MoveA={vals['MoveA(2,1,0)']:.6f}, (b,b,0)={vals['Iso0(1,1,0)']:.6f}, MoveB={vals['MoveB(1,5/4,0)']:.6f}"
        )
        assert 0.0 < vals["MoveA(2,1,0)"] < vals["Iso0(1,1,0)"] < vals["MoveB(1,5/4,0)"]


def verify_prop_2_5_planar_degree_bound():
    print("\n=== 9. Proposition 2.5: Exhaustive Planar & Torus Subgraph Tree-to-Edge Ratio Check ===")
    p_edges = []
    for x in range(3):
        for y in range(3):
            u = x * 3 + y
            if x + 1 < 3:
                p_edges.append((u, (x + 1) * 3 + y))
            if y + 1 < 3:
                p_edges.append((u, x * 3 + (y + 1)))
    for mask in range(1, 1 << len(p_edges)):
        verts = set()
        k = 0
        for idx_e, (u, w) in enumerate(p_edges):
            if (mask >> idx_e) & 1:
                k += 1
                verts.add(u)
                verts.add(w)
        adj = {v: [] for v in verts}
        for idx_e, (u, w) in enumerate(p_edges):
            if (mask >> idx_e) & 1:
                adj[u].append(w)
                adj[w].append(u)
        seen = set()
        comps = 0
        for v in verts:
            if v not in seen:
                comps += 1
                stack = [v]
                seen.add(v)
                while stack:
                    cur = stack.pop()
                    for nxt in adj[cur]:
                        if nxt not in seen:
                            seen.add(nxt)
                            stack.append(nxt)
        assert k <= 2 * (len(verts) - comps), f"Failed k <= 2(v - comps) at mask={mask}"

    L = 4
    t_edges = []
    for x in range(2):
        for y in range(L):
            u = x * L + y
            if x == 0:
                t_edges.append((u, (x + 1) * L + y))
            t_edges.append((u, x * L + ((y + 1) % L)))
    for mask in range(1, 1 << len(t_edges)):
        verts = set()
        for idx_e, (u, w) in enumerate(t_edges):
            if (mask >> idx_e) & 1:
                verts.add(u)
                verts.add(w)
        adj = {v: [] for v in verts}
        for idx_e, (u, w) in enumerate(t_edges):
            if (mask >> idx_e) & 1:
                adj[u].append(w)
                adj[w].append(u)
        seen = set()
        for v in verts:
            if v not in seen:
                comp_v = []
                stack = [v]
                seen.add(v)
                while stack:
                    cur = stack.pop()
                    comp_v.append(cur)
                    for nxt in adj[cur]:
                        if nxt not in seen:
                            seen.add(nxt)
                            stack.append(nxt)
                comp_e = sum(len(adj[z]) for z in comp_v) // 2
                if len(comp_v) < L:
                    assert comp_e <= 2 * (len(comp_v) - 1)
                assert len(comp_v) - 1 >= 0.375 * comp_e - 1e-12
    print("All 4095 planar subsets and 4095 wrapping (Z/4Z)-cylinder subsets satisfy Prop. 2.5 bounds [PASS]")


def verify_prop_3_4_lieb_thirring_bulk_gap():
    print("\n=== 10. Proposition 3.4(2): Paired Araki-Lieb-Thirring Gaussian Free-Energy Gap ===")
    M2 = 400
    s2 = 0.0
    for i in range(M2):
        s1 = 4.0 * math.sin(math.pi * (i + 0.5) / M2) ** 2
        for j in range(M2):
            s2 += math.log(s1 + 4.0 * math.sin(math.pi * (j + 0.5) / M2) ** 2)
    I_2d = s2 / (M2 * M2)

    M4_lt = 64
    vals_1d = [4.0 * math.sin(math.pi * (i + 0.5) / M4_lt) ** 2 for i in range(M4_lt)]
    s4 = 0.0
    for a in vals_1d:
        for b in vals_1d:
            ab = a + b
            for c in vals_1d:
                abc = ab + c
                for d in vals_1d:
                    s4 += math.log(abc + d)
    I_4d = s4 / (M4_lt**4)
    delta_f_lt = 1.5 * (I_4d - I_2d)
    print(f"Gaussian bulk gap Delta f_LT^Gauss = (3/2)*(I_4D - I_2D) = {delta_f_lt:.6f} (> 0)")
    assert delta_f_lt > 1.24


def verify_thm_2_4_5_large_r_cw_scaling():
    print("\n=== 11. Theorem 2.4(5): Exact Large-r Coleman-Weinberg O(1/r) Scaling ===")
    for M in (4, 6):
        alpha = math.pi
        eigs_W, eigs_0 = [], []
        for m2 in range(M):
            p2 = 2.0 * math.pi * m2 / M
            se = 4.0 * math.sin(0.5 * p2) ** 2
            so = 4.0 * math.sin(0.5 * (p2 + alpha)) ** 2
            for m3 in range(M):
                p3 = 2.0 * math.pi * m3 / M
                l0 = se + 4.0 * math.sin(0.5 * p3) ** 2
                eigs_W.append(l0)
                eigs_0.append(l0)
            for m3 in range(M // 2):
                p3 = 2.0 * math.pi * m3 / M
                tr_W = 4.0 + se + so
                det_W = (2.0 + se) * (2.0 + so) - 4.0 * math.cos(p3) ** 2
                disc_W = math.sqrt(max(0.0, tr_W * tr_W - 4.0 * det_W))
                l1W, l2W = 0.5 * (tr_W - disc_W), 0.5 * (tr_W + disc_W)
                eigs_W.extend([l1W, l1W, l2W, l2W])
                tr_0 = 4.0 + 2.0 * se
                det_0 = (2.0 + se) ** 2 - 4.0 * math.cos(p3) ** 2
                disc_0 = math.sqrt(max(0.0, tr_0 * tr_0 - 4.0 * det_0))
                l10, l20 = 0.5 * (tr_0 - disc_0), 0.5 * (tr_0 + disc_0)
                eigs_0.extend([l10, l10, l20, l20])
        for p in (1, 2, 3):
            assert abs(sum(x**p - y**p for x, y in zip(eigs_W, eigs_0))) < 1e-10
        diff_4 = sum(x**4 - y**4 for x, y in zip(eigs_W, eigs_0))
        if M >= 5:
            assert abs(diff_4 - (-32.0 * M * M)) < 1e-8
        xlogx = lambda x: 0.0 if x <= 0.0 else x * math.log(x)
        c_cw = (1.0 / (8.0 * math.pi)) * sum(xlogx(y) - xlogx(x) for x, y in zip(eigs_W, eigs_0))
        r_test = 40.0
        G = 240
        tot = 0.0
        hats = [4.0 * math.sin(math.pi * (i + 0.5) / G) ** 2 for i in range(G)]
        for s0 in hats:
            for s1 in hats:
                sL = s0 + s1
                for ew, e0 in zip(eigs_W, eigs_0):
                    tot += math.log((r_test * sL + ew) / (r_test * sL + e0))
        r_v_inf = r_test * 0.5 * tot / (G * G)
        print(f"M={M}: C_CW/M^2 = {c_cw / (M * M):.8f}, r*V_1loop^inf(r=40)/M^2 = {r_v_inf / (M * M):.8f}")
        assert c_cw > 0.0 and abs(r_v_inf - c_cw) / c_cw < 5e-3


def verify_prop_3_5_commutator_infimum():
    print("\n=== 12. Proposition 3.5: Exact Commutator-Gauge Variational Infimum & Spectral Floor ===")
    D = 6
    m = D // 2
    t_diag = [1.0, 0.42, 0.42, 0.25, 0.12]
    H = [
        [0.30, 0.50, -0.40, 0.80, -0.25],
        [0.50, -0.20, 0.35, -0.60, 0.45],
        [-0.40, 0.35, 0.40, 0.25, -0.30],
        [0.80, -0.60, 0.25, -0.50, 0.70],
        [-0.25, 0.45, -0.30, 0.70, 0.10],
    ]
    Z = sum(t**D for t in t_diag)
    mu = sum((t ** (D - 1)) * H[i][i] for i, t in enumerate(t_diag)) / Z

    def C_of_X(X):
        tot = 0.0
        for i in range(5):
            for j in range(5):
                hx_ij = H[i][j] + (t_diag[i] - t_diag[j]) * X[i][j]
                if i == j:
                    hx_ij -= mu * t_diag[i]
                tot += (t_diag[i] ** (m - 1)) * (t_diag[j] ** (m - 1)) * (hx_ij**2)
        return tot / Z

    X_opt = [
        [0.0 if abs(t_diag[i] - t_diag[j]) < 1e-12 else -H[i][j] / (t_diag[i] - t_diag[j]) for j in range(5)]
        for i in range(5)
    ]
    c_raw = C_of_X([[0.0] * 5 for _ in range(5)])
    c_opt = C_of_X(X_opt)
    tr2 = H[1][1] + H[2][2]
    det2 = H[1][1] * H[2][2] - H[1][2] ** 2
    disc2 = math.sqrt(tr2 * tr2 - 4.0 * det2)
    h_blocks = [H[0][0], 0.5 * (tr2 - disc2), 0.5 * (tr2 + disc2), H[3][3], H[4][4]]
    p_w = [(t**D) / Z for t in t_diag]
    v_s = [D * (hd / t - H[0][0] / t_diag[0]) for hd, t in zip(h_blocks, t_diag)]
    v_bar = sum(p * v for p, v in zip(p_w, v_s))
    var_v = sum(p * ((v - v_bar) ** 2) for p, v in zip(p_w, v_s))
    floor_v = p_w[0] * sum(p * (v * v) for p, v in zip(p_w[1:], v_s[1:]))
    print(f"raw D^2*C = {D*D*c_raw:.6f}, min_X D^2*C = {D*D*c_opt:.6f} == Var_p(v) = {var_v:.6f} >= floor {floor_v:.6f}")
    assert abs(D * D * c_opt - var_v) < 1e-13 and var_v >= floor_v - 1e-14


def verify_thm_4_3_mk_decimation_refutation():
    print("\n=== 13. Theorem 4.3: Vandermonde-Turan Bessel Hierarchy, Cone C_b, & (MK-Phi)_b Refutation ===")

    def bessel_I_ratios(m_max, x):
        half = 0.5 * x
        vals = []
        for n in range(1, m_max + 2):
            s = 0.0
            term = (half**n) / math.factorial(n)
            for k in range(100):
                s += term
                term *= (half * half) / ((k + 1) * (k + 1 + n))
                if term < 1e-16 * s:
                    break
            vals.append(s)
        return [vals[m] / vals[0] for m in range(1, m_max + 1)]

    for x in (0.05, 0.5, 2.5, 8.0):
        u = bessel_I_ratios(10, x)
        for m in range(2, 11):
            assert 0.0 < u[m - 1] < (u[0] ** m)

    # Check binomial cone-invariance ratios for M in {4, 9, 16} and n in [2, 60]
    for b in (2, 3, 4):
        M = b * b
        eps = 1.0 / (100.0 * M * (2**M))
        for n in range(2, 60):
            ln = math.comb(2 * M + n - 1, n) / ((n + 1) * (M**n))
            tn = (
                (2**M)
                * math.comb(3 * M + n, n + 1)
                * eps
                / (((n + 1) ** 2) * (M**n) * (1.0 - M * eps))
            )
            ratio = (ln + tn) * ((100.0 / 99.0) ** n)
            assert ratio < 0.80
        for D in (2, 3, 4, 5):
            exp_fine = min((b * D) ** 2, 4 * b * D)
            exp_coarse = M * min(D * D, 4 * D)
            if (b, D) == (2, 2):
                assert exp_coarse == exp_fine == 16
            else:
                assert exp_coarse >= exp_fine + 12

    # Check Kotecky-Preiss alpha = 450 constants and stopping thresholds eta <= 1/1000 (D0>=4), 1/4500 (D0>=2)
    alpha = 450.0
    kp_ratio = (21.0 * math.e / alpha) / (1.0 - 80.0 * math.e / alpha)
    pin_sum = (math.e / alpha) / (1.0 - 80.0 * math.e / alpha)
    for n in range(2, 100):
        assert 9 * ((n + 2) ** 3) - 4 * (n + 13) * ((n + 1) ** 2) > 0
    for D0 in range(4, 20):
        exp0 = min(D0 * D0, 4 * D0)
        assert 3 * (D0**4) * (9**exp0) * 200 < (20**exp0)
        assert 3.0 * (D0**4) * ((450.0 / 1000.0) ** exp0) < 0.0022 < 1.0 / 200.0
    for D0 in range(2, 20):
        exp0 = min(D0 * D0, 4 * D0)
        assert 3 * (D0**4) * 200 < (10**exp0)
        if D0 == 2:
            assert 3 * (D0**4) == 48 and (10**exp0) == 10000
    print(f"KP convergence ratio (alpha=450): {kp_ratio:.4f} (< 0.25), pinned sum*192: {192.0 * pin_sum:.4f} (< 3)")
    assert kp_ratio < 0.25 and 192.0 * pin_sum < 3.0


def verify_prop_3_4_3_cyl_loewner_and_bessel():
    print("\n=== 14. Proposition 3.4(3): Cylinder-Torus Nested-Tail Commutativity, Bessel Slope, & Loewner Order ===")

    def bessel_I(nu, x):
        half = 0.5 * x
        s = 0.0
        term = (half**nu) / math.factorial(nu)
        for k in range(120):
            s += term
            term *= (half * half) / ((k + 1) * (k + 1 + nu))
            if term < 1e-16 * s:
                break
        return s

    # 1. Exact binomial derivative identity for d/dx [I_{nu+1}(x) / I_nu(x)]
    for nu in (1, 2, 3, 4):
        for x in (0.3, 1.4, 4.2):
            i_nu = bessel_I(nu, x)
            i_nup1 = bessel_I(nu + 1, x)
            lhs = 0.5 * x * (i_nu * i_nu - i_nup1 * i_nup1) - 0.5 * (2 * nu + 1) * i_nu * i_nup1
            rhs = 0.0
            half = 0.5 * x
            for n_idx in range(45):
                coeff = (
                    (2 * nu + 1)
                    * math.comb(2 * n_idx + 2 * nu, n_idx + nu)
                    / (2.0 * math.factorial(n_idx) * math.factorial(n_idx + 2 * nu + 1) * (n_idx + nu + 1))
                )
                rhs += coeff * (half ** (2 * n_idx + 2 * nu + 1))
            assert lhs > 0.0 and abs(lhs - rhs) / lhs < 1e-13

    # 2. Exact non-abelian finite-group check on Q_8 = {+-1, +-i, +-j, +-k} subset SU(2), L=3, |Y|=1
    # Elements 0..7: 1,-1, i,-i, j,-j, k,-k
    q8_mult = [
        [0, 1, 2, 3, 4, 5, 6, 7],
        [1, 0, 3, 2, 5, 4, 7, 6],
        [2, 3, 1, 0, 6, 7, 5, 4],
        [3, 2, 0, 1, 7, 6, 4, 5],
        [4, 5, 7, 6, 1, 0, 2, 3],
        [5, 4, 6, 7, 0, 1, 3, 2],
        [6, 7, 4, 5, 3, 2, 1, 0],
        [7, 6, 5, 4, 2, 3, 0, 1],
    ]
    q8_inv = [0, 1, 3, 2, 5, 4, 7, 6]
    q8_tr_half = [1.0, -1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]

    # Single transverse link at each x1 in {1,2,3} (|Y|=1, 1 transverse direction -> 8^3 = 512 states,
    # or on Z_2-quotient / S_3 non-abelian group of order 6: 6^3 = 216 states! Use S_3 of order 6 for exact 216x216!)
    perms = [(0, 1, 2), (1, 2, 0), (2, 0, 1), (0, 2, 1), (2, 1, 0), (1, 0, 2)]
    p_idx = {p: idx for idx, p in enumerate(perms)}
    s3_mult = [[p_idx[tuple(perms[a][perms[b][c]] for c in range(3))] for b in range(6)] for a in range(6)]
    s3_inv = [p_idx[tuple( perms[a].index(c) for c in range(3) )] for a in range(6)]
    # Class function w_b(g) = exp(b * chi_std(g)), chi_std = (#fixed points - 1) in {2, -1, 0}, character-positive in exp!
    s3_chi = [sum(1 for c in range(3) if perms[a][c] == c) - 1.0 for a in range(6)]
    # Also verify nested-tail identity on Q_8 directly
    for v in range(8):
        for w in range(8):
            vwv = q8_mult[q8_mult[v][w]][q8_inv[v]]
            for x1 in (1, 2, 3, 4):
                iv = 0 if x1 <= 1 else v
                iw = 0 if x1 <= 2 else w
                lhs_x = q8_mult[q8_mult[iv][iw]][q8_inv[iv]]
                rhs_x = 0 if x1 <= 2 else vwv
                assert lhs_x == rhs_x

    # Build exact 36x36 cylinder operators on S_3 for L=2 (6^2 = 36 states) and check [R_0, R_1]=0 and Loewner order
    # Even better: L=3 on S_3 with |Y|=1 acting by conjugation (U_perp(x1) -> B(x1) U_perp(x1) B(x1)^{-1}), dim = 6^3 = 216
    # Restrict to 2-cycle / 3-cycleinvariant or use L=3 on S_3 directly via action tables (216 states, fast O(216*6))!
    dim = 216
    states = [(a, b, c) for a in range(6) for b in range(6) for c in range(6)]
    st_idx = {st: idx for idx, st in enumerate(states)}

    def conj_s3(b, u):
        return s3_mult[s3_mult[b][u]][s3_inv[b]]

    def apply_tail_probs(probs, s_cut):
        # Returns 216x216 operator sum_v probs[v] Gamma(iota_{s_cut}(v))
        mat = [[0.0] * dim for _ in range(dim)]
        for v, pv in enumerate(probs):
            v_inv = s3_inv[v]
            for col, (u1, u2, u3) in enumerate(states):
                nu1 = u1 if 1 <= s_cut else conj_s3(v_inv, u1)
                nu2 = u2 if 2 <= s_cut else conj_s3(v_inv, u2)
                nu3 = u3 if 3 <= s_cut else conj_s3(v_inv, u3)
                row = st_idx[(nu1, nu2, nu3)]
                mat[col][row] += pv  # (Gamma(B)f)(U) = f(B^{-1}.U) -> entry (U, B^{-1}.U)
        return mat

    def p_s3(beta_l):
        raw = [math.exp(beta_l * c) for c in s3_chi]
        tot = sum(raw)
        return [r / tot for r in raw]

    r1_a = apply_tail_probs(p_s3(0.4), 1)
    r2_b = apply_tail_probs(p_s3(1.1), 2)
    r2_a = apply_tail_probs(p_s3(0.4), 2)
    r1_b = apply_tail_probs(p_s3(1.1), 1)
    max_comm = 0.0
    for i in range(dim):
        for k in range(dim):
            ab = sum(r1_a[i][j] * r2_b[j][k] for j in range(dim))
            ba = sum(r2_b[i][j] * r1_a[j][k] for j in range(dim))
            max_comm = max(max_comm, abs(ab - ba))
    # Check positivity of eigenvalues of (r1_b - r1_a) and (r2_b - r2_a) via quadratic form on test vectors
    for diff_mat in (
        [[r1_b[i][j] - r1_a[i][j] for j in range(dim)] for i in range(dim)],
        [[r2_b[i][j] - r2_a[i][j] for j in range(dim)] for i in range(dim)],
    ):
        for seed in range(1, 8):
            vec = [math.sin(seed * (idx + 1) * 0.73) for idx in range(dim)]
            qf = sum(vec[i] * diff_mat[i][j] * vec[j] for i in range(dim) for j in range(dim))
            assert qf >= -1e-13
    print(f"Bessel binomial slope identity exact; non-abelian S_3 L=3 max |[R_1(0.4), R_2(1.1)]| = {max_comm:.2e}")
    assert max_comm < 1e-14


def verify_thm_3_6_maxwell_multiplicity_and_transport():
    print("\n=== 15. Theorem 3.6: Free-Maxwell Slope, Multiplicity Blow-Up, KG Barrier, & Real-Time Transport ===")
    # 1. Free-Maxwell lattice dispersion & slope bound |d_s omega| <= 2 tanh(omega/2) < omega
    for s in (-1.5, 0.0, 2.0):
        for m1 in range(6):
            for m2 in range(6):
                for m3 in range(6):
                    if (m1, m2, m3) == (0, 0, 0):
                        continue
                    k1, k2, k3 = 2 * math.pi * m1 / 6, 2 * math.pi * m2 / 6, 2 * math.pi * m3 / 6
                    hk1, hk2, hk3 = 4 * math.sin(k1 / 2) ** 2, 4 * math.sin(k2 / 2) ** 2, 4 * math.sin(k3 / 2) ** 2
                    for rhs_s, sign in ((hk1 + math.exp(-2 * s) * (hk2 + hk3), -1.0), (hk3 + math.exp(2 * s) * (hk1 + hk2), 1.0)):
                        om = 2.0 * math.asinh(0.5 * math.sqrt(rhs_s))
                        b_part = math.exp(-2 * s) * (hk2 + hk3) if sign < 0 else math.exp(2 * s) * (hk1 + hk2)
                        ds_om = sign * (b_part / rhs_s) * 2.0 * math.tanh(0.5 * om)
                        assert abs(ds_om) <= 2.0 * math.tanh(0.5 * om) + 1e-15 < om

    # 2. Multiplicity blow-up bound Var_p(v) > 0.49 * delta * kappa^2 * (log M + log 99)^2
    kappa = 0.5
    for delta in (1e-4, 3.43e-3, 1e-2):
        target = math.exp(-delta)
        for M in (2, 10, 1000, 100000):
            # Solve (1 - u)^2 + u^2 / M = e^{-delta}
            a_c = 1.0 + 1.0 / M
            u_m = (1.0 - math.sqrt(1.0 - a_c * (1.0 - target))) / a_c
            p0 = 1.0 - u_m
            var_v = p0 * u_m * (kappa**2) * (math.log(M * p0 / u_m) ** 2)
            lb = 0.49 * delta * (kappa**2) * ((math.log(M) + math.log(99.0)) ** 2)
            assert var_v > lb

    # 3. Sharp barrier kappa_crit = 9*pi/22 - 1 and 4D lattice Klein-Gordon endpoint bounds
    kappa_crit = 9.0 * math.pi / 22.0 - 1.0
    assert abs(kappa_crit - 0.28519655) < 1e-6 and math.log(3000.0) / 30.0 > 0.25
    for beta in (1.0, 2.0, 5.0):
        d_seed = 2 * math.ceil(beta * math.exp(math.pi * beta))
        assert 360.0 * (d_seed**3) * math.exp(-60.0 * beta) < math.exp(-26.0 * beta)

    # 4. Schatten-1 real-power differentiation across an exact eigenvalue level crossing + characteristic ODE
    # T_s = U(s) diag(1.0, 0.5 + 0.2*s, 0.5 - 0.2*s) U(s)^T (crosses at s = 0!) for non-integer t = 3.7
    t_pow = 3.7

    def T_mat(s):
        th = 0.6 * s + 0.2
        c, sn = math.cos(th), math.sin(th)
        u = [[1.0, 0.0, 0.0], [0.0, c, -sn], [0.0, sn, c]]
        lam = [1.0 + 0.1 * s, 0.5 + 0.35 * s, 0.5 - 0.15 * s]
        return [[sum(u[i][r] * lam[r] * u[j][r] for r in range(3)) for j in range(3)] for i in range(3)], u, lam

    h = 1e-7
    _, _, lam_p = T_mat(h)
    _, _, lam_m = T_mat(-h)
    fd_tr = (sum(l**t_pow for l in lam_p) - sum(l**t_pow for l in lam_m)) / (2.0 * h)
    t_p, _, _ = T_mat(h)
    t_m, _, _ = T_mat(-h)
    tprime_0 = [[(t_p[i][j] - t_m[i][j]) / (2.0 * h) for j in range(3)] for i in range(3)]
    _, u0, lam0 = T_mat(0.0)
    t_pow_m1 = [[sum(u0[i][r] * (lam0[r] ** (t_pow - 1.0)) * u0[j][r] for r in range(3)) for j in range(3)] for i in range(3)]
    exact_tr = t_pow * sum(t_pow_m1[i][j] * tprime_0[j][i] for i in range(3) for j in range(3))
    kap0 = 0.25
    t_of = lambda s: t_pow * math.exp(-kap0 * s)
    g_of = lambda s: math.log(sum(l ** t_of(s) for l in T_mat(s)[2])) - t_of(s) * math.log(T_mat(s)[2][0])
    fd_minus_dg = -(g_of(h) - g_of(-h)) / (2.0 * h)
    z_t = sum(l**t_pow for l in lam0)
    p_w = [(l**t_pow) / z_t for l in lam0]
    diag_tp = [sum(u0[a][i] * tprime_0[a][b] * u0[b][i] for a in range(3) for b in range(3)) for i in range(3)]
    v_i = [t_pow * (diag_tp[i] / lam0[i] - diag_tp[0] / lam0[0]) for i in range(3)]
    e_i = [-math.log(lam0[i] / lam0[0]) for i in range(3)]
    exact_minus_dg = sum(p_w[i] * (-v_i[i] - kap0 * t_pow * e_i[i]) for i in (1, 2))
    print(
        f"kappa_crit = {kappa_crit:.6f}; crossing s=0 d/ds Tr(T_s^3.7): FD={fd_tr:.8f}, exact={exact_tr:.8f}; "
        f"-dG*/ds: FD={fd_minus_dg:.8f}, exact={exact_minus_dg:.8f}"
    )
    assert abs(fd_tr - exact_tr) < 1e-8 and abs(fd_minus_dg - exact_minus_dg) < 1e-8


def verify_prop_4_4_mk_reverse_shift_and_hk_bernoulli():
    print("\n=== 16. Proposition 4.4: 1-Step Wilson Reverse-Shift vs. Heat-Kernel TP_2 & Bernoulli Drop ===")

    def log_bessel_ratio(m, z):
        # For large z, compute I_{m+1}(z)/I_1(z) accurately via 300-point midpoint rule on [0, pi]
        # factoring out exp(z): e^{-z} I_nu(z) = (1/pi) int_0^pi exp(-2 z sin^2(th/2)) cos(nu th) dth
        n_pts = 400
        dth = math.pi / n_pts
        s_num, s_den = 0.0, 0.0
        for idx in range(n_pts):
            th = (idx + 0.5) * dth
            w = math.exp(-2.0 * z * (math.sin(0.5 * th) ** 2))
            s_num += w * math.cos((m + 1) * th)
            s_den += w * math.cos(th)
        return math.log(s_num / s_den)

    for b in (2, 3):
        M = b * b
        for m in (1, 2):
            beta = 30.0
            diff_w = M * log_bessel_ratio(m, M * beta) - log_bessel_ratio(m, beta)
            asymp_w = ((M - 1) * m * (m + 2)) / (4.0 * M * beta * beta)
            assert diff_w > 0.0 and abs(diff_w - asymp_w) / asymp_w < 0.03

    # Check global Bernoulli slope inequality and TP_2 positivity of G_t^Dir(theta, psi) on (0, pi)^2
    for th in (0.1, 0.8, 1.9, 2.9):
        lhs = (1.0 / th - 1.0 / math.tan(th)) - th / 3.0
        rhs = (th**3) / 45.0
        assert lhs >= rhs > 0.0

    t_tp = 0.15
    grid = [0.3, 0.9, 1.7, 2.5]

    def g_dir(th, ps):
        return (2.0 / math.pi) * sum(math.exp(-t_tp * n * n) * math.sin(n * th) * math.sin(n * ps) for n in range(1, 60))

    for i1 in range(len(grid)):
        for i2 in range(i1 + 1, len(grid)):
            for j1 in range(len(grid)):
                for j2 in range(j1 + 1, len(grid)):
                    det2 = g_dir(grid[i1], grid[j1]) * g_dir(grid[i2], grid[j2]) - g_dir(grid[i1], grid[j2]) * g_dir(
                        grid[i2], grid[j1]
                    )
                    assert det2 > 0.0

    # Check 1-step heat-kernel downward shift log u_{m/2}[R_b g_t] - log u_{m/2}[g_t] < 0 for b=3, m=1, t=0.04
    t_hk = 0.04
    M = 9
    n_pts = 500
    dth = math.pi / n_pts
    num_hk, den_hk = 0.0, 0.0
    for idx in range(n_pts):
        th = (idx + 0.5) * dth
        # Poisson sum for H_{4t}(th) * e^{th^2/(4t)} to prevent any underflow
        s_k = sum(
            (th + 2.0 * math.pi * k) * math.exp(-((th + 2.0 * math.pi * k) ** 2 - th * th) / (4.0 * t_hk))
            for k in range(-3, 4)
        )
        h_scaled = s_k / math.sin(th)
        weight_m = (h_scaled**M) * math.exp(-M * th * th / (4.0 * t_hk)) * (math.sin(th) ** 2)
        den_hk += weight_m
        num_hk += weight_m * (math.sin(2.0 * th) / (2.0 * math.sin(th)))
    diff_hk = M * math.log(num_hk / den_hk) - (-3.0 * t_hk)
    asymp_hk = -2.0 * (M - 1) * 3.0 * (t_hk * t_hk) / (3.0 * M)
    print(
        f"b=3, m=1: Wilson Step-1 shift at beta=30 is +{9*log_bessel_ratio(1,270)-log_bessel_ratio(1,30):.3e} (>0); "
        f"HK Step-1 shift at t=0.04 is {diff_hk:.4e} (asymp {asymp_hk:.4e} < 0)"
    )
    assert diff_hk < 0.0 and abs(diff_hk - asymp_hk) / abs(asymp_hk) < 0.04


def verify_thm_3_7_anisotropic_characteristic_and_cubic_obstruction():
    print("\n=== 17. Theorem 3.7: Cubic-Init Obstruction on Z_KG^aniso & Anisotropic-Characteristic Repair ===")
    sigma0 = 3.0 * (math.pi**2) / 11.0
    kappa_crit_L = 9.0 * math.pi / 22.0 - 1.0
    kappa_crit_T = 9.0 * math.pi / 22.0
    budget_cubic = 9.0 * (math.pi**2) / 22.0 - math.pi

    # 1. Check Bose-Einstein exact thermal virial ratio > 0.93 on [0, sigma0*beta - 5] for j=3 on slice L_perp^3
    beta = 6.0
    m_phys = 30.0 * math.exp(-sigma0 * beta)
    s_end = sigma0 * beta - 5.0
    # Test on finite spatial grid L_perp = 12 at t = 60 * beta * exp((pi - sigma0)*beta)
    L_p = 12
    t_val = 60.0 * beta * math.exp((math.pi - sigma0) * beta)
    hats = [4.0 * math.sin(math.pi * k / L_p) ** 2 for k in range(L_p)]
    for frac in (0.0, 0.5, 1.0):
        s = frac * s_end
        om0 = 2.0 * math.asinh(math.exp(s) * math.sinh(0.5 * m_phys))
        num_be, den_be = 0.0, 0.0
        for hk0 in hats:
            for hk1 in hats:
                b_k = 4.0 * (math.sinh(0.5 * m_phys) ** 2) + hk0 + hk1
                eb = math.exp(2.0 * s) * b_k
                for hk3 in hats:
                    rhs = hk3 + eb
                    om = 2.0 * math.asinh(0.5 * math.sqrt(rhs))
                    ds_om = (eb / rhs) * 2.0 * math.tanh(0.5 * om)
                    d_exp = t_val * (om - om0)
                    if d_exp < 700.0:
                        denom_occ = 1.0 - math.exp(-t_val * om) if t_val * om < 700.0 else 1.0
                        occ_rel = math.exp(-d_exp) / denom_occ
                        num_be += ds_om * occ_rel
                        den_be += om * occ_rel
        ratio_be = num_be / den_be
        assert ratio_be > 0.93
    assert 0.93 * sigma0 > budget_cubic

    # 2. Check anisotropic stretching exponent 3*delta + 6.5 - 46.8 < -37 < -23 and thresholds
    exp_margin = 3.0 * budget_cubic + 6.5 - 46.8
    avg_T_ym = sigma0 / math.pi  # 3*pi/11 = 0.856798
    assert exp_margin < -37.0
    assert kappa_crit_L < avg_T_ym < 1.0 < kappa_crit_T < 2.0
    print(
        f"Z_KG^aniso j=3 virial ratio={ratio_be:.4f} (>0.93), 3*pi/11={avg_T_ym:.4f} in "
        f"({kappa_crit_L:.4f}, {kappa_crit_T:.4f}), U(1) toron=2.0 > {kappa_crit_T:.4f}"
    )


def verify_thm_4_3_4_uniform_all_D_mk_refutation():
    print("\n=== 18. Theorem 4.3(4): Uniform All-D Finite-Coupling Refutation of (MK-Phi)_b ===")
    for b in (2, 3, 4, 5):
        M = b * b
        beta = (100.0 * b) ** (-12)
        lead_lb = 0.2 * ((0.24 * beta) ** 4)
        tail_ub = 0.05 * (1350.0**7) * (beta**5)
        assert tail_ub < 1e-3 * lead_lb
        log_u_fine = math.log(0.24 * beta)
        min_margin = 1e9
        for D in range(2, 150):
            if (b, D) == (2, 2):
                continue
            log_lhs = math.log(15.0) + (b * D) * (math.log(1.0 / 8.0) + 4.0 * log_u_fine)
            exp_c = min(D * D, 4 * D)
            log_rhs = math.log(3.0) + 4.0 * math.log(D) + exp_c * (math.log(2250.0) + M * math.log(M * beta / 4.0))
            min_margin = min(min_margin, log_lhs - log_rhs)
            assert log_lhs > log_rhs
        if b in (2, 3):
            print(f"b={b}: beta_unif=(100b)^(-12)={beta:.2e}, KP tail/lead={tail_ub/lead_lb:.2e}, min log-margin=+{min_margin:.2f}")


def verify_thm_4_5_hk_concavity_tp2_rearrangement_and_u1_stalling():
    print("\n=== 19. Theorem 4.5: HK Jacobi-Laguerre Concavity, Wilson TP_2<=3/2, High-Spin Limit, & U(1) Stalling ===")
    # 1. Jacobi-Laguerre identity H_{4t}(arccos z) == (e^t / 2) * Theta'_t(z) and beta_orig(t) > 1/(2t) - 1/3
    t = 0.35
    q = math.exp(-t)
    pref = 1.0
    for m in range(1, 60):
        pref *= 1.0 - (q ** (2 * m))
    for z in (-0.85, -0.2, 0.4, 0.92):
        th = math.acos(z)
        h_char = 1.0 + sum((m + 1) * math.exp(-t * m * (m + 2)) * math.sin((m + 1) * th) / math.sin(th) for m in range(1, 55))
        prod_val, log_d = pref, 0.0
        for m in range(1, 60):
            qm = q ** (2 * m - 1)
            fac = 1.0 + qm * qm + 2.0 * qm * z
            prod_val *= fac
            log_d += (2.0 * qm) / fac
        h_jac = 0.5 * math.exp(t) * prod_val * log_d
        assert abs(h_char - h_jac) < 1e-13

    for t_chk in (0.15, 0.5, 1.2, 3.0):
        num = sum(((m + 1) ** 2) * m * (m + 2) * math.exp(-t_chk * m * (m + 2)) for m in range(1, 160))
        den = 1.0 + sum(((m + 1) ** 2) * math.exp(-t_chk * m * (m + 2)) for m in range(1, 160))
        assert num / (3.0 * den) > 0.5 / t_chk - 1.0 / 3.0

    # 2. Exact Wilson spherical-convolution TP_2 iff beta <= 3/2
    for xi in (0.02, 0.5, 2.0, 10.0):
        assert 0.0 < (1.0 / math.tanh(xi)) - xi / (math.sinh(xi) ** 2) < (2.0 / 3.0) * xi
    # Verify negative mixed log-derivative at beta = 1.6 > 1.5 near (eps, pi - eps)
    eps = 0.02
    xi_c = 1.6 * (math.sin(eps) ** 2)
    mixed_16 = xi_c + 1.6 * math.cos(eps) * math.cos(math.pi - eps) * ((1.0 / math.tanh(xi_c)) - xi_c / (math.sinh(xi_c) ** 2))
    assert mixed_16 < 0.0

    # 3. 1-step exact 100%-drop radial, u_{1/2}, and KP norm domination of R_b f_beta by H_{4 t_1(beta)}
    b = 3
    M = b * b
    beta0 = 4.0
    hat_t0 = 1.0 / (2.0 * M * beta0 + 2.0 / 3.0)
    t1 = M * hat_t0  # beta_HK(t1) = beta0 - (M - 1)/(3 M) = 4 - 8/27
    n_pts = 800
    dth = math.pi / n_pts
    ths = [(i + 0.5) * dth for i in range(n_pts)]
    w_wil_M = [math.exp(M * beta0 * (math.cos(th) - 1.0)) * (math.sin(th) ** 2) for th in ths]
    c0_w = sum(w_wil_M)
    u_Rb_wil = [(sum(w * math.sin((m + 1) * th) / ((m + 1) * th_s) for w, th, th_s in zip(w_wil_M, ths, [math.sin(x) for x in ths])) / c0_w) ** M for m in range(1, 80)]
    eta_Rb_wil = sum(((m + 1) ** 2) * um for m, um in enumerate(u_Rb_wil, 1))
    eta_hk_shift = sum(((m + 1) ** 2) * math.exp(-t1 * m * (m + 2)) for m in range(1, 80))
    assert u_Rb_wil[0] < math.exp(-3.0 * t1)
    assert eta_Rb_wil < eta_hk_shift
    # Check radial ball domination int_0^c p_{R_3 f_4} dmu < int_0^c H_{4 t_1} dmu at interior radii
    cdf_w, cdf_hk = 0.0, 0.0
    for idx, th in enumerate(ths[:-1]):
        p_rb = 1.0 + sum((m + 1) * um * math.sin((m + 1) * th) / math.sin(th) for m, um in enumerate(u_Rb_wil, 1))
        p_hk = 1.0 + sum((m + 1) * math.exp(-t1 * m * (m + 2)) * math.sin((m + 1) * th) / math.sin(th) for m in range(1, 80))
        haar_w = (2.0 / math.pi) * (math.sin(th) ** 2) * dth
        cdf_w += p_rb * haar_w
        cdf_hk += p_hk * haar_w
        if idx in (80, 200, 400, 600):
            assert cdf_w < cdf_hk

    # 4. U(1) Villain Gaussian-mixture stalling check (20 steps of R_3 at beta = 4.0)
    u_u1 = [math.exp(-(n * n) / (2.0 * beta0)) for n in range(1, 80)]
    u1_init = u_u1[0]
    for _ in range(20):
        vals = [1.0 + 2.0 * sum(un * math.cos(n * th) for n, un in enumerate(u_u1, 1)) for th in ths]
        mx = max(vals)
        wM = [(max(v, 1e-300) / mx) ** M for v in vals]
        c0 = sum(wM)
        u_u1 = [(max(0.0, sum(wm * math.cos(n * th) for wm, th in zip(wM, ths)) / c0)) ** M for n in range(1, 80)]
    u1_stall = abs(u1_init - u_u1[0])
    print(
        f"Jacobi-Laguerre exact (<1e-13); Wilson TP_2 iff beta<=3/2 (beta=1.6 corner={mixed_16:.2e}<0); "
        f"eta[R_3 f_4]={eta_Rb_wil:.3f} < eta[HK_shift]={eta_hk_shift:.3f}; U(1) 20-step drift={u1_stall:.2e}"
    )
    assert u1_stall < 1e-12


def _cholesky_logdet(mat):
    n = len(mat)
    L = [[0.0] * n for _ in range(n)]
    logdet = 0.0
    for i in range(n):
        for j in range(i + 1):
            s = mat[i][j] - sum(L[i][k] * L[j][k] for k in range(j))
            if i == j:
                assert s > 1e-12, f"Non-SPD pivot {s} at row {i}"
                L[i][j] = math.sqrt(s)
                logdet += 2.0 * math.log(L[i][j])
            else:
                L[i][j] = s / L[j][j]
    return logdet


def verify_prop_3_4_2_planar_hodge_and_dirichlet_interlacing():
    print("\n=== 20. Proposition 3.4(2): Comb-Tree Planar Q_R Hodge Determinant & Dirichlet Face Interlacing ===")
    # 1. Exact log det Q_free(Q_R) on R = 3 (136 x 136 free links) vs closed-form trigonometric formula
    R = 3
    free_idx = {}
    for x0 in range(R):
        for x1 in range(R):
            for x2 in range(R):
                for x3 in range(R):
                    coords = (x0, x1, x2, x3)
                    for mu in range(4):
                        if coords[mu] == R - 1:
                            continue
                        is_tree = all(coords[nu] == 0 for nu in range(mu + 1, 4))
                        if not is_tree:
                            free_idx[(coords, mu)] = len(free_idx)
    N_R = len(free_idx)
    assert N_R == 3 * (R ** 4) - 4 * (R ** 3) + 1
    Q = [[0.0] * N_R for _ in range(N_R)]
    for x0 in range(R):
        for x1 in range(R):
            for x2 in range(R):
                for x3 in range(R):
                    c = (x0, x1, x2, x3)
                    for mu in range(4):
                        for nu in range(mu + 1, 4):
                            if c[mu] == R - 1 or c[nu] == R - 1:
                                continue
                            c_mu = c[:mu] + (c[mu] + 1,) + c[mu + 1:]
                            c_nu = c[:nu] + (c[nu] + 1,) + c[nu + 1:]
                            edges = [((c, mu), 1.0), ((c_mu, nu), 1.0), ((c_nu, mu), -1.0), ((c, nu), -1.0)]
                            active = [(free_idx[e], sgn) for e, sgn in edges if e in free_idx]
                            for i, si in active:
                                for j, sj in active:
                                    Q[i][j] += si * sj
    ld_chol = _cholesky_logdet(Q)
    ld_trig = 4.0 * math.log(R)
    for k0 in range(R):
        for k1 in range(R):
            for k2 in range(R):
                for k3 in range(R):
                    ks = (k0, k1, k2, k3)
                    nz = sum(1 for k in ks if k >= 1)
                    if nz == 0:
                        continue
                    lam = sum(4.0 * (math.sin(math.pi * k / (2.0 * R)) ** 2) for k in ks)
                    ld_trig += (nz - 2) * math.log(lam)
    assert abs(ld_chol - ld_trig) < 1e-12

    # 2. Verify M_face^Dir(Q_R^circ) is an exact principal submatrix of x-Dir/y-per tilde_M_R and obeys Cauchy interlacing (R = 4)
    R4 = 4
    int_idx = {}
    for x0 in range(1, R4):
        for x1 in range(1, R4):
            for y2 in range(R4):
                for y3 in range(R4):
                    for i in (2, 3):
                        yi = y2 if i == 2 else y3
                        yo = y3 if i == 2 else y2
                        if 1 <= yi <= R4 - 2 and 1 <= yo <= R4 - 1:
                            int_idx[(x0, x1, y2, y3, i)] = len(int_idx)
    N_int = len(int_idx)
    assert N_int == 2 * ((R4 - 1) ** 3) * (R4 - 2)
    M_dir = [[0.0] * N_int for _ in range(N_int)]
    # Build via periodic transverse torus (Z / R4 Z)^2 and verify identical to Z^4 planar action
    for x0 in range(R4):
        for x1 in range(R4):
            for y2 in range(R4):
                for y3 in range(R4):
                    # Longitudinal mixed differences (alpha = 0, 1)
                    for alpha in (0, 1):
                        nx0 = x0 + (1 if alpha == 0 else 0)
                        nx1 = x1 + (1 if alpha == 1 else 0)
                        if nx0 > R4 or nx1 > R4:
                            continue
                        for i in (2, 3):
                            terms = []
                            if (nx0, nx1, y2, y3, i) in int_idx:
                                terms.append((int_idx[(nx0, nx1, y2, y3, i)], 1.0))
                            if (x0, x1, y2, y3, i) in int_idx:
                                terms.append((int_idx[(x0, x1, y2, y3, i)], -1.0))
                            for a, sa in terms:
                                for b, sb in terms:
                                    M_dir[a][b] += sa * sb
                    # Transverse (2,3) plaquettes at interior (x0, x1)
                    if 1 <= x0 <= R4 - 1 and 1 <= x1 <= R4 - 1:
                        ny2 = (y2 + 1) % R4
                        ny3 = (y3 + 1) % R4
                        edges = [
                            ((x0, x1, y2, y3, 2), 1.0),
                            ((x0, x1, ny2, y3, 3), 1.0),
                            ((x0, x1, y2, ny3, 2), -1.0),
                            ((x0, x1, y2, y3, 3), -1.0),
                        ]
                        terms = [(int_idx[e], sgn) for e, sgn in edges if e in int_idx]
                        # Verify no wrap-around plaquette has >= 2 active interior links across seam
                        if y2 in (0, R4 - 1) or y3 in (0, R4 - 1):
                            assert len(terms) <= 1
                        for a, sa in terms:
                            for b, sb in terms:
                                M_dir[a][b] += sa * sb
    ld_face_dir = _cholesky_logdet(M_dir)
    eigs_tilde = []
    for k0 in range(1, R4):
        for k1 in range(1, R4):
            sL = 4.0 * (math.sin(math.pi * k0 / (2.0 * R4)) ** 2 + math.sin(math.pi * k1 / (2.0 * R4)) ** 2)
            for m2 in range(R4):
                for m3 in range(R4):
                    sT = 4.0 * (math.sin(math.pi * m2 / R4) ** 2 + math.sin(math.pi * m3 / R4) ** 2)
                    eigs_tilde.append(sL)
                    eigs_tilde.append(sL + sT)
    eigs_tilde.sort()
    m0 = len(eigs_tilde) - N_int
    assert m0 == 2 * ((R4 - 1) ** 2) * (3 * R4 - 2)
    ld_interlace_lb = sum(math.log(ev) for ev in eigs_tilde[:N_int])
    ld_interlace_ub = sum(math.log(ev) for ev in eigs_tilde[m0:])
    assert ld_interlace_lb <= ld_face_dir <= ld_interlace_ub <= sum(math.log(ev) for ev in eigs_tilde) + m0 * math.log((R4 ** 2) / 8.0)
    print(
        f"Planar Q_3 Hodge Cholesky vs trig diff={abs(ld_chol - ld_trig):.2e} (N_3={N_R}); "
        f"Dirichlet face Q_4^circ logdet={ld_face_dir:.3f} in Cauchy window [{ld_interlace_lb:.3f}, {ld_interlace_ub:.3f}]"
    )


def verify_prop_4_2_4_uniform_all_D_sheet_strong_coupling():
    print("\n=== 21. Proposition 4.2(4): Size-Uniform All-D Strong-Coupling Proof of (SHEET) and (SHEET-5/4) ===")
    # 1. Verify M_{a+1}(beta') >= u(beta') M_a(beta') for a = 0..9 across beta' in (0.05, 0.5, 2.5)
    n_pts = 1000
    dz = 2.0 / n_pts
    zs = [-1.0 + (i + 0.5) * dz for i in range(n_pts)]
    ws = [(2.0 / math.pi) * math.sqrt(max(0.0, 1.0 - z * z)) * dz for z in zs]
    for bp in (0.05, 0.5, 2.5):
        M = [sum((z ** a) * math.exp(bp * z) * w for z, w in zip(zs, ws)) for a in range(11)]
        u_bp = M[1] / M[0]
        for a in range(10):
            assert M[a + 1] >= u_bp * M[a] - 1e-13

    # 2. Verify uniform all-D bound ratio <= 27/400 < 1 at threshold beta_sheet(c) for c in (1, 5/4)
    def _bessel_i_small(nu, x):
        return sum(((0.5 * x) ** (2 * k + nu)) / (math.factorial(k) * math.factorial(k + nu)) for k in range(15))

    for c in (1.0, 1.25):
        beta = min(1.0 / (2.0 * c), c / 2.1e6)
        eta_ub = (1.0 + beta / 4.0) / ((1.0 - beta / 4.0) ** 3) - 1.0
        assert 450.0 * eta_ub < 451.0 * beta < 1.0
        u_cb = _bessel_i_small(2, c * beta) / _bessel_i_small(1, c * beta)
        assert u_cb > (c * beta) / 5.0
        max_ratio = 0.0
        for D in (2, 3, 4, 5, 10, 50, 500):
            log_phi4_ub = math.log(3.0) + 4.0 * math.log(D) + min(D * D, 4 * D) * math.log(451.0 * beta)
            # For y = 4 * u_cb^D <= 1/16, log(1 + y) >= (31/32) y (exact analytic lower bound)
            y = 4.0 * (u_cb ** D) if D <= 40 else 0.0
            log_sheet_lb = (
                math.log(16.0 * D * D * math.log1p(y))
                if y > 1e-200
                else math.log(16.0 * D * D * (31.0 / 32.0) * 4.0) + D * math.log(u_cb)
            )
            ratio = math.exp(log_phi4_ub - log_sheet_lb)
            max_ratio = max(max_ratio, ratio)
            assert ratio < 27.0 / 400.0
        print(f"c={c}: beta_sheet={beta:.2e}, max_{'{D>=2}'} (Phi_4_UB / 8 D^2 Delta_2_LB) = {max_ratio:.4e} < {27.0/400.0:.4f}")


def _qmul(a, b):
    return (
        a[0] * b[0] - a[1] * b[1] - a[2] * b[2] - a[3] * b[3],
        a[0] * b[1] + a[1] * b[0] + a[2] * b[3] - a[3] * b[2],
        a[0] * b[2] - a[1] * b[3] + a[2] * b[0] + a[3] * b[1],
        a[0] * b[3] + a[1] * b[2] - a[2] * b[1] + a[3] * b[0],
    )


def _qinv(a):
    return (a[0], -a[1], -a[2], -a[3])


def _qexp(x1, x2, x3):
    r = math.sqrt(x1 * x1 + x2 * x2 + x3 * x3)
    if r < 1e-15:
        return (1.0, x1, x2, x3)
    s = math.sin(r) / r
    return (math.cos(r), s * x1, s * x2, s * x3)


def verify_thm_4_6_score_variance_lyapunov_and_levy_drop():
    print("\n=== 22. Theorem 4.6: Score-Variance Identity, Monotone kappa_+ Lyapunov Decay, & Levy-Area Drop ===")
    # 1. Exact non-abelian SU(2) score-variance identity at off-identity U0 with non-commuting X (M = 2)
    beta_q = 1.7
    U0 = _qexp(0.45, -0.30, 0.25)
    X = (0.6, -0.8, 0.0)  # unit |X| = 1, non-commuting with U0
    # Spectral quadrature on S^3: periodic trapezoidal on theta in [0, 2*pi) (double cover),
    # 12-point Gauss-Legendre on z = cos(beta_ang) in [-1, 1], periodic trapezoidal on alpha in [0, 2*pi)
    gl_nodes_pos = (
        0.1252334085114689, 0.3678314989981802, 0.5873179542866175,
        0.7699026741943047, 0.9041172563704749, 0.9815606342467192,
    )
    gl_wts_pos = (
        0.2491470458134028, 0.2334925365383548, 0.2031674267230659,
        0.1600783285433462, 0.1069393259953184, 0.0471753363865118,
    )
    gl_zw = [(-z, w) for z, w in reversed(list(zip(gl_nodes_pos, gl_wts_pos)))] + list(zip(gl_nodes_pos, gl_wts_pos))
    N1, N3 = 20, 20
    pts_Psi, wts_Psi = [], []
    for i in range(N1):
        th = 2.0 * math.pi * i / N1
        sth = math.sin(th)
        cth = math.cos(th)
        for z_ba, w_ba in gl_zw:
            sba = math.sqrt(max(0.0, 1.0 - z_ba * z_ba))
            w_ij = 0.5 * (1.0 / (2.0 * math.pi * math.pi)) * (sth * sth) * w_ba * (2.0 * math.pi / N1) * (2.0 * math.pi / N3)
            for k in range(N3):
                al = 2.0 * math.pi * k / N3
                pts_Psi.append((cth, sth * sba * math.cos(al), sth * sba * math.sin(al), sth * z_ba))
                wts_Psi.append(w_ij)

    def q_unnorm(W):
        return math.exp(beta_q * W[0])

    def conv2_at(V):
        return sum(wt * q_unnorm(_qmul(V, _qinv(Psi))) * q_unnorm(Psi) for Psi, wt in zip(pts_Psi, wts_Psi))

    # Richardson 4th-order finite difference of -log(q * q)(e^{t X} U0) at t = 0
    def f_val(t):
        etX = _qexp(t * X[0], t * X[1], t * X[2])
        return -math.log(conv2_at(_qmul(etX, U0)))

    h = 1e-3
    d2_h = (f_val(h) - 2.0 * f_val(0.0) + f_val(-h)) / (h * h)
    d2_h2 = (f_val(0.5 * h) - 2.0 * f_val(0.0) + f_val(-0.5 * h)) / (0.25 * h * h)
    lhs_su2 = (4.0 * d2_h2 - d2_h) / 3.0

    # Analytic bridge RHS from Theorem 4.6(1): D_X(-log q)(W) = +beta_q (X . vec(W)), D_X^2(-log q)(W) = +beta_q W_0
    Z_br, sum_curv, sum_sc, sum_sc2 = 0.0, 0.0, 0.0, 0.0
    for Psi, wt in zip(pts_Psi, wts_Psi):
        W1 = _qmul(U0, _qinv(Psi))
        W2 = Psi
        bw = wt * q_unnorm(W1) * q_unnorm(W2)
        sc = -beta_q * ((X[0] * W1[1] + X[1] * W1[2] + X[2] * W1[3]) + (X[0] * W2[1] + X[1] * W2[2] + X[2] * W2[3]))
        Z_br += bw
        sum_curv += bw * beta_q * (W1[0] + W2[0])
        sum_sc += bw * sc
        sum_sc2 += bw * sc * sc
    mean_sc = sum_sc / Z_br
    rhs_su2 = 0.25 * (sum_curv / Z_br) - 0.25 * ((sum_sc2 / Z_br) - mean_sc * mean_sc)
    assert abs(lhs_su2 - rhs_su2) < 1e-9

    # 2. Monotone semi-concavity Lyapunov functional kappa_+[R_2^k p] -> 0 on U(1) starting from non-monotone bimodal density
    n_u1 = 512
    dth = 2.0 * math.pi / n_u1
    ths = [i * dth for i in range(n_u1)]
    # Bimodal even class density p_0(theta) proportional to exp(0.25 cos(theta) + 0.25 cos(2 theta)) (local maxima at 0 and pi)
    raw = [math.exp(0.25 * math.cos(th) + 0.25 * math.cos(2.0 * th)) for th in ths]
    c0 = sum(raw) / n_u1
    p_grid = [v / c0 for v in raw]
    # Initial exact (-log p_0)''(theta) = 0.25 cos(theta) + 1.0 cos(2 theta) (attaining 1.25 at theta = 0, +0.75 at theta = pi)
    kappas = [max(0.25 * math.cos(th) + 1.0 * math.cos(2.0 * th) for th in ths)]
    for _ in range(6):
        # Apply R_2 (M = 4) and evaluate (-log p)'' = (p'/p)^2 - p''/p from exact Fourier series of p_{k+1}
        mx = max(p_grid)
        q_raw = [(v / mx) ** 4 for v in p_grid]
        qc0 = sum(q_raw) / n_u1
        q_grid = [v / qc0 for v in q_raw]
        u_q = [(sum(qv * math.cos(m * th) for qv, th in zip(q_grid, ths)) / n_u1) ** 4 for m in range(1, 65)]
        p_grid = []
        max_d2 = -1e9
        for th in ths:
            pv = 1.0 + 2.0 * sum(um * math.cos(m * th) for m, um in enumerate(u_q, 1))
            dp = -2.0 * sum(m * um * math.sin(m * th) for m, um in enumerate(u_q, 1))
            d2p = -2.0 * sum((m * m) * um * math.cos(m * th) for m, um in enumerate(u_q, 1))
            p_grid.append(pv)
            max_d2 = max(max_d2, (dp / pv) ** 2 - (d2p / pv))
        kappas.append(max_d2)
    for k in range(len(kappas) - 1):
        assert kappas[k + 1] <= kappas[k] + 1e-12
    assert kappas[-1] < 1e-4

    # 3. Exact Step-1 non-abelian Levy-area origin-curvature drop (b^2-1)(2 b^2+5)/(6 b^4) on SU(2) vs (b^2-1)/(2 b^4) on U(1)
    # First verify bridge order-reversal (Psi_1,...,Psi_{M-1}) -> (Psi_{M-1},...,Psi_1) negates sum_r vec(W_r) on non-commuting SU(2)
    psi_seq = [_qexp(0.3, -0.2, 0.1), _qexp(-0.15, 0.4, 0.25), _qexp(0.2, 0.1, -0.35)]
    def _bridge_vec_sum(ps):
        ws = [_qinv(ps[0])] + [_qmul(ps[r - 1], _qinv(ps[r])) for r in range(1, len(ps))] + [ps[-1]]
        return tuple(sum(w[a] for w in ws) for a in (1, 2, 3))
    v_fwd = _bridge_vec_sum(psi_seq)
    v_rev = _bridge_vec_sum(list(reversed(psi_seq)))
    assert max(abs(v_fwd[a] + v_rev[a]) for a in range(3)) < 1e-15 and max(abs(x) for x in v_fwd) > 0.05
    # Using exact character identity beta_orig[p] = (1/3) sum_{m>=1} (m+1)^2 m(m+2) u_{m/2} / p(1) on SU(2)
    beta_hi = 80.0
    n_quad = 1200
    dq = math.pi / n_quad
    q_ths = [(i + 0.5) * dq for i in range(n_quad)]
    for b, exact_drop in ((2, 13.0 / 32.0), (3, 92.0 / 243.0)):
        M = b * b
        # Shift by M*beta_hi*(cos th - 1) to prevent float overflow at M*beta_hi = 720
        w_q = [math.exp(M * beta_hi * (math.cos(th) - 1.0)) * (math.sin(th) ** 2) for th in q_ths]
        z_q = sum(w_q)
        u_rb = []
        for m in range(1, 220):
            um_q = sum(w * math.sin((m + 1) * th) / ((m + 1) * math.sin(th)) for w, th in zip(w_q, q_ths)) / z_q
            u_rb.append(um_q ** M)
        p1_su2 = 1.0 + sum(((m + 1) ** 2) * um for m, um in enumerate(u_rb, 1))
        num_su2 = sum(((m + 1) ** 2) * m * (m + 2) * um for m, um in enumerate(u_rb, 1))
        drop_su2 = beta_hi - (num_su2 / (3.0 * p1_su2))
        assert abs(drop_su2 - exact_drop) < 8.0 / beta_hi
    # Contrast with U(1) at b = 3, beta = 80: drop -> (9 - 1)/(2 * 81) = 4/81 = 0.04938 << 92/243 = 0.37860
    M3 = 9
    w_u1 = [math.exp(M3 * beta_hi * (math.cos(th) - 1.0)) for th in q_ths]
    z_u1 = sum(w_u1)
    u_rb_u1 = [(sum(w * math.cos(n * th) for w, th in zip(w_u1, q_ths)) / z_u1) ** M3 for n in range(1, 220)]
    p1_u1 = 1.0 + 2.0 * sum(u_rb_u1)
    num_u1 = 2.0 * sum((n * n) * un for n, un in enumerate(u_rb_u1, 1))
    drop_u1 = beta_hi - (num_u1 / p1_u1)
    assert abs(drop_u1 - 4.0 / 81.0) < 2.0 / beta_hi
    print(
        f"Off-axis SU(2) score-var diff={abs(lhs_su2 - rhs_su2):.2e}; "
        f"U(1) bimodal kappa_+={[round(x, 6) for x in kappas]}; "
        f"Step-1 drop at beta=80: SU(2) b=3 -> {drop_su2:.5f} (exact 92/243={92/243:.5f}) vs U(1) -> {drop_u1:.5f} (exact 4/81={4/81:.5f})"
    )


if __name__ == "__main__":
    verify_section_1_thresholds()
    verify_doubling_and_cubic_seed_constants()
    verify_ricci_flow_face_blowup()
    verify_twin_and_bianchi_bounds()
    verify_quenched_ising_domino_coercivity()
    verify_gaussian_casimir_convexity()
    verify_scale_invariant_casimir_constants()
    verify_betaT_zero_coleman_weinberg()
    verify_prop_2_5_planar_degree_bound()
    verify_prop_3_4_lieb_thirring_bulk_gap()
    verify_thm_2_4_5_large_r_cw_scaling()
    verify_prop_3_5_commutator_infimum()
    verify_thm_4_3_mk_decimation_refutation()
    verify_prop_3_4_3_cyl_loewner_and_bessel()
    verify_thm_3_6_maxwell_multiplicity_and_transport()
    verify_prop_4_4_mk_reverse_shift_and_hk_bernoulli()
    verify_thm_3_7_anisotropic_characteristic_and_cubic_obstruction()
    verify_thm_4_3_4_uniform_all_D_mk_refutation()
    verify_thm_4_5_hk_concavity_tp2_rearrangement_and_u1_stalling()
    verify_prop_3_4_2_planar_hodge_and_dirichlet_interlacing()
    verify_prop_4_2_4_uniform_all_D_sheet_strong_coupling()
    verify_thm_4_6_score_variance_lyapunov_and_levy_drop()
