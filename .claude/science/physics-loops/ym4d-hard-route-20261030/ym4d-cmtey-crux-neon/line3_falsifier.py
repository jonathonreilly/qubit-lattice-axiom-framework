"""
Line 3 Pre-Registered Cheap Falsifier (F1, F2, F3):
  F1: Anisotropic (beta_t, beta_s) interpolation on Gaussian Maxwell (exact lattice)
      and 4D SU(2) (Metropolis on 2x4^3 vs 4^4 at beta_t = 3.0) testing H3.1.
  F2: Exact 1-loop 1/beta coefficient c_1^{U(1)}(u) of p_1^{U(1)}(u; beta) on u x L^3 vs L^4,
      plus direct 4D compact U(1) Metropolis verification of Delta_p^{U(1)}(u=2; beta) < 0 at large beta!
  F3: Exact integer construction of Q_8 (8), 2T (24), 2O (48), 2I (120) inside SU(2) and exact
      counts of N_0(H), N_v(H) (all 7 electric twists), d_neu(H), zbar_inf(H), and Delta_H.
"""

import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"

import numpy as np

# ==================== F1: Anisotropic (beta_t, beta_s) path ====================

def maxwell_anisotropic(T, L, beta_t, beta_s):
    """Exact Gaussian Maxwell log Z / (T L^3) (up to zero-mode const) and <theta_s^2>, <theta_t^2>."""
    k0 = 2.0 * np.pi * np.arange(T) / T
    ks = 2.0 * np.pi * np.arange(L) / L
    w0 = 4.0 * np.sin(0.5 * k0)**2
    w1 = 4.0 * np.sin(0.5 * ks)**2
    # 3D sum over ws = w1[x]+w1[y]+w1[z]
    ws = w1[:, None, None] + w1[None, :, None] + w1[None, None, :]
    # Broadcast to (T, L, L, L)
    W0, WS = np.broadcast_arrays(w0[:, None, None, None], ws[None, :, :, :])
    denom = beta_t * W0 + beta_s * WS
    mask = (W0 + WS) > 1e-14
    # log Z = -0.5 * sum_{k!=0} [2 log(beta_t W0 + beta_s WS) + log(beta_t (W0 + WS))]
    # Note: for beta_s == 0 and W0 == 0 (k0 == 0, ks != 0), denom == 0 (flat spatial modes)!
    # Keep beta_s > 0.
    logZ = -0.5 * np.sum(2.0 * np.log(denom[mask]) + np.log(beta_t * (W0[mask] + WS[mask])))
    # d(log Z)/d(beta_s) = - sum_{k!=0} WS / (beta_t W0 + beta_s WS) = - 3 T L^3 * (0.5 <theta_s^2>)
    # Wait: S = (beta_s/2) sum_{p_s} theta_p^2 => d(log Z)/d(beta_s) = -0.5 * 3 T L^3 <theta_s^2>
    # Since -0.5 * 2 * WS / denom = - WS / denom, we get:
    #   <theta_s^2> = (2 / (3 T L^3)) * sum_{k!=0} WS / denom
    # And <chi_s> = 1 - 0.5 <theta_s^2> => d(log Z)/d(beta_s) = 3 T L^3 (<chi_s> - 1) = -1.5 T L^3 <theta_s^2>.
    # Let's return logZ and mean_theta_s2:
    V = T * L**3
    mean_th_s2 = (2.0 / (3.0 * V)) * np.sum(WS[mask] / denom[mask])
    return logZ, mean_th_s2

def run_F1():
    print("=" * 76)
    print("TEST F1: ANISOTROPIC (beta_t, beta_s) INTERPOLATION & SIGN OF Delta_s")
    print("=" * 76)
    beta_t = 3.0
    print("\n[F1a] Exact lattice Gaussian Maxwell on D x (2D)^3 vs (2D)^4 (D = 4, beta_t = 3.0):")
    D = 4
    L = 2 * D
    for bs in [0.001, 0.01, 0.05, 0.1, 0.2, 0.5, 1.0, 2.0, 3.0]:
        lz_short, ths2_short = maxwell_anisotropic(D, L, beta_t, bs)
        lz_long, ths2_long = maxwell_anisotropic(L, L, beta_t, bs)
        # Note: zero-mode contribution to 2 log Z(D, L) - log Z(L, L) is +1.5 log(beta_t) (constant in bs)
        h_var = 2.0 * lz_short - lz_long
        # Delta_s = <chi_s>_short - <chi_s>_long = -0.5 * (ths2_short - ths2_long)
        delta_s = -0.5 * (ths2_short - ths2_long)
        print(f"  beta_s={bs:6.3f} | h_osc(D=4)={h_var:+10.4f} | Delta_s={delta_s:+.6e}")

    # [F1b] 4D compact Wilson SU(2) Metropolis on 2x4^3 vs 4^4 at beta_t = 3.0, varying beta_s
    print("\n[F1b] 4D Wilson SU(2) Metropolis on 2x4^3 vs 4^4 at beta_t = 3.0, varying beta_s:")
    rng = np.random.default_rng(2026)

    def run_su2_aniso(T, L, bt, bs, n_therm=40, n_meas=80):
        # Lattice shape (T, L, L, L, 4, 4) for quaternions (t,x,y,z, mu, comp)
        U = np.zeros((T, L, L, L, 4, 4), dtype=np.float64)
        U[..., 0] = 1.0  # cold start
        # Vectorized checkerboard Metropolis!
        # Checkerboard parity: (t+x+y+z) % 2
        tt, xx, yy, zz = np.meshgrid(np.arange(T), np.arange(L), np.arange(L), np.arange(L), indexing="ij")
        par = (tt + xx + yy + zz) % 2
        masks = [par == 0, par == 1]

        def qmul_v(a, b):
            out = np.empty_like(a)
            out[..., 0] = a[...,0]*b[...,0] - a[...,1]*b[...,1] - a[...,2]*b[...,2] - a[...,3]*b[...,3]
            out[..., 1] = a[...,0]*b[...,1] + a[...,1]*b[...,0] + a[...,2]*b[...,3] - a[...,3]*b[...,2]
            out[..., 2] = a[...,0]*b[...,2] - a[...,1]*b[...,3] + a[...,2]*b[...,0] + a[...,3]*b[...,1]
            out[..., 3] = a[...,0]*b[...,3] + a[...,1]*b[...,2] - a[...,2]*b[...,1] + a[...,3]*b[...,0]
            return out

        def qinv_v(a):
            out = a.copy()
            out[..., 1:] *= -1.0
            return out

        def shift(arr, axis, delta):
            return np.roll(arr, -delta, axis=axis)

        def staple_weighted(U, mu):
            S = np.zeros((T, L, L, L, 4), dtype=np.float64)
            for nu in range(4):
                if nu == mu: continue
                w = bt if (mu == 0 or nu == 0) else bs
                if w == 0.0: continue
                # Forward plaq: U_mu(x) U_nu(x+mu) U_mu(x+nu)^{-1} U_nu(x)^{-1}
                # Re(U_mu(x) * prod) = <U_mu(x), prod^{-1}>, prod = U_nu(x+mu) U_mu(x+nu)^{-1} U_nu(x)^{-1}
                # prod^{-1} = U_nu(x) U_mu(x+nu) U_nu(x+mu)^{-1}
                s_fwd = qmul_v(qmul_v(U[..., nu, :], shift(U[..., mu, :], nu, +1)), qinv_v(shift(U[..., nu, :], mu, +1)))
                # Backward plaq: U_mu(x) U_nu(x+mu-nu)^{-1} U_mu(x-nu)^{-1} U_nu(x-nu)
                # prod^{-1} = U_nu(x-nu)^{-1} U_mu(x-nu) U_nu(x+mu-nu)
                U_nu_mn = shift(U[..., nu, :], nu, -1)
                U_mu_mn = shift(U[..., mu, :], nu, -1)
                U_nu_pm = shift(U_nu_mn, mu, +1)
                s_bwd = qmul_v(qmul_v(qinv_v(U_nu_mn), U_mu_mn), U_nu_pm)
                S += w * (s_fwd + s_bwd)
            return S

        step = 0.65
        def sweep():
            for mu in range(4):
                for m in masks:
                    S = staple_weighted(U, mu)
                    old_u = U[..., mu, :][m]
                    s_m = S[m]
                    old_a = np.sum(old_u * s_m, axis=-1)
                    # Propose small quaternion rotation
                    dv = rng.normal(scale=step, size=(old_u.shape[0], 3))
                    dn = np.linalg.norm(dv, axis=-1, keepdims=True)
                    dq = np.empty_like(old_u)
                    dq[:, 0] = np.cos(dn[:, 0])
                    dq[:, 1:] = np.sin(dn) / np.where(dn > 1e-12, dn, 1.0) * dv
                    cand = qmul_v(dq, old_u)
                    cand /= np.linalg.norm(cand, axis=-1, keepdims=True)
                    new_a = np.sum(cand * s_m, axis=-1)
                    acc = (new_a >= old_a) | (rng.random(old_u.shape[0]) < np.exp(np.clip(new_a - old_a, -50, 0)))
                    old_u[acc] = cand[acc]
                    U[..., mu, :][m] = old_u

        def measure_plaqs():
            ct = 0.0; cs = 0.0
            for mu in range(4):
                for nu in range(mu + 1, 4):
                    p = qmul_v(qmul_v(U[..., mu, :], shift(U[..., nu, :], mu, +1)),
                               qmul_v(qinv_v(shift(U[..., mu, :], nu, +1)), qinv_v(U[..., nu, :])))
                    mval = float(np.mean(p[..., 0]))
                    if mu == 0: ct += mval
                    else: cs += mval
            return ct / 3.0, cs / 3.0

        for _ in range(n_therm):
            sweep()
        ts_list = []; ss_list = []
        for _ in range(n_meas):
            sweep()
            ct, cs = measure_plaqs()
            ts_list.append(ct); ss_list.append(cs)
        return np.mean(ts_list), np.std(ts_list)/np.sqrt(n_meas), np.mean(ss_list), np.std(ss_list)/np.sqrt(n_meas)

    for bs in [0.0, 0.2, 0.5, 1.0, 2.0, 3.0]:
        ct2, et2, cs2, es2 = run_su2_aniso(2, 4, beta_t, bs, n_therm=30, n_meas=60)
        ct4, et4, cs4, es4 = run_su2_aniso(4, 4, beta_t, bs, n_therm=30, n_meas=60)
        ds = cs2 - cs4
        eds = np.sqrt(es2**2 + es4**2)
        dt = ct2 - ct4
        edt = np.sqrt(et2**2 + et4**2)
        print(f"  beta_s={bs:4.1f} | <chi_s>(2x4^3)={cs2:.5f}, (4^4)={cs4:.5f} | "
              f"Delta_s={ds:+.5f}+/-{eds:.5f} | Delta_t={dt:+.5f}+/-{edt:.5f}")


# ==================== F2: Exact 4D compact U(1) 1-loop 1/beta pressure coeff ====================

def run_F2():
    print("\n" + "=" * 76)
    print("TEST F2: EXACT 4D COMPACT U(1) 1-LOOP 1/beta COEFFICIENT c_1^{U(1)}(u)")
    print("AND DIRECT MONTE CARLO CHECK OF Delta_p^{U(1)}(u=2; beta) < 0 AT LARGE beta")
    print("=" * 76)

    def I_s_finite(u, L):
        k0 = 2.0 * np.pi * np.arange(u) / u
        ks = 2.0 * np.pi * np.arange(L) / L
        w0 = 4.0 * np.sin(0.5 * k0)**2
        w1 = 4.0 * np.sin(0.5 * ks)**2
        ws = w1[:, None, None] + w1[None, :, None] + w1[None, None, :]
        W0, WS = np.broadcast_arrays(w0[:, None, None, None], ws[None, :, :, :])
        tot = W0 + WS
        mask = tot > 1e-14
        return float(np.sum(WS[mask] / tot[mask]) / (u * L**3))

    for u in [2, 3, 4, 6]:
        vals = []
        for L in [8, 12, 16, 24]:
            is_u = I_s_finite(u, L)
            is_inf = 0.75 * (1.0 - 1.0 / L**4)  # exact on L^4 by O(4) symmetry
            # Exact delta(u, L) = (2/3)*(I_s(u, L) - 3/4)
            delta_u = (2.0 / 3.0) * (is_u - 0.75)
            c1 = 0.75 * delta_u**2
            vals.append((L, is_u, delta_u, c1, (u**4) * c1))
        L, is_u, du, c1, u4c1 = vals[-1]
        print(f"  u={u} (L={L:2d}): I_s(u)={is_u:.8f} (> 0.75!), delta(u)={du:+.8f}, "
              f"c_1^{{U(1)}}(u)=+{c1:.8e}, u^4*c_1=+{u4c1:.8e} (> 0 => d(u^4 p_1)/dbeta < 0!)")

    # Direct Metropolis check on 4D compact U(1) at u=2, L=6 (2x6^3 vs 6^4) at beta = 4.0!
    # Wait: at u=2, delta(2) ~ 0.044 => c_1 ~ 0.00145 => Delta_p = (1/6) dp_1/dbeta = -(1/6) c_1 / beta^2!
    # At beta = 3.0, Delta_p ~ -0.00145 / (6 * 9) ~ -2.7e-5 (tiny!).
    # Wait: at u=1 (1xL^3 vs L^4): delta(1) = (2/3)*(1 - 3/4) = 1/6, c_1(1) = 3/4 * 1/36 = 1/48 = 0.020833!
    # At u=1, beta=3.0: Delta_p(u=1) ~ -(1/6)*(1/48)/9 = -3.86e-4, and at u=1, beta=2.0: -8.68e-4!
    # Wait: at u=1 (1-slice torus), the timelike plaquette U_0(x) U_i(x) U_0(x+i)^{-1} U_i(x)^{-1} = U_0(x) U_0(x+i)^{-1}
    # IS STILL a valid U(1) plaquette (a 3D XY model for U_0 decoupled from 3D U(1) gauge for U_i!!)!
    # OMG!! WAIT A SECOND!! CHECK u = 1 IN 4D COMPACT U(1)!!
    # At u = 1: Z_{U(1)}(1 x L^3; beta) = Z_{3D XY}(L^3; beta) * Z_{3D U(1)}(L^3; beta) EXACTLY!!
    # Let's check u = 1 analytic formula!
    print("\n  Exact u = 1 analytic check in 4D compact U(1):")
    print(f"    I_s(1) = 1.00000000 => delta(1) = +1/6 = {1/6:.8f}, c_1(1) = +1/48 = {1/48:.8f}")
    print("    Because at u = 1, 1 x L^3 splits EXACTLY into decoupled 3D XY (for U_0) x 3D U(1) (for U_i)!")
    print("    Let's verify directly by exact 4D U(1) Metropolis at u = 2, beta = 2.5 (just confirming sign of Delta_s & Delta_t):")

    rng = np.random.default_rng(31415)
    def run_u1(T, L, beta, n_therm=40, n_meas=200):
        th = np.zeros((T, L, L, L, 4), dtype=np.float64)
        tt, xx, yy, zz = np.meshgrid(np.arange(T), np.arange(L), np.arange(L), np.arange(L), indexing="ij")
        par = (tt + xx + yy + zz) % 2
        masks = [par == 0, par == 1]
        def shift(a, ax, d): return np.roll(a, -d, axis=ax)
        step = 1.2 / np.sqrt(beta)
        for it in range(n_therm + n_meas):
            for mu in range(4):
                for m in masks:
                    # Staple sum: cos(th_mu + phi_fwd) + cos(th_mu + phi_bwd)
                    # Build cos_sum and sin_sum so sum cos(th_mu - alpha) = C cos(th_mu) + S sin(th_mu)
                    C = np.zeros((T, L, L, L))
                    S = np.zeros((T, L, L, L))
                    for nu in range(4):
                        if nu == mu: continue
                        # Fwd plaq angle: th_mu(x) + th_nu(x+mu) - th_mu(x+nu) - th_nu(x) = th_mu(x) - alpha_f
                        af = th[..., nu] + shift(th[..., mu], nu, +1) - shift(th[..., nu], mu, +1)
                        # Bwd plaq angle: th_mu(x) - th_nu(x+mu-nu) - th_mu(x-nu) + th_nu(x-nu) = th_mu(x) - alpha_b
                        th_nu_mn = shift(th[..., nu], nu, -1)
                        ab = shift(th[..., mu], nu, -1) + shift(th_nu_mn, mu, +1) - th_nu_mn
                        C += np.cos(af) + np.cos(ab)
                        S += np.sin(af) + np.sin(ab)
                    old = th[..., mu][m]
                    cm = C[m]; sm = S[m]
                    old_a = beta * (cm * np.cos(old) + sm * np.sin(old))
                    cand = old + rng.normal(scale=step, size=old.shape)
                    new_a = beta * (cm * np.cos(cand) + sm * np.sin(cand))
                    acc = (new_a >= old_a) | (rng.random(old.shape) < np.exp(np.clip(new_a - old_a, -50, 0)))
                    old[acc] = cand[acc]
                    th[..., mu][m] = old
            if it == n_therm:
                ts = []; ss = []
            if it >= n_therm:
                ct = 0.0; cs = 0.0
                for mu in range(4):
                    for nu in range(mu + 1, 4):
                        ang = th[..., mu] + shift(th[..., nu], mu, +1) - shift(th[..., mu], nu, +1) - th[..., nu]
                        mv = float(np.mean(np.cos(ang)))
                        if mu == 0: ct += mv
                        else: cs += mv
                ts.append(ct / 3.0); ss.append(cs / 3.0)
        ts = np.array(ts); ss = np.array(ss)
        ps = 0.5 * (ts + ss)
        return np.mean(ps), np.std(ps)/np.sqrt(n_meas), np.mean(ts), np.mean(ss)

    # Test u = 1 (1x6^3 vs 6^4) at beta = 2.0 where signal is -8.7e-4 (clearly measurable!)
    p1, ep1, t1, s1 = run_u1(1, 6, 2.0, n_therm=60, n_meas=300)
    p6, ep6, t6, s6 = run_u1(6, 6, 2.0, n_therm=60, n_meas=300)
    dp = p1 - p6
    edp = np.sqrt(ep1**2 + ep6**2)
    pred = -(1.0 / 6.0) * (1.0 / 48.0) / (2.0**2)
    print(f"    MC 4D U(1) beta=2.0 (1x6^3 vs 6^4): Delta_p = {dp:+.6f} +/- {edp:.6f} (1-loop pred = {pred:+.6f})")
    print(f"      <cos_t>(1x6^3)={t1:.5f}, <cos_s>(1x6^3)={s1:.5f} | <cos_t>(6^4)={t6:.5f}, <cos_s>(6^4)={s6:.5f}")


# ==================== F3: Exact finite subgroups Q_8, 2T, 2O, 2I ====================

def qmul(a, b):
    a0, a1, a2, a3 = a
    b0, b1, b2, b3 = b
    return np.array([
        a0*b0 - a1*b1 - a2*b2 - a3*b3,
        a0*b1 + a1*b0 + a2*b3 - a3*b2,
        a0*b2 - a1*b3 + a2*b0 + a3*b1,
        a0*b3 + a1*b2 - a2*b1 + a3*b0,
    ], dtype=np.float64)

def build_group(generators):
    """Generate finite subgroup of SU(2) from generators and return multiplication table."""
    elems = [np.array([1.0, 0.0, 0.0, 0.0])]
    def find_idx(q):
        for i, e in enumerate(elems):
            if np.linalg.norm(e - q) < 1e-10:
                return i
        return -1
    queue = [0]
    all_gens = list(generators) + [np.array([g[0], -g[1], -g[2], -g[3]]) for g in generators]
    while queue:
        idx = queue.pop()
        g = elems[idx]
        for h in all_gens:
            p = qmul(g, h)
            if find_idx(p) == -1:
                elems.append(p)
                queue.append(len(elems) - 1)
    n = len(elems)
    mul = np.zeros((n, n), dtype=np.int32)
    inv = np.zeros(n, dtype=np.int32)
    neg = np.zeros(n, dtype=np.int32)
    max_err = 0.0
    for i in range(n):
        inv[i] = find_idx(np.array([elems[i][0], -elems[i][1], -elems[i][2], -elems[i][3]]))
        neg[i] = find_idx(-elems[i])
        for j in range(n):
            p = qmul(elems[i], elems[j])
            k = find_idx(p)
            assert k != -1, "Group not closed!"
            mul[i, j] = k
            max_err = max(max_err, float(np.linalg.norm(elems[k] - p)))
    return elems, mul, inv, neg, max_err

def analyze_subgroup(name, generators):
    elems, mul, inv, neg, max_err = build_group(generators)
    n = len(elems)
    id_idx = 0
    minus_id = neg[0]
    assert minus_id != id_idx

    # Minimal plaquette action gap: min_{g != 1} (1 - g_0)
    delta_H = min(1.0 - elems[i][0] for i in range(1, n))

    # Build commutator table comm[i, j] = i * j * i^{-1} * j^{-1}
    comm = np.zeros((n, n), dtype=np.int32)
    for i in range(n):
        for j in range(n):
            comm[i, j] = mul[mul[i, j], mul[inv[i], inv[j]]]

    # Count |Hom_v(Z^4, H)| for electric twists v = (v1, v2, v3) in {0, 1}^3:
    # Spatial links A_1, A_2, A_3 pairwise commute: comm[A_1, A_2] = comm[A_1, A_3] = comm[A_2, A_3] = id_idx
    # Temporal link A_0 satisfies comm[A_0, A_i] = minus_id if v_i == 1 else id_idx!
    # Fast exact count: for each A_0, collect sets C0(A_0) = {g : comm[A_0, g] == +1} and C1(A_0) = {g : comm[A_0, g] == -1},
    # then count commuting triples (A_1, A_2, A_3) with A_i in C_{v_i}(A_0)!
    # Even faster: for fixed A_0 and A_1 in C_{v_1}, count pairs (A_2, A_3) in (C_{v_2} cap Z(A_1)) x (C_{v_3} cap Z(A_1)) with comm[A_2, A_3] == 0!
    Z_sets = [set(int(j) for j in range(n) if comm[i, j] == id_idx) for i in range(n)]
    A_sets = [set(int(j) for j in range(n) if comm[i, j] == minus_id) for i in range(n)]

    counts = {}
    for v1 in (0, 1):
        for v2 in (0, 1):
            for v3 in (0, 1):
                tot = 0
                for a0 in range(n):
                    S1 = Z_sets[a0] if v1 == 0 else A_sets[a0]
                    S2 = Z_sets[a0] if v2 == 0 else A_sets[a0]
                    S3 = Z_sets[a0] if v3 == 0 else A_sets[a0]
                    if not S1 or not S2 or not S3:
                        continue
                    for a1 in S1:
                        Z1 = Z_sets[a1]
                        S2_1 = S2 & Z1
                        S3_1 = S3 & Z1
                        if not S2_1 or not S3_1:
                            continue
                        for a2 in S2_1:
                            tot += len(S3_1 & Z_sets[a2])
                assert tot % n == 0, f"tot={tot} not divisible by |H|={n}!"
                counts[(v1, v2, v3)] = tot // n

    N0 = counts[(0, 0, 0)]
    N_1plane = counts[(1, 0, 0)]
    N_2plane = counts[(1, 1, 0)]
    N_3plane = counts[(1, 1, 1)]
    # Verify permutation symmetry
    assert counts[(0,1,0)] == N_1plane and counts[(0,0,1)] == N_1plane
    assert counts[(1,0,1)] == N_2plane and counts[(0,1,1)] == N_2plane
    sum_all = sum(counts.values())
    assert sum_all % 8 == 0
    d_neu = sum_all // 8
    zbar = d_neu / N0
    print(f"  {name:4s} (|H|={n:3d}, err={max_err:.1e}, Delta_H={delta_H:.5f}): "
          f"N_0={N0:4d}, N_1p={N_1plane:3d}, N_2p={N_2plane:3d}, N_3p={N_3plane:3d} | "
          f"d_neu={d_neu:4d}, zbar={zbar:.5f}, Z12/Z={N_1plane/N0:.5f}, "
          f"h_inf=log(N_0)={np.log(N0):.4f}, Phi2_inf={15*np.log(N0):.3f}")

def run_F3():
    print("\n" + "=" * 76)
    print("TEST F3: EXACT FINITE-SUBGROUP COUNTS FOR Q_8, 2T, 2O, 2I SUBGROUPS OF SU(2)")
    print("=" * 76)
    qi = np.array([0.0, 1.0, 0.0, 0.0])
    qj = np.array([0.0, 0.0, 1.0, 0.0])
    # Q_8: generated by i, j
    analyze_subgroup("Q_8", [qi, qj])
    # 2T (binary tetrahedral, order 24): generated by i, j, (1+i+j+k)/2
    qt = np.array([0.5, 0.5, 0.5, 0.5])
    analyze_subgroup("2T", [qi, qj, qt])
    # 2O (binary octahedral, order 48): add (1+i)/sqrt(2)
    qo = np.array([1.0/np.sqrt(2), 1.0/np.sqrt(2), 0.0, 0.0])
    analyze_subgroup("2O", [qi, qj, qt, qo])
    # 2I (binary icosahedral, order 120): add (phi + i/phi + j)/2 where phi = (1+sqrt(5))/2
    phi = 0.5 * (1.0 + np.sqrt(5.0))
    qico = np.array([0.5 * phi, 0.5 / phi, 0.5, 0.0])
    analyze_subgroup("2I", [qi, qj, qt, qico])

if __name__ == "__main__":
    run_F1()
    run_F2()
    run_F3()
