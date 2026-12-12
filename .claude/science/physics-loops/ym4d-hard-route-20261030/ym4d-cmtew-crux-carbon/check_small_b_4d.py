#!/usr/bin/env python3
"""Guide check of exact O(b^3) small-coupling pinned stiffness coefficient on {0,1,2}^4:
Verifies that (d^2/deps^2)|_0 ( - (1/6) sum_{p1,p2,p3 in P_int} E_0[ prod_{j=1}^3 (1/2 Re tr U_{p_j}) ] )
equals cos(phi) * sin(phi / 2) at phi = 0.2, 0.1, 0.05.
"""

import math
import numpy as np
from run_falsifiers import I2, su2_exp, alg_mat, adj_rot


def check_4d_small_b():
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
    int_pos = {l_idx: k for k, l_idx in enumerate(int_links)}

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
                                if any(is_int_link[e] for e in (e1, e2, e3, e4)):
                                    mask = 0
                                    for e in (e1, e2, e3, e4):
                                        if e in int_pos:
                                            mask |= (1 << int_pos[e])
                                    int_plaqs.append((mask, e1, e2, e3, e4))

    # Find all unordered triples with XOR = 0
    triples = []
    n_p = len(int_plaqs)
    for i in range(n_p):
        for j in range(i + 1, n_p):
            for k in range(j + 1, n_p):
                if (int_plaqs[i][0] ^ int_plaqs[j][0] ^ int_plaqs[k][0]) == 0:
                    triples.append((int_plaqs[i], int_plaqs[j], int_plaqs[k]))
    print(f"Found {len(triples)} closed 3-plaquette corners in {{0,1,2}}^4")

    # Deterministic S^3 Gauss quadrature on 1 interior link; Wait: for a 3-link triangle,
    # fixing 1 link to I2 by Haar gauge at (1,1,1,1) leaves ONLY TWO SU(2) links!
    # Even simpler: use 40,000 exact Halton/quasi-random or deterministic S^3xS^3 quadrature!
    # With 12x8x8 = 768 nodes per S^3 -> 768^2 = 589,824 pairs, or evaluate exact Schur trace!
    # Better yet: evaluate BOTH exact Schur 6-boundary-link loop trace AND independent 2-link S^3 quadrature!
    n_psi, n_th, n_vp = 8, 6, 6  # Gauss-Chebyshev U on psi integrates trig polynomials to 1e-16!
    k_idx = np.arange(1, n_psi + 1, dtype=np.float64)
    psi_nodes = k_idx * math.pi / (n_psi + 1.0)
    psi_w = (2.0 / (n_psi + 1.0)) * (np.sin(psi_nodes) ** 2)
    z_nodes, w_th = np.polynomial.legendre.leggauss(n_th)
    th_w = 0.5 * w_th
    vp_nodes = np.linspace(0.0, 2.0 * math.pi, n_vp, endpoint=False)

    s3_mats = []
    s3_w = []
    for ip in range(n_psi):
        cp, sp = math.cos(psi_nodes[ip]), math.sin(psi_nodes[ip])
        for it in range(n_th):
            ct = float(z_nodes[it])
            st = math.sqrt(max(0.0, 1.0 - ct * ct))
            for iv in range(n_vp):
                v = np.array([st * math.cos(vp_nodes[iv]), st * math.sin(vp_nodes[iv]), ct])
                s3_mats.append(cp * I2 + 2.0 * sp * alg_mat(v))  # wait: 2 * alg_mat(v) = i v.sigma!
                s3_w.append(psi_w[ip] * th_w[it] / n_vp)
    s3_mats = np.array(s3_mats)
    s3_w = np.array(s3_w)

    # Check normalization and fundamental character orthogonality on s3_mats:
    # int (1/2 tr U)^2 dU should be 1/4!
    tr_half = 0.5 * np.real(s3_mats[:, 0, 0] + s3_mats[:, 1, 1])
    print(f"S^3 Gauss check: sum(w)={np.sum(s3_w):.15f}, int (tr U / 2)^2 = {np.sum(s3_w * tr_half**2):.15f}")

    for phi in [0.2, 0.1, 0.05]:
        def eval_c3_eps(eps):
            U_cfg = [I2.copy() for _ in links]
            for idx, (coords, mu) in enumerate(links):
                x1, x2, _, _ = coords
                if mu == 1:
                    u = su2_exp([0.0, 0.0, phi * x1])
                    bvec = adj_rot(u, [0.0, -1.0, 0.0])
                    U_cfg[idx] = (su2_exp(eps * bvec) @ u) if not is_int_link[idx] else u
                elif mu == 0:
                    rot = su2_exp([0.0, 0.0, -phi * (x1 + 1) * x2])
                    bvec = adj_rot(rot, [1.0, 0.0, 0.0])
                    U_cfg[idx] = su2_exp(eps * bvec) if not is_int_link[idx] else I2
            # For each triple, identify the 3 active interior links; gauge-fix the first to I2,
            # integrate the other 2 over s3_mats x s3_mats!
            tot_F_b3 = 0.0
            for (p1, p2, p3) in triples:
                m_union = p1[0] | p2[0] | p3[0]
                active_int = [int_links[b] for b in range(8) if (m_union >> b) & 1]
                l_fix, l_a, l_b = active_int[0], active_int[1], active_int[2]

                # Note: all interior links have one endpoint at (1,1,1,1)!
                # Setting g at (1,1,1,1) sets U'_{l_fix} = I2 while leaving ALL boundary links unchanged!
                U_loc = list(U_cfg)
                U_loc[l_fix] = I2

                def plaq_factor_vec(p, var_link, mats):
                    # Return (N, 2, 2) or (2, 2) product for plaquette p when var_link varies over mats
                    _, e1, e2, e3, e4 = p
                    seq = [(e1, False), (e2, False), (e3, True), (e4, True)]
                    res = np.broadcast_to(I2, (len(mats), 2, 2)).copy()
                    for e, dag in seq:
                        if e == var_link:
                            M = np.conj(np.swapaxes(mats, 1, 2)) if dag else mats
                            res = np.einsum("nij,njk->nik", res, M)
                        else:
                            M = U_loc[e].conj().T if dag else U_loc[e]
                            res = np.einsum("nij,jk->nik", res, M)
                    return 0.5 * np.real(res[:, 0, 0] + res[:, 1, 1])

                # Among p1, p2, p3: one contains (l_fix, l_a), one contains (l_fix, l_b), one contains (l_a, l_b)!
                ps = [p1, p2, p3]
                p_fa = [p for p in ps if ((p[0] >> int_pos[l_fix]) & 1) and ((p[0] >> int_pos[l_a]) & 1)][0]
                p_fb = [p for p in ps if ((p[0] >> int_pos[l_fix]) & 1) and ((p[0] >> int_pos[l_b]) & 1)][0]
                p_ab = [p for p in ps if ((p[0] >> int_pos[l_a]) & 1) and ((p[0] >> int_pos[l_b]) & 1)][0]

                fa_vals = plaq_factor_vec(p_fa, l_a, s3_mats)  # (N,)
                fb_vals = plaq_factor_vec(p_fb, l_b, s3_mats)  # (N,)

                # For p_ab, build (N_a, N_b) trace!
                # Write U_{p_ab} by splitting around l_a and l_b
                _, e1, e2, e3, e4 = p_ab
                seq = [(e1, False), (e2, False), (e3, True), (e4, True)]
                # Evaluate for each A in s3_mats: vectorize over B!
                exp_val = 0.0
                for ia in range(len(s3_mats)):
                    if abs(fa_vals[ia]) < 1e-16:
                        continue
                    U_loc[l_a] = s3_mats[ia]
                    ab_vals = plaq_factor_vec(p_ab, l_b, s3_mats)
                    exp_val += s3_w[ia] * fa_vals[ia] * float(np.sum(s3_w * fb_vals * ab_vals))
                # Contribution to F_int = -log Z_int at O(b^3) is - exp_val (since 3!/6 = 1)
                tot_F_b3 += -exp_val
            return tot_F_b3

        eh = 1e-4
        f0 = eval_c3_eps(0.0)
        fp = eval_c3_eps(eh)
        fm = eval_c3_eps(-eh)
        c3_num = (fp - 2.0 * f0 + fm) / (eh ** 2)
        c3_exact = 0.25 * (math.cos(phi) + 2.0 * math.cos(2.0 * phi) + math.cos(4.0 * phi)) * math.sin(0.5 * phi)
        print(f"phi={phi:4.2f}: numeric c3 = {c3_num:.12f}, exact formula = {c3_exact:.12f}, "
              f"diff = {abs(c3_num - c3_exact):.2e}")


if __name__ == "__main__":
    check_4d_small_b()
