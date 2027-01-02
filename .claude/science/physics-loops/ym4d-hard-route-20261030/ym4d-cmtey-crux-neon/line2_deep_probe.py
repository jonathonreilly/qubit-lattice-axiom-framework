"""
Line 2 Deep Probe:
1. Resolve F1a exact 1-plaquette constant (8 + 4*beta*cos(th) + 8*cot^2(th)?) and F1d HV/VV spot-check sign.
2. Exact worst-case global Bakry-Emery threshold beta_*^Q on 4D torus (single-flipped link, all-antipodal, Q8, Savvidy uniform B-field).
3. Realistic Metropolis thermalized 4D SU(2) configurations on 2^4 and 3D 2^3, 3^3, 4^3 tori:
   Does B_Q stay positive on typical configurations? How do HessV_H, R_ONeill, R_2FF scale with L and beta?
"""

import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"

import numpy as np
from line2_quotient_be_falsifier import (
    qmul, qinv, qexp, qAd, skew, rand_su2,
    make_single_plaquette, make_two_plaquettes, make_3d_cube, make_torus,
    build_gauge_ops, build_hess_V, compute_quotient_curvature, gauge_inv_test_fn
)

def verify_F1_exact():
    print("=" * 72)
    print("PART 1: EXACT RESOLUTION OF F1a AND F1d")
    print("=" * 72)
    rng = np.random.default_rng(42)
    beta = 1.7

    # Check 1-plaquette R_2FF formula explicitly
    name, V, edges, plaqs = make_single_plaquette()
    for trial in range(3):
        U = [rand_su2(rng) for _ in range(4)]
        res = compute_quotient_curvature(V, edges, plaqs, U, beta)
        Up = qmul(qmul(U[0], U[1]), qmul(qinv(U[2]), qinv(U[3])))
        c = np.clip(Up[0], -1.0, 1.0)
        th = np.arccos(c)
        r2ff = res["R_2FF"][0, 0]
        cot2 = (c / np.sin(th))**2
        print(f"  1-plaq trial {trial}: th={th:.4f}, R_2FF={r2ff:.10f}, 2*cot^2+6={2*cot2+6:.10f}, 8*cot^2+6={8*cot2+6:.10f}, 2/sin^2={2/(1-c*c):.10f}")

    # Check 2x2x2x2-torus HV_spot and VV_spot signs!
    name, V, edges, plaqs = make_torus((2, 2, 2, 2))
    E = len(edges)
    U = [rand_su2(rng) for _ in range(E)]
    res = compute_quotient_curvature(V, edges, plaqs, U, beta)
    weights = rng.normal(size=len(plaqs))
    f0 = gauge_inv_test_fn(plaqs, U, weights)
    eps = 1e-5
    # Analytic gradient
    grad_M = np.zeros(3*E)
    for idx_p, pl in enumerate(plaqs):
        pref = np.array([1.0, 0.0, 0.0, 0.0])
        Ts = []; eids = []
        for (ei, sgn) in pl:
            if sgn == +1:
                Ts.append(qAd(pref)); pref = qmul(pref, U[ei])
            else:
                pref = qmul(pref, qinv(U[ei])); Ts.append(-qAd(pref))
            eids.append(ei)
        c = pref[0]; uvec = pref[1:]
        df_dc = weights[idx_p] * (1.0 + 0.6 * c)
        for r in range(4):
            grad_M[3*eids[r]:3*eids[r]+3] += df_dc * (-Ts[r].T @ uvec)
    # Check grad_M against FD on 3 random directions!
    g_errs = []
    for _ in range(3):
        v = rng.normal(size=3*E); v /= np.linalg.norm(v)
        Up = [qmul(qexp(eps * v[3*e:3*e+3]), U[e]) for e in range(E)]
        Um = [qmul(qexp(-eps * v[3*e:3*e+3]), U[e]) for e in range(E)]
        fd_g = (gauge_inv_test_fn(plaqs, Up, weights) - gauge_inv_test_fn(plaqs, Um, weights)) / (2*eps)
        g_errs.append(abs(fd_g - float(grad_M @ v)))
    print(f"  2^4 grad_M vs FD max err: {max(g_errs):.3e}")

    def d2_dir(v):
        Up = [qmul(qexp(eps * v[3*e:3*e+3]), U[e]) for e in range(E)]
        Um = [qmul(qexp(-eps * v[3*e:3*e+3]), U[e]) for e in range(E)]
        return (gauge_inv_test_fn(plaqs, Up, weights) - 2*f0 + gauge_inv_test_fn(plaqs, Um, weights)) / (eps*eps)

    X_full = res["H_basis"] @ (res["H_basis"].T @ grad_M)
    for t in range(3):
        i = rng.integers(0, res["dimH"]); a = rng.integers(0, res["rank"]); b = rng.integers(0, res["rank"])
        vi = res["H_basis"][:, i]; wa = res["W_mat"][:, a]; wb = res["W_mat"][:, b]
        fd_hv = 0.5 * (d2_dir(vi + wa) - d2_dir(vi) - d2_dir(wa))
        # Recall: Hess_M F(E, W_a) = - < nabla_E W_a, X > = + < 0.5 [E, 2 M_L_a], X > = + < [E, M_L_a], X > = - < [X, E], M_L_a >
        # WAIT: [x, y] = 2 (x x y), and (nabla_Z W_lambda)_e = -0.5 [Z_e, 2 (M_U lambda)_e] = -[Z_e, (M_U lambda)_e]!
        # AHA! Earlier M_U lambda = 0.5*(lambda_- + Ad lambda_+), so 0.5*[Z, lambda_- + Ad lambda_+] = [Z, M_U lambda] = 2 (Z x M_U lambda)!
        # Let's print fd_hv vs an_hv directly!
        an_hv = +2.0 * np.sum(np.cross(vi.reshape(E,3), res["M_L"][:, a].reshape(E,3)) * X_full.reshape(E,3))
        fd_vv = 0.5 * (d2_dir(wa + wb) - d2_dir(wa) - d2_dir(wb))
        an_vv = +2.0 * np.sum(np.cross(wa.reshape(E,3), res["M_L"][:, b].reshape(E,3)) * X_full.reshape(E,3))
        print(f"  2^4 spot {t}: fd_hv={fd_hv:+.8f}, an_hv={an_hv:+.8f} (diff={abs(fd_hv-an_hv):.2e}) | "
              f"fd_vv={fd_vv:+.8f}, an_vv={an_vv:+.8f} (diff={abs(fd_vv-an_vv):.2e})")


def test_worst_case_configs():
    print("\n" + "=" * 72)
    print("PART 2: EXACT WORST-CASE CONFIGURATIONS ON 4D 2^4 TORUS & 3D 2^3 TORUS")
    print("=" * 72)
    rng = np.random.default_rng(101)
    for dims in [(2, 2, 2), (2, 2, 2, 2)]:
        name, V, edges, plaqs = make_torus(dims)
        E = len(edges)
        print(f"\n--- {name} (V={V}, E={E}, P={len(plaqs)}) ---")

        # Config 1: Single flipped link U_0 = -I, rest +I (plus tiny generic noise to stay in smooth stratum Q*)
        for eps_noise in [1e-3, 1e-1]:
            U = [qexp(rng.normal(scale=eps_noise, size=3)) for _ in range(E)]
            U[0] = -U[0]
            res1 = compute_quotient_curvature(V, edges, plaqs, U, 1.0)
            ev_hv = np.linalg.eigvalsh(res1["HessV_H"])
            ev_geom = np.linalg.eigvalsh(res1["R_ONeill"] + res1["R_2FF"])
            # Find critical beta where min_eig(2I + beta*HV1 + ON + 2FF) = 0
            # Generalized eigval: (2I + ON + 2FF) v = -beta HV1 v => beta_c = -1 / min_eig(G^{-1/2} HV1 G^{-1/2})
            Gmat = 2.0 * np.eye(res1["dimH"]) + res1["R_ONeill"] + res1["R_2FF"]
            evals_G, evecs_G = np.linalg.eigh(Gmat)
            Ginv_half = evecs_G @ np.diag(1.0 / np.sqrt(evals_G)) @ evecs_G.T
            M_gen = Ginv_half @ res1["HessV_H"] @ Ginv_half
            lmin_gen = float(np.linalg.eigvalsh(M_gen)[0])
            beta_c = -1.0 / lmin_gen if lmin_gen < 0 else np.inf
            print(f"  1-link flip (noise={eps_noise}): min(HV1_H)={ev_hv[0]:+.4f}, min(ON+2FF)={ev_geom[0]:+.4f}, beta_c^Q={beta_c:.5f}")

        # Config 2: Alternating checkerboard (all plaquettes -I? Put U_mu(x) = (-1)^{...} so every plaq in 1 plane is -I, or all plaqs -I)
        # In 4D on 2^4, set U_mu(x) = i*sigma_mu! Wait: for 4D, we only have 3 paulis, let's put (i, j, k, i) + noise!
        paulis = [np.array([0.,1,0,0]), np.array([0.,0,1,0]), np.array([0.,0,0,1]), np.array([0.,1,0,0])]
        # Note: if U_mu = const g_mu, then U_{mu,nu} = g_mu g_nu g_mu^{-1} g_nu^{-1} = -1 whenever g_mu != g_nu!
        d = len(dims)
        U_q8 = []
        for v in range(V):
            for mu in range(d):
                U_q8.append(qmul(qexp(rng.normal(scale=1e-2, size=3)), paulis[mu]))
        res_q8 = compute_quotient_curvature(V, edges, plaqs, U_q8, 1.0)
        # Check how many plaquettes are -1
        pl_traces = []
        for pl in plaqs:
            p = np.array([1.0, 0.0, 0.0, 0.0])
            for (ei, sgn) in pl:
                p = qmul(p, U_q8[ei] if sgn == +1 else qinv(U_q8[ei]))
            pl_traces.append(p[0])
        Gmat = 2.0 * np.eye(res_q8["dimH"]) + res_q8["R_ONeill"] + res_q8["R_2FF"]
        evals_G, evecs_G = np.linalg.eigh(Gmat)
        Ginv_half = evecs_G @ np.diag(1.0 / np.sqrt(evals_G)) @ evecs_G.T
        lmin_gen = float(np.linalg.eigvalsh(Ginv_half @ res_q8["HessV_H"] @ Ginv_half)[0])
        beta_c_q8 = -1.0 / lmin_gen if lmin_gen < 0 else np.inf
        print(f"  Uniform Q8 twisted (mean chi={np.mean(pl_traces):+.3f}): "
              f"min(HV1_H)={np.linalg.eigvalsh(res_q8['HessV_H'])[0]:+.4f}, "
              f"min(ON+2FF)={np.linalg.eigvalsh(res_q8['R_ONeill']+res_q8['R_2FF'])[0]:+.4f}, "
              f"beta_c^Q={beta_c_q8:.5f}")


def test_savvidy_and_volume_scaling():
    print("\n" + "=" * 72)
    print("PART 3: SAVVIDY CHROMOMAGNETIC FIELD & VOLUME SCALING (L = 2, 3, 4 in 3D; L = 2 in 4D)")
    print("=" * 72)
    # Test 3a: Constant abelian chromomagnetic field B in the (0,1) plane on L x L x L (3D) and 2^4 (4D)!
    # A constant B-field with quantized flux 2*pi*m / L^2 in the Cartan e_3 direction:
    #   U_0(x) = exp( -(pi * x_1 / L^2) * e_3 )? No, standard Landau gauge on T^2:
    #   U_0(x_0, x_1, ...) = I for x_0 < L-1; U_0(L-1, x_1, ...) = exp(-phi * x_1 * e_3)
    #   U_1(x_0, x_1, ...) = exp( +(phi / L) * x_0 * e_3 ) -> flux per plaquette = phi/L, total flux = phi*L = 2*pi (or pi for SO(3) twist!)
    # Even simpler: flux theta per (0,1) plaquette with L^2 * theta = pi (SO(3) half-quantum, or 2*pi full quantum!):
    #   U_1(x) = exp(theta * x_0 * e_3), U_0(L-1, x_1) = exp(-L * theta * x_1 * e_3) (all other U_0 = I, U_2 = I)!
    # Check plaquette (0,1):
    #   at x_0 < L-1: I * exp(theta*(x_0+1)*e_3) * I * exp(-theta*x_0*e_3) = exp(theta * e_3).
    #   at x_0 = L-1: exp(-L*theta*x_1*e_3) * I * exp(+L*theta*(x_1+1)*e_3) * exp(-theta*(L-1)*e_3) = exp(theta * e_3) (if L*theta*(L) = 0 mod 2*pi, i.e. L^2*theta = 2*pi!).
    print("\n[3a] Quantized constant chromomagnetic field (Savvidy / Nielsen-Olesen mode) on 3D L^3:")
    rng = np.random.default_rng(999)
    for L in [2, 3, 4]:
        name, V, edges, plaqs = make_torus((L, L, L))
        E = len(edges)
        theta = 2.0 * np.pi / (L * L)  # 1 quantum of flux => exact constant B = theta on all (0,1) plaqs!
        # Wait: for smaller B = theta, beta*B = 2*pi*beta / L^2!
        # Build link config:
        U_B = []
        strides = [1, L, L*L]
        for v in range(V):
            x0 = v % L
            x1 = (v // L) % L
            x2 = (v // (L*L)) % L
            # mu = 0:
            if x0 == L - 1:
                u0 = qexp(np.array([0.0, 0.0, -L * theta * x1]))
            else:
                u0 = np.array([1.0, 0.0, 0.0, 0.0])
            # mu = 1:
            u1 = qexp(np.array([0.0, 0.0, theta * x0]))
            # mu = 2:
            u2 = np.array([1.0, 0.0, 0.0, 0.0])
            # Add tiny generic noise 1e-3 so we are in smooth stratum
            U_B.append(qmul(qexp(rng.normal(scale=1e-3, size=3)), u0))
            U_B.append(qmul(qexp(rng.normal(scale=1e-3, size=3)), u1))
            U_B.append(qmul(qexp(rng.normal(scale=1e-3, size=3)), u2))

        res = compute_quotient_curvature(V, edges, plaqs, U_B, 1.0)
        # Verify plaquette traces on (0,1) planes:
        tr01 = []
        for idx_p, pl in enumerate(plaqs):
            if idx_p % 3 == 0:  # (0,1) plaq
                p = np.array([1.0, 0.0, 0.0, 0.0])
                for (ei, sgn) in pl:
                    p = qmul(p, U_B[ei] if sgn == +1 else qinv(U_B[ei]))
                tr01.append(p[0])
        ev_hv1 = np.linalg.eigvalsh(res["HessV_H"])
        ev_on = np.linalg.eigvalsh(res["R_ONeill"])
        ev_2ff = np.linalg.eigvalsh(res["R_2FF"])
        ev_geom = np.linalg.eigvalsh(res["R_ONeill"] + res["R_2FF"])
        # Test beta = 10, 100
        lmin_10 = np.linalg.eigvalsh(2*np.eye(res["dimH"]) + 10*res["HessV_H"] + res["R_ONeill"] + res["R_2FF"])[0]
        lmin_100 = np.linalg.eigvalsh(2*np.eye(res["dimH"]) + 100*res["HessV_H"] + res["R_ONeill"] + res["R_2FF"])[0]
        print(f"  L={L} (theta=2pi/L^2={theta:.4f}, cos={np.cos(theta):.4f}, mean_tr01={np.mean(tr01):.4f}): "
              f"min(HV1_H)={ev_hv1[0]:+.5f} | min(ON)={ev_on[0]:.4f}, min(2FF)={ev_2ff[0]:.4f}, min(ON+2FF)={ev_geom[0]:.4f} | "
              f"B_Q(10)={lmin_10:+.3f}, B_Q(100)={lmin_100:+.3f}")

    # Test 3b: Realistic Metropolis-thermalized SU(2) configurations on 2^4 torus at beta = 0.5, 1.0, 2.0, 3.0, 5.0, 10.0, 50.0
    print("\n[3b] Metropolis-thermalized 4D SU(2) configurations on 2x2x2x2 torus:")
    name, V, edges, plaqs = make_torus((2, 2, 2, 2))
    E = len(edges)
    # Build edge -> list of incident plaquettes for fast Metropolis
    inc = [[] for _ in range(E)]
    for pi, pl in enumerate(plaqs):
        for pos, (ei, sgn) in enumerate(pl):
            inc[ei].append((pi, pos, sgn))

    def plaq_staple_sum(U, ei):
        # Returns sum of staples S such that sum_{p ni ei} Re(U_ei * S_p) = sum chi2_hat(U_p)
        S = np.zeros(4)
        for (pi, pos, sgn) in inc[ei]:
            pl = plaqs[pi]
            # Product of other 3 links starting after pos
            prod = np.array([1.0, 0.0, 0.0, 0.0])
            for k in range(1, 4):
                ej, sj = pl[(pos + k) % 4]
                prod = qmul(prod, U[ej] if sj == +1 else qinv(U[ej]))
            # If sgn == +1: U_p = U_ei * prod => Re(U_ei * prod) = <U_ei, prod^{-1}>!
            # Wait: Re(q * r) = q0*r0 - q1*r1 - q2*r2 - q3*r3 = <q, qinv(r)>!
            # If sgn == -1: U_p = U_ei^{-1} * prod => Re(U_ei^{-1} * prod) = <U_ei, prod>!
            if sgn == +1:
                S += qinv(prod)
            else:
                S += prod
        return S

    for beta in [0.5, 1.0, 2.0, 3.0, 5.0, 10.0, 50.0]:
        U = [np.array([1.0, 0.0, 0.0, 0.0]) for _ in range(E)]
        step = min(1.5, 1.8 / np.sqrt(max(beta, 0.5)))
        # 120 sweeps of Metropolis
        for sweep in range(120):
            for ei in range(E):
                S = plaq_staple_sum(U, ei)
                old_act = beta * float(np.dot(U[ei], S))
                cand = qmul(qexp(rng.normal(scale=step, size=3)), U[ei])
                cand /= np.linalg.norm(cand)
                new_act = beta * float(np.dot(cand, S))
                if new_act >= old_act or rng.random() < np.exp(new_act - old_act):
                    U[ei] = cand
        # Measure 3 snapshots separated by 15 sweeps
        lmins_hv = []; lmins_geom = []; lmins_bq = []; chis = []; lmins_up = []
        for snap in range(3):
            for sweep in range(15):
                for ei in range(E):
                    S = plaq_staple_sum(U, ei)
                    old_act = beta * float(np.dot(U[ei], S))
                    cand = qmul(qexp(rng.normal(scale=step, size=3)), U[ei])
                    cand /= np.linalg.norm(cand)
                    new_act = beta * float(np.dot(cand, S))
                    if new_act >= old_act or rng.random() < np.exp(new_act - old_act):
                        U[ei] = cand
            # Mean plaquette
            cp = []
            for pl in plaqs:
                p = np.array([1.0, 0.0, 0.0, 0.0])
                for (ei, sgn) in pl:
                    p = qmul(p, U[ei] if sgn == +1 else qinv(U[ei]))
                cp.append(p[0])
            chis.append(np.mean(cp))
            res = compute_quotient_curvature(V, edges, plaqs, U, beta)
            lmins_up.append(float(np.linalg.eigvalsh(res["HessV_full"])[0]) + 2.0)
            lmins_hv.append(float(np.linalg.eigvalsh(res["HessV_H"])[0]))
            lmins_geom.append(float(np.linalg.eigvalsh(res["R_ONeill"] + res["R_2FF"])[0]))
            lmins_bq.append(float(np.linalg.eigvalsh(res["B_Q"])[0]))
        print(f"  beta={beta:5.1f} | <chi>={np.mean(chis):.4f} | up_BQ={np.mean(lmins_up):+8.3f} | "
              f"H_HV={np.mean(lmins_hv):+8.3f} | min(ON+2FF)={np.mean(lmins_geom):+7.3f} | "
              f"min_BQ={np.mean(lmins_bq):+8.3f} (range [{min(lmins_bq):+.2f}, {max(lmins_bq):+.2f}])")

    # Test 3c: Metropolis-thermalized 3D SU(2) on L=2, 3, 4 at beta=10.0 to see L-scaling of min_BQ & H_HV!
    print("\n[3c] Volume scaling on Metropolis-thermalized 3D L^3 tori at beta = 10.0:")
    for L in [2, 3, 4]:
        name, V, edges, plaqs = make_torus((L, L, L))
        E = len(edges)
        inc3 = [[] for _ in range(E)]
        for pi, pl in enumerate(plaqs):
            for pos, (ei, sgn) in enumerate(pl):
                inc3[ei].append((pi, pos, sgn))
        def staple3(U, ei):
            S = np.zeros(4)
            for (pi, pos, sgn) in inc3[ei]:
                pl = plaqs[pi]
                prod = np.array([1.0, 0.0, 0.0, 0.0])
                for k in range(1, 4):
                    ej, sj = pl[(pos + k) % 4]
                    prod = qmul(prod, U[ej] if sj == +1 else qinv(U[ej]))
                S += qinv(prod) if sgn == +1 else prod
            return S
        beta = 10.0
        U = [np.array([1.0, 0.0, 0.0, 0.0]) for _ in range(E)]
        step = 1.8 / np.sqrt(beta)
        for sweep in range(80):
            for ei in range(E):
                S = staple3(U, ei)
                old_a = beta * float(np.dot(U[ei], S))
                cand = qmul(qexp(rng.normal(scale=step, size=3)), U[ei])
                cand /= np.linalg.norm(cand)
                new_a = beta * float(np.dot(cand, S))
                if new_a >= old_a or rng.random() < np.exp(new_a - old_a):
                    U[ei] = cand
        res = compute_quotient_curvature(V, edges, plaqs, U, beta)
        ev_up = np.linalg.eigvalsh(res["HessV_full"])[0] + 2.0
        ev_hv = np.linalg.eigvalsh(res["HessV_H"])
        ev_on = np.linalg.eigvalsh(res["R_ONeill"])
        ev_2ff = np.linalg.eigvalsh(res["R_2FF"])
        ev_geom = np.linalg.eigvalsh(res["R_ONeill"] + res["R_2FF"])
        ev_bq, vec_bq = np.linalg.eigh(res["B_Q"])
        v0 = vec_bq[:, 0]
        print(f"  3D L={L} (dimH={res['dimH']:3d}): up_BQ={ev_up:+7.2f} | H_HV={ev_hv[0]:+7.3f} | "
              f"min(ON)={ev_on[0]:.3f}, min(2FF)={ev_2ff[0]:.3f}, min(ON+2FF)={ev_geom[0]:.3f} | "
              f"min_BQ={ev_bq[0]:+7.3f} [HV={v0@res['HessV_H']@v0:+.2f}, ON={v0@res['R_ONeill']@v0:+.2f}, 2FF={v0@res['R_2FF']@v0:+.2f}]")

if __name__ == "__main__":
    verify_F1_exact()
    test_worst_case_configs()
    test_savvidy_and_volume_scaling()
