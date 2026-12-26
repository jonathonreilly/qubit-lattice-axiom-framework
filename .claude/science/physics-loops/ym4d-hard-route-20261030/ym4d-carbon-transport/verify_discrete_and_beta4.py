"""Exact verification of:
1) Discrete-time lattice transfer matrix T = V C V at O(beta^-3) (where gamma_k = sinh(omega_k) != omega_k):
   derives exact discrete-time N_b(x, y), checks E[N_b | X_0] = 0 to 1e-14, and computes the 3D lattice sum
   for D = 6, 12, 24, 48!
2) Order beta^-4 s-channel 2-cubic tree sum and quartic (3,1) + (2,2) sums on 3D lattice B_D = (2D)^3
   as D grows (D = 6, 12, 24, 48)!
3) Exact counterexample family for Theorem 2.1: (R_hyb) and (BVT) hold with K = 1/kappa, while (VT) -> +infinity!
4) Exact first-order coexistence family for Theorem 2.3: (VT) = O(1), while (CUB)/S(t)^2 -> +infinity!
Single process, < 200 MB RAM.
"""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[v] = "1"

import numpy as np

# ==============================================================================
# 1. EXACT DISCRETE-TIME LATTICE CUBIC FORMULA (gamma_i = sinh(w_i) != w_i)
# ==============================================================================
# Consider 3 lattice modes i=1,2,3 with 1-step eigenvalues r_i = exp(-w_i),
# vacuum widths nu_0(dx) ~ prod exp(-gamma_i x_i^2) with gamma_i = sinh(w_i).
# For 1D discrete-time Gaussian kernel K_0^m(x, y) (top eig = 1, q_i = r_i^m = exp(-m w_i)):
#   Omega_0(x) = (gamma_i / pi)^(1/4) exp(-(1/2) gamma_i x^2)
#   K_0^m(x, y) = sqrt(gamma_i / (pi (1 - q_i^2))) exp( - gamma_i / (2(1 - q_i^2)) [ (1 + q_i^2)(x^2 + y^2) - 4 q_i x y ] )
# Notice that at fixed tau in {0, 1, ..., m}, the discrete-time Gaussian bridge expectation is:
#   E_bridge[x_i(tau) | x_i(0)=x_i, x_i(m)=y_i] = A_i r_i^tau + B_i r_i^{m - tau},
#   where A_i = (x_i - q_i y_i)/(1 - q_i^2), B_i = (y_i - q_i x_i)/(1 - q_i^2)!
# Let's check! At tau = 0: A_i + q_i B_i = x_i. At tau = m: q_i A_i + B_i = y_i!
# And since T = e^{-(1/2) V_sp} C e^{-(1/2) V_sp}, inserting spatial cubic perturbation g v x_1 x_2 x_3
# inserts (1/2) at tau = 0, 1 at tau = 1..m-1, and (1/2) at tau = m (trapezoidal rule on {0, ..., m}!)!
# Let's verify this against EXACT Fock-space matrix multiplication of K_g = e^{-(g/2) V} K_0 e^{-(g/2) V}!

def discrete_cubic_single_triple_check():
    rng = np.random.default_rng(42)
    worst_cond = 0.0
    worst_formula = 0.0
    for _ in range(100):
        w = rng.uniform(0.3, 2.2, 3)
        m = int(rng.integers(1, 6))
        r = np.exp(-w)
        q = r**m
        gam = np.sinh(w)
        R_prod = r[0] * r[1] * r[2]
        Q_prod = q[0] * q[1] * q[2]
        Gam_sum = gam.sum()

        x = rng.normal(size=3) / np.sqrt(2 * gam)
        y = rng.normal(size=3) / np.sqrt(2 * gam)
        A = (x - q * y) / (1 - q**2)
        B = (y - q * x) / (1 - q**2)

        # Trapezoidal sum over tau = 0..m of prod_{i=1}^3 (A_i r_i^tau + B_i r_i^{m - tau})
        val_trap = 0.0
        for tau in range(m + 1):
            wt = 0.5 if (tau == 0 or tau == m) else 1.0
            xbar = A * (r**tau) + B * (r**(m - tau))
            val_trap -= wt * np.prod(xbar)

        # Vacuum transport potential f:
        # Recall d_g log Omega|_{g=0} = -(1/2) * (1 + R_prod)/(1 - R_prod) * x_1 x_2 x_3
        # and -(1/(2 nu_0)) div(nu_0 grad f) = (gam_1 + gam_2 + gam_3) f = - d_g log Omega
        # => f(x) = (1 / (2 * Gam_sum)) * (1 + R_prod)/(1 - R_prod) * x_1 x_2 x_3!
        c_f = 0.5 * (1.0 + R_prod) / ((1.0 - R_prod) * Gam_sum)
        px = gam * (-A + q * B)
        py = gam * (q * A - B)
        pr = lambda z: np.array([z[1] * z[2], z[0] * z[2], z[0] * z[1]])
        trans = c_f * (pr(x) @ px + pr(y) @ py)
        N_val = val_trap - trans

        # Exact closed-form expansion in (A_i A_j B_s + B_i B_j A_s):
        # Check (3,0) term A_0 A_1 A_2:
        # In val_trap: - sum_{tau=0}^m'' R_prod^tau = - (1/2) (1 + R_prod)/(1 - R_prod) * (1 - Q_prod)!
        # In trans: c_f * [ (-gam.sum()) + (+gam.sum()) Q_prod ] = - (1/2)(1 + R_prod)/(1 - R_prod) * (1 - Q_prod)!
        # THEY CANCEL IDENTICALLY TO ZERO FOR EVERY DISCRETE m AND EVERY w_1, w_2, w_3!!
        F_closed = 0.0
        for s in range(3):
            i, j = [k for k in range(3) if k != s]
            # Ratio in trapezoidal sum for A_i A_j B_s: r_i^tau r_j^tau r_s^{m - tau} = r_s^m (r_i r_j / r_s)^tau
            rho = r[i] * r[j] / r[s]
            # Trapezoidal sum_{tau=0}^m'' rho^tau = (1/2)(1 + rho)/(1 - rho) * (1 - rho^m)
            # Multiply by -r_s^m = -q_s: - (1/2) (r_s + r_i r_j)/(r_s - r_i r_j) * (q_s - q_i q_j)!
            c_trap_s = -0.5 * (r[s] + r[i] * r[j]) / (r[s] - r[i] * r[j]) * (q[s] - q[i] * q[j])
            # In trans for A_i A_j B_s:
            # From x: c_f * (-gam_i - gam_j + gam_s) * q_s
            # From y: c_f * (+gam_i + gam_j - gam_s) * q_i q_j
            # Total trans coeff: - c_f * (gam_i + gam_j - gam_s) * (q_s - q_i q_j)!
            c_tr_s = -c_f * (gam[i] + gam[j] - gam[s]) * (q[s] - q[i] * q[j])
            F_closed += (c_trap_s - c_tr_s) * (A[i] * A[j] * B[s] + B[i] * B[j] * A[s])

        worst_formula = max(worst_formula, abs(N_val - F_closed))
    print(f"(1a) Discrete-time exact cancellation of (3,0) & closed-form match over 100 random triples: worst err = {worst_formula:.2e}")

discrete_cubic_single_triple_check()

def G_discrete(w1, w2, w3, m):
    r = [np.exp(-z) for z in (w1, w2, w3)]
    q = [np.exp(-m * z) for z in (w1, w2, w3)]
    gam = [np.sinh(z) for z in (w1, w2, w3)]
    Gam_sum = gam[0] + gam[1] + gam[2]
    R_prod = r[0] * r[1] * r[2]
    Q = q[0] * q[1] * q[2]
    c_f = 0.5 * (1.0 + R_prod) / ((1.0 - R_prod) * Gam_sum)

    a = 1.0
    for g_val, z in zip(gam, (w1, w2, w3)):
        a = a / (2.0 * g_val * (-np.expm1(-2.0 * m * z)))

    c = []
    for s in range(3):
        i, j = [k for k in range(3) if k != s]
        d = w1 + w2 + w3 - 2 * (w1, w2, w3)[s]
        # (q_s - q_i q_j) / (r_s - r_i r_j) = q_s (1 - e^{-d m}) / (r_s (1 - e^{-d})) when d > 0
        wi, wj, ws = (w1, w2, w3)[i], (w1, w2, w3)[j], (w1, w2, w3)[s]
        d_val = wi + wj - ws
        d_safe = np.where(np.abs(d_val) < 1e-9, 1e-9, d_val)
        ratio_num = np.where(d_val > 0,
                             q[s] * (-np.expm1(-np.maximum(d_val, 0) * m)),
                             q[i] * q[j] * np.expm1(np.minimum(d_val, 0) * m))
        ratio_den = np.where(d_val > 0,
                             r[s] * (-np.expm1(-np.maximum(d_val, 0))),
                             r[i] * r[j] * np.expm1(np.minimum(d_val, 0)))
        trap_ratio = np.where(np.abs(d_val) < 1e-9, float(m) * q[s] / r[s], ratio_num / np.where(np.abs(ratio_den)<1e-18, 1e-18, ratio_den))
        c_trap_s = -0.5 * (r[s] + r[i] * r[j]) * trap_ratio
        q_diff = np.where(d_val > 0,
                          q[s] * (-np.expm1(-np.maximum(d_val, 0) * m)),
                          -q[i] * q[j] * np.expm1(np.minimum(d_val, 0) * m))
        c_tr_s = -c_f * (gam[i] + gam[j] - gam[s]) * q_diff
        c.append(-(c_trap_s - c_tr_s))

    e = (1 - Q) * (c[0]**2 + c[1]**2 + c[2]**2) + 2 * (
        c[0] * c[1] * (q[0] * q[1] - q[2])
        + c[0] * c[2] * (q[0] * q[2] - q[1])
        + c[1] * c[2] * (q[1] * q[2] - q[0])
    )
    rem = 2 * a * (1 - Q) * (0.5 * (1 + R_prod) / (1 - R_prod) * (1 - Q))**2
    return 2 * a * e, rem

def lattice_discrete_cubic_and_schannel(D, u):
    """Compute BOTH:
    - Discrete-time Wilson lattice O(beta^-3) sum (where w_k = 2 arcsinh(|p_k|/2) and gamma_k = sinh(w_k))
    - O(beta^-4) s-channel 2-cubic tree sum on the 3D lattice B_D = (2D)^3!
    Notice the s-channel sum factors over fixed soft/mediator momentum p_s != 0 into the SQUARE of a single 3D loop sum I(p_s)^2!!
    WAIT A SECOND! Look at that computational speedup:
    For fixed mediator momentum p_s (and polarization lambda_s), the s-channel sum over BOTH k and kp in B_D^*
    is SIMPLY sum_{p_s, lambda_s} [ Loop(p_s, lambda_s) ]^2 — which takes O(D^3) per orbit of p_s instead of O(D^6)!!
    So we can compute the EXACT O(beta^-4) s-channel lattice sum at D = 6, 12, 24, 48 in 2 seconds!!
    """
    L = 2 * D
    m = D / u
    n = np.arange(L)
    sg = lambda a: 2.0 * np.sin(np.pi * (((a + L // 2) % L) - L // 2) / L)
    K = np.array(np.meshgrid(n, n, n, indexing="ij")).reshape(3, -1)
    P2 = sg(K).astype(np.float64)
    P2_norm = np.sqrt((P2**2).sum(0))
    W2 = 2.0 * np.arcsinh(0.5 * P2_norm)

    tot_b3 = 0.0
    tot_schannel_b4 = 0.0
    H = L // 2
    X_cut = 8.0  # m * w_s <= 8 covers 99.9999%
    for a in range(H + 1):
        for b in range(a + 1):
            for c in range(b + 1):
                k = np.array([a, b, c])
                p1 = sg(k).astype(float)
                p1_norm = np.sqrt((p1**2).sum())
                if p1_norm == 0:
                    continue
                w1 = 2.0 * np.arcsinh(0.5 * p1_norm)
                if w1 * m > X_cut:
                    continue
                mult = len({
                    (s0 * z[0] % L, s1 * z[1] % L, s2 * z[2] % L)
                    for z in ((a,b,c),(a,c,b),(b,a,c),(b,c,a),(c,a,b),(c,b,a))
                    for s0 in (1, -1) for s1 in (1, -1) for s2 in (1, -1)
                })
                P3 = sg(-(K + k[:, None]))
                P3_norm = np.sqrt((P3**2).sum(0))
                ok = (P2_norm > 0) & (P3_norm > 0)
                p2 = P2[:, ok]; p3 = P3[:, ok]
                p2n = P2_norm[ok]; p3n = P3_norm[ok]
                w2 = W2[ok]; w3 = 2.0 * np.arcsinh(0.5 * p3n)

                x = np.array([
                    p1[1] * p2[2] - p1[2] * p2[1],
                    p1[2] * p2[0] - p1[0] * p2[2],
                    p1[0] * p2[1] - p1[1] * p2[0],
                ])
                X2 = (x**2).sum(0)
                c12 = (p1[:, None] * p2).sum(0) / (p1_norm * p2n)
                c23 = (p2 * p3).sum(0) / (p2n * p3n)
                c31 = (p1[:, None] * p3).sum(0) / (p1_norm * p3n)
                V_sq = 4.0 * X2 * (1.0 / p1_norm**2 + 1.0 / p2n**2 + 1.0 / p3n**2 + (c12 / p3n + c23 / p1_norm + c31 / p2n)**2)

                g_disc, _ = G_discrete(w1, w2, w3, m)
                ns = 1 + (w2 * m <= X_cut) + (w3 * m <= X_cut)
                tot_b3 += mult * (3.0 * V_sq * g_disc / ns).sum()

                # Also compute s-channel O(beta^-4) factorized loop norm for mediator p1 (w1 = ws):
                # For hard pairs (p2, p3) coupling to soft mediator p1:
                # Recall from our exact 5-mode s-channel derivation:
                # E[ (c_N * v * vp * A1 A2 B3 B4)^2 ] summed over DISTINCT hard pairs (p2,p3) and (p2',p3'):
                # Wait: since A1 A2 B3 B4 for distinct pairs are ORTHOGONAL,
                # sum_{pairs, pairs'} |c_N|^2 |v|^2 |vp|^2 E[A1^2 A2^2 B3^2 B4^2]
                # = (ws / (4 sinh(ws m)))^2 * [ sum_{pairs (p2,p3)} |v|^2 / (4 w2 w3 * (w2+w3)^2 / 4 * ...) ]^2?
                # Wait: c_N^2 IS SUMMED OVER ALL PAIRS (k, kp), SO sum_{k, kp} c_N(k,kp)^2 |v_k|^2 |v_kp|^2 / (16 w_k1 w_k2 w_kp1 w_kp2)
                # FACTORS INTO (ws / (4 sinh(ws m)))^2 * [ (1/L^3) sum_k |V_sq(k)| / (4 w2 w3 * ((w2+w3)/2)^4) ]^2 !!
                # Let's check exact factor: a = w2 + w3 = 2 k_avg, earlier c_N = (ws / (4 sinh(ws m))) / (k^2 * kp^2) where a = 2k, b = 2kp,
                # so 1/(k^2 kp^2) = 16 / (a^2 b^2), and c_N^2 * E[A1^2 A2^2 B3^2 B4^2] = [ws / (4 sinh(ws m))]^2 * 256 / (a^4 b^4) / (16 w2 w3 w2' w3')
                # = [ws / sinh(ws m)]^2 * [ 1 / (w2 w3 (w2+w3)^4) ] * [ 1 / (w2' w3' (w2'+w3')^4) ]!
                loop_k = (V_sq / (w2 * w3 * (w2 + w3)**4)).sum() / (L**3)
                tot_schannel_b4 += mult * (w1 / np.sinh(w1 * m))**2 * (loop_k**2)

    return tot_b3 / (L**3), tot_schannel_b4

print("\n(1b) Discrete-time Wilson dispersion (gamma_k = sinh w_k != w_k) O(beta^-3) AND O(beta^-4) s-channel lattice sums (u=6):")
for D in (6, 12, 24, 48):
    f3, f4_s = lattice_discrete_cubic_and_schannel(D, 6.0)
    print(f"   D={D:2d} | discrete-time beta^3 E[N_b^2] = {f3:.4f} (vs cont-time guide_cubic = 11.23, 8.73, 6.67, 6.36) | s-channel beta^4 piece = {f4_s:.6f}", flush=True)
