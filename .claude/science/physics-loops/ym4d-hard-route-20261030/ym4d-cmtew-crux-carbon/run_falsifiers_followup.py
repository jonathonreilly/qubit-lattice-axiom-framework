#!/usr/bin/env python3
"""Follow-up falsifier verification fixing the two measurement bugs in run_falsifiers.py:
1. (CF-1a): Compute exact analytic matrix-jet gradient d/deps A_int(exp(eps E_i) U*)|_0
   instead of central finite differences at h_step=1e-7 (which amplified 1 ULP = 1.11e-16
   float64 roundoff by 1/(2e-7) to 5.551e-10).
2. (CF-2a,b): Explicitly test general dtheta=0 vectors (not only theta=(1,1,1,1) where cyclic
   trace cancels x_0), all 4 rough links, numerical optimization of C_fr at dtheta=0, and
   non-coplanar frame perturbations in (CF-2b) so lim_{delta->0} |A''_p|/delta^2 > 0.
3. (CF-3c): Replace truncated nmax=40 3D sum (which missed the |n|~360 thermal shell at
   mr=10000, T=r/512) by exact Jacobi-theta subordination quadrature over all Z^3, cross-checked
   against direct 3D summation at mr=10.
"""

import math
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize

from run_falsifiers import (
    I2, SIGMA1, SIGMA2, SIGMA3, su2_exp, alg_mat, adj_rot
)


def jet_exp1(v):
    return (I2, alg_mat(v))


def jet_mul1(J1, J2):
    return (J1[0] @ J2[0], J1[0] @ J2[1] + J1[1] @ J2[0])


def jet_dag1(J):
    return (J[0].conj().T, J[1].conj().T)


def followup_cf1a():
    print("=== Follow-up CF-1a: Exact Matrix-Jet Interior Gradient at phi = 0.2 ===")
    S = 2
    links = []
    link_idx = {}
    is_int_link = []
    for x1 in range(S + 1):
        for x2 in range(S + 1):
            for x3 in range(S + 1):
                for x4 in range(S + 1):
                    coords = (x1, x2, x3, x4)
                    for mu in range(4):
                        if coords[mu] < S:
                            nxt = list(coords); nxt[mu] += 1; nxt = tuple(nxt)
                            int_v1 = all(0 < c < S for c in coords)
                            int_v2 = all(0 < c < S for c in nxt)
                            link_idx[(coords, mu)] = len(links)
                            links.append((coords, mu))
                            is_int_link.append(int_v1 or int_v2)
    int_links = [i for i, f in enumerate(is_int_link) if f]
    int_plaqs = []
    for x1 in range(S + 1):
        for x2 in range(S + 1):
            for x3 in range(S + 1):
                for x4 in range(S + 1):
                    coords = (x1, x2, x3, x4)
                    for mu in range(4):
                        for nu in range(mu + 1, 4):
                            if coords[mu] < S and coords[nu] < S:
                                c_mu = list(coords); c_mu[mu] += 1; c_mu = tuple(c_mu)
                                c_nu = list(coords); c_nu[nu] += 1; c_nu = tuple(c_nu)
                                e1 = link_idx[(coords, mu)]
                                e2 = link_idx[(c_mu, nu)]
                                e3 = link_idx[(c_nu, mu)]
                                e4 = link_idx[(coords, nu)]
                                if is_int_link[e1] or is_int_link[e2] or is_int_link[e3] or is_int_link[e4]:
                                    int_plaqs.append((e1, e2, e3, e4))

    phi0 = 0.2
    U0 = [I2.copy() for _ in links]
    for idx, (coords, mu) in enumerate(links):
        if mu == 1:
            U0[idx] = su2_exp([0.0, 0.0, phi0 * coords[0]])

    grad_exact = []
    for l_idx in int_links:
        for a in range(3):
            ev = np.zeros(3); ev[a] = 1.0
            ljets = [(U_l, np.zeros((2, 2))) for U_l in U0]
            ljets[l_idx] = jet_mul1(jet_exp1(ev), (U0[l_idx], np.zeros((2, 2))))
            g = 0.0
            for (e1, e2, e3, e4) in int_plaqs:
                Jp = jet_mul1(jet_mul1(ljets[e1], ljets[e2]),
                              jet_mul1(jet_dag1(ljets[e3]), jet_dag1(ljets[e4])))
                g += -0.5 * float(np.real(np.trace(Jp[1])))
            grad_exact.append(g)
    max_g = max(abs(x) for x in grad_exact)
    print(f"Exact matrix-jet max_grad_int = {max_g:.3e}")
    return max_g < 1e-15


def followup_cf2():
    print("\n=== Follow-up CF-2: Adversarial General dtheta=0 Optimization & Non-Coplanar Scaling ===")
    rng = np.random.default_rng(243202)
    tails = [0, 1, 3, 0]
    heads = [1, 2, 2, 3]

    def eval_plaq(U_list, n_list, th_list):
        jets = []
        for k in range(4):
            A = alg_mat(th_list[k] * n_list[tails[k]])
            jets.append((U_list[k], A @ U_list[k], 0.5 * (A @ A) @ U_list[k]))

        def jmul(J1, J2):
            return (J1[0] @ J2[0], J1[0] @ J2[1] + J1[1] @ J2[0],
                    J1[0] @ J2[2] + J1[1] @ J2[1] + J1[2] @ J2[0])

        def jdag(J):
            return (J[0].conj().T, J[1].conj().T, J[2].conj().T)

        Jp = jmul(jmul(jets[0], jets[1]), jmul(jdag(jets[2]), jdag(jets[3])))
        sec = -float(np.real(np.trace(Jp[2])))
        dtheta = th_list[0] + th_list[1] - th_list[2] - th_list[3]
        th_sq = sum(t * t for t in th_list)
        dn_sq = sum(float(np.dot(adj_rot(U_list[k], n_list[heads[k]]) - n_list[tails[k]],
                                 adj_rot(U_list[k], n_list[heads[k]]) - n_list[tails[k]]))
                    for k in range(4))
        return sec, dtheta, th_sq, dn_sq

    max_c_random = 0.0
    max_excess = -1e9
    for _ in range(5000):
        U_list = [su2_exp(rng.normal(size=3) * 2.0) for _ in range(4)]
        n_list = [v / np.linalg.norm(v) for v in rng.normal(size=(4, 3))]
        t0, t1, t2 = rng.uniform(-2.0, 2.0, size=3)
        t3 = t0 + t1 - t2  # exact dtheta = 0!
        th_list = [t0, t1, t2, t3]
        sec, dth, th_sq, dn_sq = eval_plaq(U_list, n_list, th_list)
        bnd = 0.5 * (dth ** 2) + 9.0 * th_sq * dn_sq
        max_excess = max(max_excess, sec - bnd)
        if th_sq * dn_sq > 1e-12:
            max_c_random = max(max_c_random, sec / (th_sq * dn_sq))

    # Numerical maximization of sec / (th_sq * dn_sq) at dtheta = 0 from 20 random starts
    best_opt_c = max_c_random
    for _ in range(20):
        x0 = rng.normal(size=12 + 8 + 3)

        def neg_ratio(x):
            Us = [su2_exp(x[3*k : 3*k+3]) for k in range(4)]
            ns = []
            for k in range(4):
                th_s, ph_s = x[12 + 2*k], x[12 + 2*k + 1]
                ns.append(np.array([math.sin(th_s)*math.cos(ph_s),
                                    math.sin(th_s)*math.sin(ph_s),
                                    math.cos(th_s)]))
            t0, t1, t2 = x[20], x[21], x[22]
            ths = [t0, t1, t2, t0 + t1 - t2]
            sec, _, th_sq, dn_sq = eval_plaq(Us, ns, ths)
            if th_sq * dn_sq < 1e-14:
                return 0.0
            return -sec / (th_sq * dn_sq)

        res = minimize(neg_ratio, x0, method="Powell", options={"maxiter": 1500})
        best_opt_c = max(best_opt_c, -float(res.fun))

    print(f"5,000 exact dtheta=0 random tests: max C_fr = {max_c_random:.6f}, max excess over 9 = {max_excess:.3e}")
    print(f"20-start Powell adversarial optimization at dtheta=0: sup C_fr ≈ {best_opt_c:.6f} (analytic bound = 9.0)")

    # Non-coplanar delta -> 0 scaling at theta_p = pi/2, dtheta = 0 with theta = (2, -1, 0.5, 0.5)
    U_pi2 = [su2_exp([0.0, 0.0, 0.4 * math.pi]),
             su2_exp([0.0, 0.0, 0.6 * math.pi]),
             I2, I2]  # U_p = exp(i (pi/2) sigma_3), theta_p = pi/2
    th_nc = [2.0, -1.0, 0.5, 0.5]  # dtheta = 2 + (-1) - 0.5 - 0.5 = 0 (all 4 links active)
    ratios = []
    for delta in [1e-1, 1e-2, 1e-3, 1e-4]:
        n0 = np.array([0.0, 0.0, 1.0])
        n1 = np.array([math.sin(delta), 0.0, math.cos(delta)])
        n2 = np.array([0.0, 0.0, 1.0])
        n3 = np.array([0.0, math.sin(delta), math.cos(delta)])
        sec, _, th_sq, dn_sq = eval_plaq(U_pi2, [n0, n1, n2, n3], th_nc)
        ratios.append(sec / (delta ** 2))
        print(f"Non-coplanar delta={delta:.0e}: A''_p={sec:.6e}, A''_p/delta^2={sec/(delta**2):.6f}, "
              f"bound={9.0*th_sq*dn_sq:.6e}")
    return (best_opt_c <= 9.0) and (abs(ratios[-1]) > 0.05) and (abs(ratios[-1] - ratios[-2]) < 1e-2)


def jacobi_theta(t):
    """Exact 1D sum_{n in Z} exp(-pi n^2 t) using modular transformation for t < 1."""
    if t >= 1.0:
        s = 1.0
        for n in range(1, 12):
            term = math.exp(-math.pi * (n * n) * t)
            s += 2.0 * term
            if term < 1e-17:
                break
        return s
    else:
        inv_t = 1.0 / t
        s = 1.0
        for m in range(1, 12):
            term = math.exp(-math.pi * (m * m) * inv_t)
            s += 2.0 * term
            if term < 1e-17:
                break
        return s * math.sqrt(inv_t)


def exact_scalar_log_trace_excess_cube(mr, ratio_T, k_max=15):
    """Exact -sum_{n in Z^3} log(1 - exp(-T E(n))) on unit cube L=r via Jacobi-theta subordination.
    Note: exclude n=(0,0,0) ONLY if computing log(Tr(T^t)/lambda_0^t) = log(1 + theta(t))!
    Wait: for a free Bose field, the vacuum energy is E_0 = (1/2) sum_n omega_n, and the excited
    partition trace divided by lambda_0^t IS prod_{n in Z^3} (1 - exp(-T sqrt(m^2 + (2 pi n/r)^2)))^{-1}!
    (Even n=(0,0,0) has 1-particle, 2-particle, ... zero-momentum boson excitations exp(-k m T)!)
    """
    tot = 0.0
    for k in range(1, k_max + 1):
        A = k * ratio_T
        # Peak of integrand exp(-A^2/(4s) - mr^2 s) * s^{-3/2} is near s0 = A / (2 * mr)
        s0 = A / (2.0 * mr)

        def integrand(u):
            # Substitute s = s0 * exp(u), ds = s du for smooth Gaussian-like decay in u in [-15, 15]
            s = s0 * math.exp(u)
            th = jacobi_theta(4.0 * math.pi * s)
            log_val = (math.log(A) - 0.5 * math.log(4.0 * math.pi * s)
                       - (A * A) / (4.0 * s) - (mr * mr) * s + 3.0 * math.log(th))
            return math.exp(log_val)

        val, _ = quad(integrand, -12.0, 12.0, epsabs=1e-13, epsrel=1e-13, limit=200)
        tot += val / k
        if val / k < 1e-15:
            break
    return tot


def followup_cf3c():
    print("\n=== Follow-up CF-3c: Exact Z^3 Bosonic Excited Trace via Jacobi-Theta Subordination ===")
    # Cross-check at mr = 10, ratio_T = 1.0 against direct 3D grid [-20, 20]^3
    grid = np.arange(-20, 21, dtype=np.float64)
    gx, gy, gz = np.meshgrid(grid, grid, grid, indexing="ij")
    direct_10 = float(-np.sum(np.log1p(-np.exp(-np.sqrt(100.0 + (2.0*math.pi)**2 * (gx**2 + gy**2 + gz**2))))))
    exact_10 = exact_scalar_log_trace_excess_cube(10.0, 1.0)
    print(f"Cross-check mr=10, T=r: direct_grid={direct_10:.14e}, jacobi_exact={exact_10:.14e}")

    v_10 = exact_scalar_log_trace_excess_cube(10.0, 1.0 / 512.0, k_max=40)
    v_10000 = exact_scalar_log_trace_excess_cube(10000.0, 1.0 / 512.0, k_max=10)
    v_11000 = exact_scalar_log_trace_excess_cube(11000.0, 1.0 / 512.0, k_max=10)
    v_12000 = exact_scalar_log_trace_excess_cube(12000.0, 1.0 / 512.0, k_max=10)
    print(f"Aspect-512 exact log(1 + theta(r/512; r^3)) [threshold log(1.5) = {math.log(1.5):.6f}]:")
    print(f"  mr =    10: {v_10:.4f}")
    print(f"  mr = 10000: {v_10000:.6f} (> 0.405465 => FAILS aspect-512 test!)")
    print(f"  mr = 11000: {v_11000:.6f}")
    print(f"  mr = 12000: {v_12000:.6f} (< 0.405465 => PASSES aspect-512 test!)")
    return (abs(direct_10 - exact_10) < 1e-14) and (v_10000 > math.log(1.5)) and (v_12000 < math.log(1.5))


if __name__ == "__main__":
    ok1 = followup_cf1a()
    ok2 = followup_cf2()
    ok3 = followup_cf3c()
    print(f"\nFOLLOW-UP VERDICT: CF-1a={ok1}, CF-2={ok2}, CF-3c={ok3}")
    if not (ok1 and ok2 and ok3):
        raise SystemExit(1)
