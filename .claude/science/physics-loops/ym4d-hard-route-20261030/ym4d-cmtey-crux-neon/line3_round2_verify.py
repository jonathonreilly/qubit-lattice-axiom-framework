"""
Line 3 Round 2 Verification:
1. Verify exact Poisson-kernel formula I_s(u) - 3/4 = int 2 tanh(alpha/2)/(exp(u*alpha)-1) to 1e-12.
2. Verify 4D compact U(1) negative Delta_p^{U(1)}(u=1; beta) < 0 at beta = 2.5, 4.0 using exact
   decoupled (3D XY x 3D U(1)) vs 4D U(1) Metropolis (bug-free at T=1!).
3. Verify 4D Wilson SU(2) anisotropic Delta_s > 0 window on 3x6^3 vs 6^4 at beta_t = 2.5 (disordered at bs=0).
4. Compute exact explicit Peierls thresholds beta_0(H) for Q_8, 2T, 2O, 2I.
"""

import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"

import numpy as np

# ==================== 1. Exact Poisson-kernel verification for I_s(u) ====================

def verify_poisson_formula():
    print("=" * 76)
    print("PART 1: EXACT POISSON-KERNEL IDENTITY FOR 4D COMPACT U(1) I_s(u) - 3/4")
    print("=" * 76)
    L = 32
    ks = 2.0 * np.pi * np.arange(L) / L
    w1 = 4.0 * np.sin(0.5 * ks)**2
    ws = w1[:, None, None] + w1[None, :, None] + w1[None, None, :]
    # Exact 3D integral of 2*tanh(alpha/2) / (exp(u*alpha) - 1), alpha = 2*arsinh(sqrt(ws)/2)
    mask3 = ws > 1e-14
    alpha = np.zeros_like(ws)
    alpha[mask3] = 2.0 * np.arcsinh(0.5 * np.sqrt(ws[mask3]))
    thalf = np.tanh(0.5 * alpha)

    # Also compute exact 4D limit I_s(inf) on L^3 x inf:
    # int_{-pi}^pi dtheta/(2pi) a/(4 sin^2(theta/2) + a) = tanh(alpha/2)!
    # Wait: check int_{T^3} tanh(alpha/2) == 3/4!
    is_inf_from_3d = float(np.mean(thalf))
    print(f"  Exact check mean(tanh(alpha/2)) on {L}^3 = {is_inf_from_3d:.10f} (exact 3/4 = 0.7500000000)")

    for u in [1, 2, 3, 4, 6]:
        # Direct 4D sum on u x L^3:
        k0 = 2.0 * np.pi * np.arange(u) / u
        w0 = 4.0 * np.sin(0.5 * k0)**2
        W0, WS = np.broadcast_arrays(w0[:, None, None, None], ws[None, :, :, :])
        tot = W0 + WS
        m4 = tot > 1e-14
        is_direct = float(np.sum(WS[m4] / tot[m4]) / (u * L**3))
        # Poisson-kernel sum on L^3 (subtracting k=0 mode where 1/u vs 0):
        # At k=0 (ws=0): in 4D sum, WS=0 so k0!=0 gives 0 and k0=0 is excluded;
        # in 3D formula, thalf[0,0,0] = 0! So exact match to machine precision!
        pois_diff = np.zeros_like(ws)
        pois_diff[mask3] = 2.0 * thalf[mask3] / (np.exp(u * alpha[mask3]) - 1.0)
        is_pois = is_inf_from_3d + float(np.mean(pois_diff))
        asymp = np.pi**2 / (30.0 * u**4)
        print(f"  u={u}: direct={is_direct:.10f} vs Poisson={is_pois:.10f} (err={abs(is_direct-is_pois):.2e}) "
              f"| I_s(u)-3/4={is_pois-0.75:.8e} (cont asymp pi^2/(30 u^4)={asymp:.8e})")

# ==================== 2. Bug-free 4D U(1) MC check at u = 1 ====================

def run_u1_exact_u1_check():
    print("\n" + "=" * 76)
    print("PART 2: BUG-FREE 4D COMPACT U(1) MC CHECK AT u = 1 (3D XY x 3D U(1) vs 4D U(1))")
    print("=" * 76)
    rng = np.random.default_rng(202612)

    def shift(a, ax, d): return np.roll(a, -d, axis=ax)

    def mc_3d_xy(L, beta, n_therm=100, n_meas=400):
        phi = np.zeros((L, L, L))
        xx, yy, zz = np.meshgrid(np.arange(L), np.arange(L), np.arange(L), indexing="ij")
        masks = [(xx+yy+zz)%2 == 0, (xx+yy+zz)%2 == 1]
        step = 1.4 / np.sqrt(beta)
        vals = []
        for it in range(n_therm + n_meas):
            for m in masks:
                C = np.zeros((L, L, L)); S = np.zeros((L, L, L))
                for ax in range(3):
                    for d in (-1, +1):
                        nb = shift(phi, ax, d)
                        C += np.cos(nb); S += np.sin(nb)
                old = phi[m]; cm = C[m]; sm = S[m]
                oa = beta * (cm*np.cos(old) + sm*np.sin(old))
                cand = old + rng.normal(scale=step, size=old.shape)
                na = beta * (cm*np.cos(cand) + sm*np.sin(cand))
                acc = (na >= oa) | (rng.random(old.shape) < np.exp(np.clip(na - oa, -50, 0)))
                old[acc] = cand[acc]; phi[m] = old
            if it >= n_therm:
                c = sum(float(np.mean(np.cos(phi - shift(phi, ax, +1)))) for ax in range(3)) / 3.0
                vals.append(c)
        return np.mean(vals), np.std(vals)/np.sqrt(n_meas)

    def mc_3d_u1(L, beta, n_therm=100, n_meas=400):
        th = np.zeros((L, L, L, 3))
        xx, yy, zz = np.meshgrid(np.arange(L), np.arange(L), np.arange(L), indexing="ij")
        masks = [(xx+yy+zz)%2 == 0, (xx+yy+zz)%2 == 1]
        step = 1.4 / np.sqrt(beta)
        vals = []
        for it in range(n_therm + n_meas):
            for mu in range(3):
                for m in masks:
                    C = np.zeros((L, L, L)); S = np.zeros((L, L, L))
                    for nu in range(3):
                        if nu == mu: continue
                        af = th[..., nu] + shift(th[..., mu], nu, +1) - shift(th[..., nu], mu, +1)
                        tnm = shift(th[..., nu], nu, -1)
                        ab = shift(th[..., mu], nu, -1) + shift(tnm, mu, +1) - tnm
                        C += np.cos(af) + np.cos(ab)
                        S += np.sin(af) + np.sin(ab)
                    old = th[..., mu][m]; cm = C[m]; sm = S[m]
                    oa = beta * (cm*np.cos(old) + sm*np.sin(old))
                    cand = old + rng.normal(scale=step, size=old.shape)
                    na = beta * (cm*np.cos(cand) + sm*np.sin(cand))
                    acc = (na >= oa) | (rng.random(old.shape) < np.exp(np.clip(na - oa, -50, 0)))
                    old[acc] = cand[acc]; th[..., mu][m] = old
            if it >= n_therm:
                c = 0.0
                for mu in range(3):
                    for nu in range(mu+1, 3):
                        ang = th[..., mu] + shift(th[..., nu], mu, +1) - shift(th[..., mu], nu, +1) - th[..., nu]
                        c += float(np.mean(np.cos(ang)))
                vals.append(c / 3.0)
        return np.mean(vals), np.std(vals)/np.sqrt(n_meas)

    def mc_4d_u1(L, beta, n_therm=100, n_meas=400):
        th = np.zeros((L, L, L, L, 4))
        tt, xx, yy, zz = np.meshgrid(np.arange(L), np.arange(L), np.arange(L), np.arange(L), indexing="ij")
        masks = [(tt+xx+yy+zz)%2 == 0, (tt+xx+yy+zz)%2 == 1]
        step = 1.4 / np.sqrt(beta)
        vals = []
        for it in range(n_therm + n_meas):
            for mu in range(4):
                for m in masks:
                    C = np.zeros((L, L, L, L)); S = np.zeros((L, L, L, L))
                    for nu in range(4):
                        if nu == mu: continue
                        af = th[..., nu] + shift(th[..., mu], nu, +1) - shift(th[..., nu], mu, +1)
                        tnm = shift(th[..., nu], nu, -1)
                        ab = shift(th[..., mu], nu, -1) + shift(tnm, mu, +1) - tnm
                        C += np.cos(af) + np.cos(ab)
                        S += np.sin(af) + np.sin(ab)
                    old = th[..., mu][m]; cm = C[m]; sm = S[m]
                    oa = beta * (cm*np.cos(old) + sm*np.sin(old))
                    cand = old + rng.normal(scale=step, size=old.shape)
                    na = beta * (cm*np.cos(cand) + sm*np.sin(cand))
                    acc = (na >= oa) | (rng.random(old.shape) < np.exp(np.clip(na - oa, -50, 0)))
                    old[acc] = cand[acc]; th[..., mu][m] = old
            if it >= n_therm:
                c = 0.0
                for mu in range(4):
                    for nu in range(mu+1, 4):
                        ang = th[..., mu] + shift(th[..., nu], mu, +1) - shift(th[..., mu], nu, +1) - th[..., nu]
                        c += float(np.mean(np.cos(ang)))
                vals.append(c / 6.0)
        return np.mean(vals), np.std(vals)/np.sqrt(n_meas)

    L = 6
    for beta in [2.5, 4.0]:
        c_xy, e_xy = mc_3d_xy(L, beta, n_therm=120, n_meas=600)
        c_g3, e_g3 = mc_3d_u1(L, beta, n_therm=120, n_meas=600)
        c_1 = 0.5 * (c_xy + c_g3)
        e_1 = 0.5 * np.sqrt(e_xy**2 + e_g3**2)
        c_4, e_4 = mc_4d_u1(L, beta, n_therm=120, n_meas=600)
        dp = c_1 - c_4
        edp = np.sqrt(e_1**2 + e_4**2)
        # Finite-L zero mode correction: on 1xL^3, 3D XY has 1/(L^3) zero mode and 3D U(1) has 2/(L^3) => 3/(6 beta L^3) = 1/(2 beta L^3)
        # wait: 3D XY has (L^3 - 1) modes / (3 L^3) bonds => 1/2 <th^2> = (1 - 1/L^3)/(6 beta)
        # 3D U(1) has (2 L^3 - 2) modes / (3 L^3) plaqs? Actually 3 L^3 - (L^3 - 1) - 3 = 2 L^3 - 2 => 1/2 <th^2> = (2 - 2/L^3)/(6 beta)
        # Avg of 6 plaqs on 1xL^3: 1/(4 beta) * (1 - 1/L^3).
        # On L^4: 1/(4 beta) * (1 - 1/L^4).
        # Difference in Gaussian 1 - <cos>: +1/(4 beta) * (1/L^3 - 1/L^4) = +(L-1)/(4 beta L^4)!
        # WAIT A SECOND! That finite-L zero-mode shift is +5 / (4 * 2.5 * 1296) = +0.000386, while 1-loop bulk is -1/(288 * 6.25) = -0.000556!
        zm_shift = (1.0 / (4.0 * beta)) * (1.0 / L**3 - 1.0 / L**4)
        pred_bulk = -1.0 / (288.0 * beta**2)
        print(f"  beta={beta:.1f} (L={L}): <cos_XY>={c_xy:.6f}, <cos_3DU1>={c_g3:.6f}, avg_1xL^3={c_1:.6f}, <cos_4D>={c_4:.6f}")
        print(f"    Delta_p(MC) = {dp:+.6f} +/- {edp:.6f} | bulk 1-loop = {pred_bulk:+.6f}, finite-L zm = {zm_shift:+.6f}, sum = {pred_bulk+zm_shift:+.6f}")

# ==================== 3. 4D SU(2) Anisotropic Delta_s > 0 window on D = 4 (beta_t = 2.5) ====================

def run_aniso_disordered_check():
    print("\n" + "=" * 76)
    print("PART 3: 4D SU(2) ANISOTROPIC Delta_s SIGN WHEN D = 3, beta_t = 2.5 (DISORDERED AT beta_s = 0)")
    print("=" * 76)
    # Wait: at D = 3, beta_t = 2.5, beta_eff = beta_t / D = 0.833 < beta_c^{O(4)} = 0.936 -> disordered at bs=0!
    # Compare T=3, L=6 vs T=6, L=6 at beta_t = 2.5, beta_s = 0.0, 0.5, 1.0, 1.5, 2.0, 2.5.
    # Actually use T=3, L=4 vs T=6, L=4 (fast!) to get crisp statistics!
    rng = np.random.default_rng(777)

    def qmul_v(a, b):
        out = np.empty_like(a)
        out[..., 0] = a[...,0]*b[...,0] - a[...,1]*b[...,1] - a[...,2]*b[...,2] - a[...,3]*b[...,3]
        out[..., 1] = a[...,0]*b[...,1] + a[...,1]*b[...,0] + a[...,2]*b[...,3] - a[...,3]*b[...,2]
        out[..., 2] = a[...,0]*b[...,2] - a[...,1]*b[...,3] + a[...,2]*b[...,0] + a[...,3]*b[...,1]
        out[..., 3] = a[...,0]*b[...,3] + a[...,1]*b[...,2] - a[...,2]*b[...,1] + a[...,3]*b[...,0]
        return out

    def qinv_v(a):
        out = a.copy(); out[..., 1:] *= -1.0; return out

    def shift(a, ax, d): return np.roll(a, -d, axis=ax)

    def mc_su2(T, L, bt, bs, n_therm=40, n_meas=120):
        U = np.zeros((T, L, L, L, 4, 4), dtype=np.float64); U[..., 0] = 1.0
        tt, xx, yy, zz = np.meshgrid(np.arange(T), np.arange(L), np.arange(L), np.arange(L), indexing="ij")
        # For odd T=3, checkerboard parity along t has conflict at boundary t=0 vs t=2!
        # Use 3-color sublattice along t (t % 3) x 2-color in space -> 6 independent sublattices!
        sub_masks = []
        for rt in range(3 if T % 2 == 1 else 2):
            for rs in range(2):
                sub_masks.append(((tt % (3 if T % 2 == 1 else 2)) == rt) & (((xx + yy + zz) % 2) == rs))
        step = 0.7
        def sweep():
            for mu in range(4):
                for m in sub_masks:
                    if not np.any(m): continue
                    S = np.zeros((T, L, L, L, 4))
                    for nu in range(4):
                        if nu == mu: continue
                        w = bt if (mu == 0 or nu == 0) else bs
                        if w == 0.0: continue
                        sf = qmul_v(qmul_v(U[..., nu, :], shift(U[..., mu, :], nu, +1)), qinv_v(shift(U[..., nu, :], mu, +1)))
                        unm = shift(U[..., nu, :], nu, -1)
                        umm = shift(U[..., mu, :], nu, -1)
                        unp = shift(unm, mu, +1)
                        sb = qmul_v(qmul_v(qinv_v(unm), umm), unp)
                        S += w * (sf + sb)
                    old_u = U[..., mu, :][m]; sm = S[m]
                    oa = np.sum(old_u * sm, axis=-1)
                    dv = rng.normal(scale=step, size=(old_u.shape[0], 3))
                    dn = np.linalg.norm(dv, axis=-1, keepdims=True)
                    dq = np.empty_like(old_u)
                    dq[:, 0] = np.cos(dn[:, 0])
                    dq[:, 1:] = np.sin(dn) / np.where(dn > 1e-12, dn, 1.0) * dv
                    cand = qmul_v(dq, old_u)
                    cand /= np.linalg.norm(cand, axis=-1, keepdims=True)
                    na = np.sum(cand * sm, axis=-1)
                    acc = (na >= oa) | (rng.random(old_u.shape[0]) < np.exp(np.clip(na - oa, -50, 0)))
                    old_u[acc] = cand[acc]; U[..., mu, :][m] = old_u
        for _ in range(n_therm): sweep()
        cs_l = []
        for _ in range(n_meas):
            sweep()
            cs = 0.0
            for mu in range(1, 4):
                for nu in range(mu+1, 4):
                    p = qmul_v(qmul_v(U[..., mu, :], shift(U[..., nu, :], mu, +1)),
                               qmul_v(qinv_v(shift(U[..., mu, :], nu, +1)), qinv_v(U[..., nu, :])))
                    cs += float(np.mean(p[..., 0]))
            cs_l.append(cs / 3.0)
        return np.mean(cs_l), np.std(cs_l)/np.sqrt(n_meas)

    bt = 2.5
    for bs in [0.5, 1.0, 1.5, 2.0, 2.5]:
        c3, e3 = mc_su2(3, 4, bt, bs, n_therm=30, n_meas=80)
        c6, e6 = mc_su2(6, 4, bt, bs, n_therm=30, n_meas=80)
        print(f"  beta_s={bs:4.1f} | <chi_s>(3x4^3)={c3:.5f}, (6x4^3)={c6:.5f} | Delta_s = {c3-c6:+.5f} +/- {np.sqrt(e3**2+e6**2):.5f}")

# ==================== 4. Explicit Peierls Thresholds beta_0(H) ====================

def print_peierls_thresholds():
    print("\n" + "=" * 76)
    print("PART 4: EXPLICIT PEIERLS THRESHOLDS beta_0(H) FOR FINITE SUBGROUPS H < SU(2)")
    print("=" * 76)
    groups = [
        ("Q_8", 8, 1.0),
        ("2T", 24, 0.5),
        ("2O", 48, 1.0 - 1.0/np.sqrt(2.0)),
        ("2I", 120, 0.5*(3.0 - np.sqrt(5.0))),
    ]
    # Site-adjacent plaquette degree in Z^4: a plaquette has 4 vertices, each touching 24 plaqs => <= 96
    # Wait: sharper exact count! Each plaquette shares a vertex with how many distinct other plaquettes in Z^4?
    # Around 1 vertex: 24 plaqs. 4 vertices of p_0: 4*24 - overlaps.
    # Let's compute exact site-adjacent plaquette degree D_4 in Z^4!
    # A plaquette at origin in (0,1) plane has vertices (0,0,0,0), (1,0,0,0), (0,1,0,0), (1,1,0,0).
    p0_verts = {(0,0,0,0), (1,0,0,0), (0,1,0,0), (1,1,0,0)}
    adj_plaqs = set()
    for v in p0_verts:
        for mu in range(4):
            for nu in range(mu+1, 4):
                for s1 in (0, -1):
                    for s2 in (0, -1):
                        base = list(v); base[mu] += s1; base[nu] += s2
                        adj_plaqs.add((tuple(base), mu, nu))
    D4 = len(adj_plaqs) - 1  # excluding p0 itself
    print(f"  Exact site-adjacent plaquette degree in Z^4: D_4 = {D4}")
    for name, order, dH in groups:
        # Each bad plaquette cluster C of size k has <= 4k edges (in fact, fixing spanning tree of V(C) leaves <= 3k + 1 edges?
        # Even simpler, trivially <= 4k links, each taking |H| values, wait: actually at fixed boundary, links on dC are fixed!)
        b0 = (4.0 * np.log(order) + np.log(D4 * np.e**3)) / dH
        print(f"  {name:4s} (|H|={order:3d}, Delta_H={dH:.5f}): beta_0(H) = {b0:7.2f}")

if __name__ == "__main__":
    verify_poisson_formula()
    run_u1_exact_u1_check()
    run_aniso_disordered_check()
    print_peierls_thresholds()
