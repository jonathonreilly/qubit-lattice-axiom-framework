#!/usr/bin/env python3
"""Pre-registered cheap falsifiers CF-1, CF-2, CF-3 for Row 2432 (SU(2) mass gap probe).

Runs under nice, single BLAS thread, < 2 GB memory, no host names printed.
Guide / falsifier computation only (never substituted for an analytic or Lean proof step).
"""

import math
import numpy as np
from scipy.special import i1e

I2 = np.eye(2, dtype=np.complex128)
SIGMA1 = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=np.complex128)
SIGMA2 = np.array([[0.0, -1.0j], [1.0j, 0.0]], dtype=np.complex128)
SIGMA3 = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=np.complex128)
SIGMAS = [SIGMA1, SIGMA2, SIGMA3]


def su2_exp(v):
    """Map v in R^3 to exp((i/2) v . sigma) in SU(2)."""
    v = np.asarray(v, dtype=np.float64)
    norm = np.linalg.norm(v)
    if norm < 1e-15:
        return I2 + 0.5j * (v[0] * SIGMA1 + v[1] * SIGMA2 + v[2] * SIGMA3)
    half = 0.5 * norm
    c = math.cos(half)
    s = math.sin(half) / norm
    return c * I2 + 1.0j * s * (v[0] * SIGMA1 + v[1] * SIGMA2 + v[2] * SIGMA3)


def alg_mat(v):
    """Map v in R^3 to (i/2) v . sigma in su(2)."""
    return 0.5j * (v[0] * SIGMA1 + v[1] * SIGMA2 + v[2] * SIGMA3)


def mat_to_vec(A):
    """Inverse of alg_mat: A = (i/2) v . sigma -> v in R^3."""
    # tr(A sigma_k) = (i/2) v_k * 2 = i v_k => v_k = -i tr(A sigma_k)
    return np.array([
        np.real(-1.0j * np.trace(A @ SIGMA1)),
        np.real(-1.0j * np.trace(A @ SIGMA2)),
        np.real(-1.0j * np.trace(A @ SIGMA3)),
    ], dtype=np.float64)


def adj_rot(U, v):
    """Adjoint SO(3) action: U ((i/2) v.sigma) U^dagger = (i/2) (R_U v).sigma."""
    return mat_to_vec(U @ alg_mat(v) @ U.conj().T)


def run_cf1():
    print("=== CF-1: 4D Cell {0,1,2}^4 and 2D Finite-b Integrated Cell {0,1,2}^2 ===")
    S = 2
    # Enumerate links (x, mu) in {0,1,2}^4 with x_mu in {0,1}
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
                            nxt = list(coords)
                            nxt[mu] += 1
                            nxt = tuple(nxt)
                            int_v1 = all(0 < c < S for c in coords)
                            int_v2 = all(0 < c < S for c in nxt)
                            idx = len(links)
                            links.append((coords, mu))
                            link_idx[(coords, mu)] = idx
                            is_int_link.append(int_v1 or int_v2)

    int_links = [i for i, flag in enumerate(is_int_link) if flag]
    bdry_links = [i for i, flag in enumerate(is_int_link) if not flag]

    # Enumerate plaquettes (x, mu, nu) with 0 <= mu < nu < 4
    plaqs = []
    is_int_plaq = []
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
                                plaqs.append((coords, mu, nu, e1, e2, e3, e4))
                                is_int_plaq.append(
                                    is_int_link[e1] or is_int_link[e2] or
                                    is_int_link[e3] or is_int_link[e4]
                                )

    int_plaqs = [p for p, flag in zip(plaqs, is_int_plaq) if flag]
    int_12_plaqs = [p for p in int_plaqs if p[1] == 0 and p[2] == 1]
    print(f"4D counts: links={len(links)} (int={len(int_links)}, bdry={len(bdry_links)}), "
          f"plaqs={len(plaqs)} (int={len(int_plaqs)}, int_12={len(int_12_plaqs)})")

    def build_U_and_Btilde(phi):
        U = [I2.copy() for _ in links]
        B = [np.zeros(3, dtype=np.float64) for _ in links]
        for idx, (coords, mu) in enumerate(links):
            x1, x2, x3, x4 = coords
            if mu == 1:  # direction 2 (0-indexed: mu=0 is dir 1, mu=1 is dir 2)
                U[idx] = su2_exp([0.0, 0.0, phi * x1])
                rot = su2_exp([0.0, 0.0, phi * x1])
                B[idx] = adj_rot(rot, [0.0, -1.0, 0.0])
            elif mu == 0:  # direction 1
                rot = su2_exp([0.0, 0.0, -phi * (x1 + 1) * x2])
                B[idx] = adj_rot(rot, [1.0, 0.0, 0.0])
        return U, B

    def action_int(U_cfg):
        tot = 0.0
        for (_, _, _, e1, e2, e3, e4) in int_plaqs:
            Up = U_cfg[e1] @ U_cfg[e2] @ U_cfg[e3].conj().T @ U_cfg[e4].conj().T
            tot += 1.0 - 0.5 * np.real(np.trace(Up))
        return tot

    # (CF-1a) Stationarity & Weyl parity at phi = 0.2
    phi0 = 0.2
    U0, B0 = build_U_and_Btilde(phi0)
    h_step = 1e-7
    grad_int = np.zeros(3 * len(int_links))
    for k_i, l_idx in enumerate(int_links):
        for a in range(3):
            ev = np.zeros(3); ev[a] = h_step
            Up_cfg = list(U0); Up_cfg[l_idx] = su2_exp(ev) @ U0[l_idx]
            Um_cfg = list(U0); Um_cfg[l_idx] = su2_exp(-ev) @ U0[l_idx]
            grad_int[3 * k_i + a] = (action_int(Up_cfg) - action_int(Um_cfg)) / (2.0 * h_step)
    max_grad = float(np.max(np.abs(grad_int)))

    eps_test = 0.1
    U_plus = list(U0)
    U_minus = list(U0)
    for l_idx in bdry_links:
        U_plus[l_idx] = su2_exp(eps_test * B0[l_idx]) @ U0[l_idx]
        U_minus[l_idx] = su2_exp(-eps_test * B0[l_idx]) @ U0[l_idx]
    weyl_diff = abs(action_int(U_plus) - action_int(U_minus))
    print(f"(CF-1a) max_grad_int = {max_grad:.3e}, weyl_parity_diff = {weyl_diff:.3e}")

    # (CF-1b) Covariant curl across ALL 216 plaquettes & distance to boundary gauge orbit
    max_cov_curl = 0.0
    for (_, _, _, e1, e2, e3, e4) in plaqs:
        U1, U2, U3, U4 = U0[e1], U0[e2], U0[e3], U0[e4]
        Up = U1 @ U2 @ U3.conj().T @ U4.conj().T
        U123 = U1 @ U2 @ U3.conj().T
        a1 = B0[e1]
        a2 = adj_rot(U1, B0[e2])
        a3 = -adj_rot(U123, B0[e3])
        a4 = -adj_rot(Up, B0[e4])
        max_cov_curl = max(max_cov_curl, float(np.linalg.norm(a1 + a2 + a3 + a4)))

    # Build boundary gauge tangent operator D_{omega*}: V_bdry x 3 -> E_bdry x 3
    bdry_sites = []
    bdry_site_idx = {}
    for x1 in range(S + 1):
        for x2 in range(S + 1):
            for x3 in range(S + 1):
                for x4 in range(S + 1):
                    c = (x1, x2, x3, x4)
                    if not all(0 < z < S for z in c):
                        bdry_site_idx[c] = len(bdry_sites)
                        bdry_sites.append(c)
    D_bdry = np.zeros((3 * len(bdry_links), 3 * len(bdry_sites)))
    B_bdry_vec = np.zeros(3 * len(bdry_links))
    for r_i, l_idx in enumerate(bdry_links):
        coords, mu = links[l_idx]
        nxt = list(coords); nxt[mu] += 1; nxt = tuple(nxt)
        u_i = bdry_site_idx[coords]
        v_i = bdry_site_idx[nxt]
        B_bdry_vec[3 * r_i : 3 * r_i + 3] = B0[l_idx]
        for a in range(3):
            ea = np.zeros(3); ea[a] = 1.0
            D_bdry[3 * r_i : 3 * r_i + 3, 3 * u_i + a] += ea
            D_bdry[3 * r_i : 3 * r_i + 3, 3 * v_i + a] -= adj_rot(U0[l_idx], ea)
    coef, _, _, _ = np.linalg.lstsq(D_bdry, B_bdry_vec, rcond=None)
    gauge_dist = float(np.linalg.norm(B_bdry_vec - D_bdry @ coef))
    print(f"(CF-1b) max_cov_curl_all_216 = {max_cov_curl:.3e}, dist_to_bdry_gauge = {gauge_dist:.6f}")

    # Exact 2nd-order matrix expansion helper for A''_int(B_full) around U_cfg
    # Using exact 6x6 block upper-triangular jet [[U, eps U', eps^2/2 U''], [0, U, eps U'], [0, 0, U]]!
    def jet_exp(v):
        """Return (I, A, 0.5 A^2) for exp(eps A) = I + eps A + (eps^2/2) A^2."""
        A = alg_mat(v)
        return I2, A, 0.5 * (A @ A)

    def jet_mul(J1, J2):
        A0, A1, A2 = J1
        C0, C1, C2 = J2
        return (A0 @ C0, A0 @ C1 + A1 @ C0, A0 @ C2 + A1 @ C1 + A2 @ C0)

    def jet_dag(J):
        A0, A1, A2 = J
        return (A0.conj().T, A1.conj().T, A2.conj().T)

    def second_var_int(U_cfg, B_cfg):
        """Exact second derivative d^2/deps^2 A_int(exp(eps B_cfg) U_cfg)|_{eps=0} via matrix jets."""
        link_jets = []
        for U_l, b_l in zip(U_cfg, B_cfg):
            link_jets.append(jet_mul(jet_exp(b_l), (U_l, np.zeros((2, 2)), np.zeros((2, 2)))))
        sec = 0.0
        for (_, _, _, e1, e2, e3, e4) in int_plaqs:
            Jp = jet_mul(jet_mul(link_jets[e1], link_jets[e2]),
                         jet_mul(jet_dag(link_jets[e3]), jet_dag(link_jets[e4])))
            # Jp[2] is (1/2) d^2/deps^2 U_p(0), so d^2/deps^2 (1 - 1/2 Re tr U_p) = -Re tr(Jp[2])
            sec += -float(np.real(np.trace(Jp[2])))
        return sec

    # Check jet second_var_int against central finite difference
    eps_fd = 1e-5
    U_fd_p = [su2_exp(eps_fd * b) @ u for u, b in zip(U0, B0)]
    U_fd_m = [su2_exp(-eps_fd * b) @ u for u, b in zip(U0, B0)]
    fd_sec = (action_int(U_fd_p) - 2.0 * action_int(U0) + action_int(U_fd_m)) / (eps_fd ** 2)
    jet_sec0 = second_var_int(U0, B0)
    print(f"        jet vs finite-diff check at Btilde(0.2): jet={jet_sec0:.10f}, fd={fd_sec:.10f}")

    # (CF-1c) & (CF-1d): Assemble exact 24x24 interior Hessian H_WW and linear coupling g_W
    def compute_schur_qmin(phi):
        Up_cfg, Bp_cfg = build_U_and_Btilde(phi)
        n_int = 3 * len(int_links)
        q0 = second_var_int(Up_cfg, Bp_cfg)
        H_WW = np.zeros((n_int, n_int))
        g_W = np.zeros(n_int)

        def make_W_cfg(vec):
            W_cfg = [np.zeros(3) for _ in links]
            for k_i, l_idx in enumerate(int_links):
                W_cfg[l_idx] = vec[3 * k_i : 3 * k_i + 3]
            return W_cfg

        for i in range(n_int):
            ei = np.zeros(n_int); ei[i] = 1.0
            Wi = make_W_cfg(ei)
            q_ii = second_var_int(Up_cfg, Wi)
            H_WW[i, i] = q_ii
            Bp_plus = [b + w for b, w in zip(Bp_cfg, Wi)]
            # Q(B + Wi) = Q(B) + 2 g_i + Q(Wi)
            g_W[i] = 0.5 * (second_var_int(Up_cfg, Bp_plus) - q0 - q_ii)
            for j in range(i + 1, n_int):
                ej = np.zeros(n_int); ej[j] = 1.0
                Wij = make_W_cfg(ei + ej)
                q_ij = 0.5 * (second_var_int(Up_cfg, Wij) - q_ii - second_var_int(Up_cfg, make_W_cfg(ej)))
                H_WW[i, j] = q_ij
                H_WW[j, i] = q_ij

        evals = np.linalg.eigvalsh(H_WW)
        # Minimize q0 + 2 g_W^T w + w^T H_WW w via pseudoinverse on nonzero eigenspace
        w_opt, _, _, _ = np.linalg.lstsq(H_WW, -g_W, rcond=1e-12)
        res_perp = float(np.linalg.norm(H_WW @ w_opt + g_W))
        q_min = float(q0 + 2.0 * (g_W @ w_opt) + (w_opt @ H_WW @ w_opt))
        return evals, q0, q_min, res_perp

    evals0, q0_02, qmin_02, res0 = compute_schur_qmin(0.2)
    nullity = int(np.sum(np.abs(evals0) < 1e-11))
    lam4 = float(evals0[3])
    print(f"(CF-1c) phi=0.2 interior 24x24 Hessian: nullity={nullity}, "
          f"eigs[:5]={np.round(evals0[:5], 6)}, lam4={lam4:.6f}")

    ratios = {}
    for phi in [0.2, 0.1, 0.05, 0.025]:
        _, q0_p, qmin_p, resp = compute_schur_qmin(phi)
        ratios[phi] = qmin_p / phi
        print(f"(CF-1d) phi={phi:5.3f}: Q(Btilde)={q0_p:.8f}, Q_min={qmin_p:.8f}, "
              f"Q_min/phi={qmin_p/phi:.8f}, KKT_res={resp:.2e}")

    # (CF-1e) 2D Integrated Wilson pinned free energy on {0,1,2}^2 via exact Bessel + S^3 quadrature
    # On {0,1,2}^2: interior vertex (1,1); 4 interior links:
    # eL = ((0,1)->(1,1)), eR = ((1,1)->(2,1)), eD = ((1,0)->(1,1)), eU = ((1,1)->(1,2)).
    # Fix interior gauge at (1,1) by setting U_{eL} = I2 (exact Haar change of variables!).
    # Conditioned on V_R = U_{eR}:
    # - Bottom plaquettes p00=(0,0), p10=(1,0):
    #   U_{p00} = b1_00 * V_D * I2^dag * b2_00^dag => Re tr(U_{p00}) = Re tr(V_D * (b2_00^dag b1_00))
    #   U_{p10} = b1_10 * b2_10 * V_R^dag * V_D^dag => Re tr(U_{p10}) = Re tr(V_D * (b1_10 b2_10 V_R^dag)^dag)
    # - Top plaquettes p01=(0,1), p11=(1,1):
    #   U_{p01} = I2 * V_U * b1_01^dag * b2_01^dag => Re tr(U_{p01}) = Re tr(V_U * (b1_01^dag b2_01^dag))
    #   U_{p11} = V_R * b2_11 * b1_11^dag * V_U^dag => Re tr(U_{p11}) = Re tr(V_U * (V_R b2_11 b1_11^dag)^dag)
    phi_2d = 0.2

    # Build S^3 Gauss-Legendre quadrature nodes for V_R = cos(psi) I + i sin(psi) n(th, varphi).sigma
    # Haar probability on S^3: (2/pi) sin^2(psi) dpsi * (1/(4 pi)) sin(th) dth dvarphi
    n_psi, n_th, n_vp = 24, 18, 18
    x_psi, w_psi = np.polynomial.legendre.leggauss(n_psi)
    psi_nodes = 0.5 * math.pi * (x_psi + 1.0)
    psi_weights = 0.5 * math.pi * w_psi * (2.0 / math.pi) * (np.sin(psi_nodes) ** 2)

    x_th, w_th = np.polynomial.legendre.leggauss(n_th)
    th_nodes = 0.5 * math.pi * (x_th + 1.0)
    th_weights = 0.5 * math.pi * w_th * 0.5 * np.sin(th_nodes)

    vp_nodes = np.linspace(0.0, 2.0 * math.pi, n_vp, endpoint=False)
    vp_weight = 1.0 / n_vp

    VR_mats = []
    VR_w = []
    for ip in range(n_psi):
        cp = math.cos(psi_nodes[ip])
        sp = math.sin(psi_nodes[ip])
        for it in range(n_th):
            st = math.sin(th_nodes[it])
            ct = math.cos(th_nodes[it])
            for iv in range(n_vp):
                nx = st * math.cos(vp_nodes[iv])
                ny = st * math.sin(vp_nodes[iv])
                nz = ct
                VR_mats.append(cp * I2 + 1.0j * sp * (nx * SIGMA1 + ny * SIGMA2 + nz * SIGMA3))
                VR_w.append(psi_weights[ip] * th_weights[it] * vp_weight)
    VR_mats = np.array(VR_mats)  # (N_q, 2, 2)
    VR_w = np.array(VR_w)        # (N_q,)

    def bdry_2d(eps):
        # Return boundary links on {0,1,2}^2 perturbed by exp(eps B_bdry) omega_*(phi_2d)
        U_b = {}
        for x1 in range(3):
            for x2 in range(3):
                if x1 < 2 and x2 in (0, 2):  # horizontal boundary links
                    u = I2
                    rot = su2_exp([0.0, 0.0, -phi_2d * (x1 + 1) * x2])
                    bvec = adj_rot(rot, [1.0, 0.0, 0.0])
                    U_b[(x1, x2, 0)] = su2_exp(eps * bvec) @ u
                if x2 < 2 and x1 in (0, 2):  # vertical boundary links
                    u = su2_exp([0.0, 0.0, phi_2d * x1])
                    bvec = adj_rot(u, [0.0, -1.0, 0.0])
                    U_b[(x1, x2, 1)] = su2_exp(eps * bvec) @ u
        return U_b

    def log_bessel_1link(b, S_mats):
        """Return log( int_{SU(2)} exp(-b (2 - 0.5 Re tr(V S))) dV ) for array S_mats (N, 2, 2).
        Note S = M1 + M2 with M1, M2 in SU(2), so S = r * W with W in SU(2) and r = sqrt(Re det S) in [0, 2].
        int exp((b/2) Re tr(V S)) dV = int exp(b r cos theta) (2/pi) sin^2 theta dtheta = 2 I_1(b r) / (b r).
        Using i1e(x) = exp(-x) I_1(x): exp(-2 b) * (2 I_1(b r)/(b r)) = exp(-b(2 - r)) * (2 i1e(b r)/(b r)).
        """
        dets = S_mats[:, 0, 0] * S_mats[:, 1, 1] - S_mats[:, 0, 1] * S_mats[:, 1, 0]
        r = np.sqrt(np.maximum(np.real(dets), 0.0))
        br = b * r
        ratio = np.where(br < 1e-8, 1.0 - br + 0.625 * (br ** 2), 2.0 * i1e(br) / np.maximum(br, 1e-30))
        return -b * (2.0 - r) + np.log(ratio)

    def F_int_2d(b, eps):
        Ub = bdry_2d(eps)
        b1_00 = Ub[(0, 0, 0)]
        b2_00 = Ub[(0, 0, 1)]
        b1_10 = Ub[(1, 0, 0)]
        b2_10 = Ub[(2, 0, 1)]
        b1_01 = Ub[(0, 2, 0)]
        b2_01 = Ub[(0, 1, 1)]
        b1_11 = Ub[(1, 2, 0)]
        b2_11 = Ub[(2, 1, 1)]

        # S_D(V_R) = b2_00^dag @ b1_00 + V_R @ b2_10^dag @ b1_10^dag
        M_D1 = b2_00.conj().T @ b1_00
        M_D2_right = b2_10.conj().T @ b1_10.conj().T
        S_D = M_D1[None, :, :] + np.einsum("nij,jk->nik", VR_mats, M_D2_right)

        # S_U(V_R) = b1_01^dag @ b2_01^dag + b1_11 @ b2_11^dag @ V_R^dag
        M_U1 = b1_01.conj().T @ b2_01.conj().T
        M_U2_left = b1_11 @ b2_11.conj().T
        S_U = M_U1[None, :, :] + np.einsum("ij,nkj->nik", M_U2_left, VR_mats.conj())

        log_w = log_bessel_1link(b, S_D) + log_bessel_1link(b, S_U)
        m_max = float(np.max(log_w))
        Z_scaled = float(np.sum(VR_w * np.exp(log_w - m_max)))
        return -(m_max + math.log(Z_scaled))

    # Also compute exact 2D classical Q_min(0.2)
    # In 2D {0,1,2}^2, the 4 interior plaquettes are all (1,2)-plaquettes!
    # We can restrict our 4D setup to x3=1, x4=1 with W3=W4=0 to get 2D Q_min(0.2)!
    links_2d = [i for i, (c, mu) in enumerate(links) if c[2] == 1 and c[3] == 1 and mu in (0, 1) and is_int_link[i]]
    n2d = 3 * len(links_2d)
    H2d = np.zeros((n2d, n2d))
    g2d = np.zeros(n2d)
    # Note: in 4D {0,1,2}^4, ONLY the 4 plaquettes at x3=1, x4=1 are interior (1,2)-plaquettes,
    # while varying W on links_2d ALSO touches (1,3) and (1,4) interior plaquettes in 4D.
    # So compute pure 2D second_var on the 4 (1,2)-plaquettes at x3=1, x4=1:
    def sec_2d(U_cfg, B_cfg):
        tot = 0.0
        for (_, _, _, e1, e2, e3, e4) in int_12_plaqs:
            J1 = jet_mul(jet_exp(B_cfg[e1]), (U_cfg[e1], np.zeros((2, 2)), np.zeros((2, 2))))
            J2 = jet_mul(jet_exp(B_cfg[e2]), (U_cfg[e2], np.zeros((2, 2)), np.zeros((2, 2))))
            J3 = jet_mul(jet_exp(B_cfg[e3]), (U_cfg[e3], np.zeros((2, 2)), np.zeros((2, 2))))
            J4 = jet_mul(jet_exp(B_cfg[e4]), (U_cfg[e4], np.zeros((2, 2)), np.zeros((2, 2))))
            Jp = jet_mul(jet_mul(J1, J2), jet_mul(jet_dag(J3), jet_dag(J4)))
            tot += -float(np.real(np.trace(Jp[2])))
        return tot

    q0_2d = sec_2d(U0, B0)
    for i in range(n2d):
        ei = np.zeros(n2d); ei[i] = 1.0
        Wi = [np.zeros(3) for _ in links]
        for k_i, l_idx in enumerate(links_2d):
            Wi[l_idx] = ei[3 * k_i : 3 * k_i + 3]
        qii = sec_2d(U0, Wi)
        H2d[i, i] = qii
        g2d[i] = 0.5 * (sec_2d(U0, [b + w for b, w in zip(B0, Wi)]) - q0_2d - qii)
        for j in range(i + 1, n2d):
            ej = np.zeros(n2d); ej[j] = 1.0
            Wj = [np.zeros(3) for _ in links]
            for k_i, l_idx in enumerate(links_2d):
                Wj[l_idx] = ej[3 * k_i : 3 * k_i + 3]
            Wij = [wi + wj for wi, wj in zip(Wi, Wj)]
            qij = 0.5 * (sec_2d(U0, Wij) - qii - sec_2d(U0, Wj))
            H2d[i, j] = H2d[j, i] = qij
    w2d, _, _, _ = np.linalg.lstsq(H2d, -g2d, rcond=1e-12)
    qmin_2d = float(q0_2d + 2.0 * (g2d @ w2d) + (w2d @ H2d @ w2d))

    b_vals = [0.5, 1.0, 2.0, 5.0, 20.0]
    H_2d_vals = {}
    eps_h = 1e-4
    for b in b_vals:
        f0 = F_int_2d(b, 0.0)
        fp = F_int_2d(b, eps_h)
        fm = F_int_2d(b, -eps_h)
        # 5-point stencil for high accuracy
        fp2 = F_int_2d(b, 2.0 * eps_h)
        fm2 = F_int_2d(b, -2.0 * eps_h)
        h_val = (-fp2 + 16.0 * fp - 30.0 * f0 + 16.0 * fm - fm2) / (12.0 * (eps_h ** 2))
        H_2d_vals[b] = h_val
        print(f"(CF-1e) 2D integrated pinned stiffness at b={b:4.1f}: "
              f"H_int={h_val:.8f}, H_int/b={h_val/b:.8f} (classical Q_min_2D={qmin_2d:.8f})")

    cf1_pass = (
        max_grad < 1e-14
        and weyl_diff < 1e-14
        and max_cov_curl < 1e-14
        and gauge_dist > 0.1
        and nullity == 3
        and lam4 > 0.1
        and qmin_02 > 0.0
        and abs(ratios[0.025] - 2.0) < 0.05
        and all(H_2d_vals[b] > 0.0 for b in b_vals)
    )
    print(f"CF-1 VERDICT: {'PASS' if cf1_pass else 'FAIL'}")
    return cf1_pass


def run_cf2():
    print("\n=== CF-2: Single-Plaquette Rank-1 Frame Quadratic Upper Bound (C_fr = 9) ===")
    rng = np.random.default_rng(2432)

    def plaq_sec_and_bound(U_list, n_list, th_list):
        # p: x0 --e1--> x1 --e2--> x2 <--e3-- x3 <--e4-- x0
        # tails of e1, e2, e3, e4 are x0 (idx 0), x1 (idx 1), x3 (idx 3), x0 (idx 0)!
        tails = [0, 1, 3, 0]
        heads = [1, 2, 2, 3]
        jets = []
        for k in range(4):
            v = th_list[k] * n_list[tails[k]]
            A = alg_mat(v)
            Jexp = (I2, A, 0.5 * (A @ A))
            jets.append((Jexp[0] @ U_list[k], Jexp[1] @ U_list[k], Jexp[2] @ U_list[k]))

        def jmul(J1, J2):
            return (J1[0] @ J2[0], J1[0] @ J2[1] + J1[1] @ J2[0],
                    J1[0] @ J2[2] + J1[1] @ J2[1] + J1[2] @ J2[0])

        def jdag(J):
            return (J[0].conj().T, J[1].conj().T, J[2].conj().T)

        Jp = jmul(jmul(jets[0], jets[1]), jmul(jdag(jets[2]), jdag(jets[3])))
        exact_sec = -float(np.real(np.trace(Jp[2])))

        dtheta = th_list[0] + th_list[1] - th_list[2] - th_list[3]
        th_sq = sum(t * t for t in th_list)
        dn_sq = 0.0
        for k in range(4):
            diff = adj_rot(U_list[k], n_list[heads[k]]) - n_list[tails[k]]
            dn_sq += float(np.dot(diff, diff))
        bound = 0.5 * (dtheta ** 2) + 9.0 * th_sq * dn_sq
        return exact_sec, bound, dn_sq

    max_excess = -1e9
    max_ratio_defect = 0.0
    for _ in range(1000):
        U_list = [su2_exp(rng.normal(size=3) * 2.5) for _ in range(4)]
        n_list = []
        for _ in range(4):
            v = rng.normal(size=3)
            n_list.append(v / np.linalg.norm(v))
        th_list = rng.uniform(-2.0, 2.0, size=4)
        sec, bnd, dn_sq = plaq_sec_and_bound(U_list, n_list, th_list)
        max_excess = max(max_excess, sec - bnd)
        if abs(th_list[0] + th_list[1] - th_list[2] - th_list[3]) < 1e-9 and dn_sq > 0:
            max_ratio_defect = max(max_ratio_defect, sec / (sum(t*t for t in th_list) * dn_sq))

    # Targeted large-curvature adversarial tests: theta_p in {pi/2, 3pi/4, pi}, dtheta = 0
    for ang in [0.5 * math.pi, 0.75 * math.pi, math.pi]:
        U_adv = [su2_exp([0.0, 0.0, 2.0 * ang]), I2, I2, I2]  # U_p has half-trace cos(ang)
        for _ in range(50):
            n_list = [v / np.linalg.norm(v) for v in rng.normal(size=(4, 3))]
            th_list = [1.0, 1.0, 1.0, 1.0]  # dtheta = 0
            sec, bnd, dn_sq = plaq_sec_and_bound(U_adv, n_list, th_list)
            max_excess = max(max_excess, sec - bnd)
            if dn_sq > 1e-12:
                max_ratio_defect = max(max_ratio_defect, sec / (4.0 * dn_sq))

    print(f"(CF-2a) max(A''_p - bound) across 1,150 rough/adversarial tests = {max_excess:.3e}, "
          f"max observed C_fr needed at dtheta=0 = {max_ratio_defect:.4f} (bound=9.0)")

    # (CF-2b) Asymptotic delta -> 0 scaling at theta_p = pi/2, dtheta = 0 (theta=(1,1,1,1))
    # Note: to have |Delta_e n| ~ delta on all 4 edges, U_p must ALSO satisfy |R_{U_p} n0 - n0| <= 4 delta,
    # e.g. U_p = exp(i (pi/2) sigma_3) (theta_p = pi/2!) with n0 near e_3 within angle delta!
    U_pi2 = [su2_exp([0.0, 0.0, math.pi]), I2, I2, I2]  # U_1 = i sigma_3 => theta_p = pi/2!
    scaled_vals = []
    for delta in [1e-1, 1e-2, 1e-3, 1e-4]:
        n0 = np.array([math.sin(delta), 0.0, math.cos(delta)])
        n1 = np.array([0.0, math.sin(delta), math.cos(delta)])
        n2 = np.array([-math.sin(delta), 0.0, math.cos(delta)])
        n3 = np.array([0.0, -math.sin(delta), math.cos(delta)])
        sec, bnd, dn_sq = plaq_sec_and_bound(U_pi2, [n0, n1, n2, n3], [1.0, 1.0, 1.0, 1.0])
        scaled_vals.append(abs(sec) / (delta ** 2))
        print(f"(CF-2b) delta={delta:.0e}: A''_p={sec:.6e}, |A''_p|/delta^2={abs(sec)/(delta**2):.6f}, "
              f"bound={bnd:.6e}")

    cf2_pass = (max_excess <= 1e-12) and (max(scaled_vals) < 100.0) and (
        abs(scaled_vals[-1] - scaled_vals[-2]) < 0.5
    )
    print(f"CF-2 VERDICT: {'PASS' if cf2_pass else 'FAIL'}")
    return cf2_pass


def run_cf3():
    print("\n=== CF-3: 64-Twist Pfaffian Algebra, Z_2 Separation, and Aspect-512 vs Aspect-1 Guide ===")
    # 6 planes: (0,1), (0,2), (0,3), (1,2), (1,3), (2,3) -> indices 0..5
    planes = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]

    def pf_sign(bits):
        # complementary pairs: (0,1)&(2,3) -> 0&5; (0,2)&(1,3) -> 1&4; (0,3)&(1,2) -> 2&3
        p = (bits[0] & bits[5]) ^ (bits[1] & bits[4]) ^ (bits[2] & bits[3])
        return -1 if p else 1

    all_frames_ok = True
    for mu_t in range(4):
        spatial_axes = [a for a in range(4) if a != mu_t]
        # Map each plane to either temporal bit e_a (containing mu_t and spatial_axes[a])
        # or magnetic bit m_a (the two spatial axes other than spatial_axes[a], dual to e_a!)
        e_idx = []
        m_idx = []
        for a in range(3):
            sa = spatial_axes[a]
            tp = (min(mu_t, sa), max(mu_t, sa))
            others = [x for x in spatial_axes if x != sa]
            mp = (min(others[0], others[1]), max(others[0], others[1]))
            e_idx.append(planes.index(tp))
            m_idx.append(planes.index(mp))

        # For each magnetic sector m in {0,1}^3 and electric sector q in {0,1}^3:
        # In Z^h = sum_q (-1)^{q . e(h)} Tr_{H_{m(h)}}(P_q T_m^t),
        # coefficient of Tr_{H_m}(P_q T_m^t) in (1/8) sum_h (-1)^{Pf(h)} Z^h is:
        # (1/8) sum_{e in {0,1}^3} (-1)^{Pf(h(e, m))} (-1)^{q . e}
        for m_int in range(8):
            m_bits = [(m_int >> b) & 1 for b in range(3)]
            for q_int in range(8):
                q_bits = [(q_int >> b) & 1 for b in range(3)]
                s_tot = 0
                for e_int in range(8):
                    e_bits = [(e_int >> b) & 1 for b in range(3)]
                    h = [0] * 6
                    for b in range(3):
                        h[e_idx[b]] = e_bits[b]
                        h[m_idx[b]] = m_bits[b]
                    q_dot_e = (q_bits[0] & e_bits[0]) ^ (q_bits[1] & e_bits[1]) ^ (q_bits[2] & e_bits[2])
                    s_tot += pf_sign(h) * (-1 if q_dot_e else 1)
                expected = 8 if (q_bits == m_bits) else 0
                if s_tot != expected:
                    all_frames_ok = False
    print(f"(CF-3a) 64-twist Pfaffian diagonal selection across all 4 frames: {all_frames_ok}")

    # (CF-3b) Flat 4D Z_2 at D = 3: Z^0(D^4) = 8 * 2^{-3 D^4}, Z^h(D^4) = 0 for h != 0
    D = 3
    logZ0_D = math.log(8.0) - 3.0 * (D ** 4) * math.log(2.0)
    logZ0_2D = math.log(8.0) - 3.0 * ((2 * D) ** 4) * math.log(2.0)
    phi2_Z2 = 16.0 * logZ0_D - logZ0_2D
    logWk_D = -3.0 * (D ** 4) * math.log(2.0)
    logWk_2D = -3.0 * ((2 * D) ** 4) * math.log(2.0)
    phik_Z2 = 16.0 * logWk_D - logWk_2D
    print(f"(CF-3b) Flat 4D Z_2 (D=3): Phi_2 = {phi2_Z2:.6f} (> 0.01), Phi_{{kappa,2}} = {phik_Z2:.6f} (<= 0.01)")

    # (CF-3c) Continuum 3+1D massive free real scalar field of mass m on torus of side r (m*r = 10)
    # On spatial box L1 x L2 x L3 at time T:
    # log(1 + theta(T; B)) = - sum_{n in Z^3} log(1 - exp(-T * sqrt(m^2 + sum_i (2 pi n_i / L_i)^2)))
    # (For free real scalar with center-blind twists Z^h = Z^0, W_kappa = Z^0 since (36 - 28)/8 = 1!)
    def scalar_log_trace_excess(mr, ratios_L, ratio_T, nmax=35):
        # L_i = ratios_L[i] * r, T = ratio_T * r => T * E(n) = ratio_T * sqrt((mr)^2 + sum (2 pi n_i / ratios_L[i])^2)
        grid = np.arange(-nmax, nmax + 1, dtype=np.float64)
        gx, gy, gz = np.meshgrid(grid / ratios_L[0], grid / ratios_L[1], grid / ratios_L[2], indexing="ij")
        E_r = np.sqrt((mr ** 2) + (2.0 * math.pi) ** 2 * (gx ** 2 + gy ** 2 + gz ** 2))
        x = np.exp(-ratio_T * E_r)
        return float(-np.sum(np.log1p(-x)))

    mr_test = 10.0
    shapes = [(1.0, 1.0, 1.0), (2.0, 1.0, 1.0), (2.0, 2.0, 1.0), (2.0, 2.0, 2.0)]
    weights = [8.0, 4.0, 2.0, 1.0]
    phi_scalar_10 = 0.0
    for w, sh in zip(weights, shapes):
        g_D = scalar_log_trace_excess(mr_test, sh, 1.0, nmax=20)
        g_2D = scalar_log_trace_excess(mr_test, sh, 2.0, nmax=20)
        phi_scalar_10 += w * (2.0 * g_D - g_2D)

    # Aspect-512 neutral excited trace at mr = 10: T = r/512 => ratio_T = 1/512 on (1,1,1)
    log_1p_theta_512_at_10 = scalar_log_trace_excess(10.0, (1.0, 1.0, 1.0), 1.0 / 512.0, nmax=80)
    log_1p_theta_512_at_10000 = scalar_log_trace_excess(10000.0, (1.0, 1.0, 1.0), 1.0 / 512.0, nmax=40)
    log_1p_theta_512_at_12000 = scalar_log_trace_excess(12000.0, (1.0, 1.0, 1.0), 1.0 / 512.0, nmax=40)
    print(f"(CF-3c) Massive free scalar at mr=10: Phi_2 = Phi_{{kappa,2}} = {phi_scalar_10:.6e} (<= 0.01), "
          f"whereas log(1 + theta(r/512; r^3)) = {log_1p_theta_512_at_10:.2f} (>> log(1.5)=0.4055)")
    print(f"        Aspect-512 log(1 + theta(r/512; r^3)) at mr=10000: {log_1p_theta_512_at_10000:.4f}, "
          f"at mr=12000: {log_1p_theta_512_at_12000:.4f}")

    cf3_pass = (
        all_frames_ok
        and phi2_Z2 > 31.0
        and abs(phik_Z2) < 1e-12
        and phi_scalar_10 <= 0.01
        and log_1p_theta_512_at_10 > math.log(1.5)
        and log_1p_theta_512_at_10000 > math.log(1.5)
        and log_1p_theta_512_at_12000 < math.log(1.5)
    )
    print(f"CF-3 VERDICT: {'PASS' if cf3_pass else 'FAIL'}")
    return cf3_pass


if __name__ == "__main__":
    p1 = run_cf1()
    p2 = run_cf2()
    p3 = run_cf3()
    print(f"\nOVERALL FALSIFIER SUMMARY: CF-1={p1}, CF-2={p2}, CF-3={p3}")
    if not (p1 and p2 and p3):
        raise SystemExit(1)
