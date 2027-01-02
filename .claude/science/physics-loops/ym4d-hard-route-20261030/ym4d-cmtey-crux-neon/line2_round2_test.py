"""
Line 2 Round 2 Decisive Test:
1. Exact flat-connection O'Neill curvature c_ON(d) on Z^d (exact Fourier formula vs direct matrix on L^3 and L^4).
2. Inspect the EXACT lowest eigenmode of HessV_H and B_Q on Metropolis-thermalized 3D L^3 (L=2,3,4)
   and 4D 2^4 at beta = 2, 5, 10, 50, 200:
   - Does min(HessV_H) stay O(1) or grow like -sqrt(beta) at L=4 as beta -> 200?
   - Is the negative mode localized (UV) or delocalized (IR / toron)?
   - How does min(ON) and <X, B_Q X> behave as beta -> 200 and as L grows?
3. Exact worst-case beta_*^Q on 4D 2^4 (searching explicitly over frustrated configs) to compare with upstairs 1/12.
"""

import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"

import numpy as np
from line2_quotient_be_falsifier import (
    qmul, qinv, qexp, qAd, rand_su2, make_torus, compute_quotient_curvature
)

def exact_flat_ONeill_integral(d, Ngrid=32):
    """Exact Fourier sum for <X_q, R_ONeill(I) X_q> at q=0 (unit polarization e_1) on T^d_N."""
    ks = 2.0 * np.pi * np.arange(Ngrid) / Ngrid
    s2 = np.sin(0.5 * ks)**2
    c2 = np.cos(0.5 * ks)**2
    # Build d-dimensional grid sum via broadcasting
    if d == 3:
        S = s2[:, None, None] + s2[None, :, None] + s2[None, None, :]
        S1 = s2[:, None, None]
        C1 = c2[:, None, None]
    elif d == 4:
        S = s2[:, None, None, None] + s2[None, :, None, None] + s2[None, None, :, None] + s2[None, None, None, :]
        S1 = s2[:, None, None, None]
        C1 = c2[:, None, None, None]
    else:
        raise ValueError(d)
    S1 = np.broadcast_to(S1, S.shape)
    C1 = np.broadcast_to(C1, S.shape)
    mask = S > 1e-14
    integrand = np.zeros_like(S)
    integrand[mask] = (C1[mask] / (4.0 * S[mask])) * (1.0 - S1[mask] / S[mask])
    return 16.0 * np.mean(integrand)

def thermalize_torus(dims, beta, n_sweeps=100, seed=42):
    rng = np.random.default_rng(seed)
    name, V, edges, plaqs = make_torus(dims)
    E = len(edges)
    inc = [[] for _ in range(E)]
    for pi, pl in enumerate(plaqs):
        for pos, (ei, sgn) in enumerate(pl):
            inc[ei].append((pi, pos, sgn))
    U = [np.array([1.0, 0.0, 0.0, 0.0]) for _ in range(E)]
    step = min(1.5, 1.8 / np.sqrt(max(beta, 0.5)))
    for sweep in range(n_sweeps):
        for ei in range(E):
            S = np.zeros(4)
            for (pi, pos, sgn) in inc[ei]:
                pl = plaqs[pi]
                prod = np.array([1.0, 0.0, 0.0, 0.0])
                for k in range(1, 4):
                    ej, sj = pl[(pos + k) % 4]
                    prod = qmul(prod, U[ej] if sj == +1 else qinv(U[ej]))
                S += qinv(prod) if sgn == +1 else prod
            old_a = beta * float(np.dot(U[ei], S))
            cand = qmul(qexp(rng.normal(scale=step, size=3)), U[ei])
            cand /= np.linalg.norm(cand)
            new_a = beta * float(np.dot(cand, S))
            if new_a >= old_a or rng.random() < np.exp(new_a - old_a):
                U[ei] = cand
    return name, V, edges, plaqs, U

def inspect_mode(dims, edges, H_basis, v_H):
    """Diagnose whether horizontal mode X = H_basis @ v_H is localized (IPR) or zero-momentum."""
    E = len(edges)
    X = (H_basis @ v_H).reshape(E, 3)
    e_norm2 = np.sum(X**2, axis=1)  # sums to 1
    ipr = float(np.sum(e_norm2**2))  # 1/E = completely delocalized, 1 = localized on 1 link
    max_e = float(np.max(e_norm2))
    # Mean vector per direction mu (zero-momentum weight in lab frame)
    d = len(dims)
    V = int(np.prod(dims))
    X_dir = X.reshape(V, d, 3)
    zm_weight = float(np.sum(np.sum(X_dir, axis=0)**2) / V)
    return ipr, max_e, zm_weight

def run():
    print("=" * 76)
    print("PART 1: EXACT FLAT-CONNECTION O'NEILL CURVATURE c_ON(d) ON Z^d")
    print("=" * 76)
    for d in [3, 4]:
        for N in [2, 3, 4, 8, 16, 24]:
            if d == 4 and N > 16: continue
            val = exact_flat_ONeill_integral(d, N)
            print(f"  d={d}, L={N:2d}: c_ON(q=0) = {val:.6f}")

    # Verify Fourier formula matches direct matrix at U = I on 3D L=2, 3, 4 and 4D L=2!
    print("\n  Cross-check against direct matrix R_ONeill(U=I) (with rank = 3(V-1)):")
    for dims in [(2,2,2), (3,3,3), (4,4,4), (2,2,2,2)]:
        name, V, edges, plaqs = make_torus(dims)
        U_flat = [np.array([1.0, 0.0, 0.0, 0.0]) for _ in range(len(edges))]
        res = compute_quotient_curvature(V, edges, plaqs, U_flat, 1.0, svd_tol=1e-10)
        ev_on = np.linalg.eigvalsh(res["R_ONeill"])
        ev_2ff = np.linalg.eigvalsh(res["R_2FF"])
        # Zero-momentum vector e_1 in color 3:
        d = len(dims)
        X0 = np.zeros((V, d, 3)); X0[:, 0, 2] = 1.0 / np.sqrt(V)
        x_h = res["H_basis"].T @ X0.reshape(-1)
        val_dir = float(x_h @ res["R_ONeill"] @ x_h)
        val_ft = exact_flat_ONeill_integral(d, dims[0])
        print(f"  {name:14s}: dimH={res['dimH']:3d}, rank={res['rank']:3d} | "
              f"q=0 direct={val_dir:.6f} vs Fourier={val_ft:.6f} (diff={abs(val_dir-val_ft):.2e}) | "
              f"min_ON={ev_on[0]:.6f}, max_ON={ev_on[-1]:.6f}, max_2FF={ev_2ff[-1]:.2e}")

    print("\n" + "=" * 76)
    print("PART 2: LARGE-beta SCALING & MODE STRUCTURE ON 3D L=4 (dimH=384) & 4D L=2 (dimH=144)")
    print("=" * 76)
    for dims, betas in [
        ((4, 4, 4), [2.0, 5.0, 10.0, 30.0, 100.0, 300.0]),
        ((2, 2, 2, 2), [2.0, 5.0, 10.0, 30.0, 100.0, 300.0]),
    ]:
        print(f"\n--- Torus {dims} ---")
        for beta in betas:
            name, V, edges, plaqs, U = thermalize_torus(dims, beta, n_sweeps=90, seed=int(100+beta))
            res = compute_quotient_curvature(V, edges, plaqs, U, beta)
            ev_hv, vec_hv = np.linalg.eigh(res["HessV_H"])
            ev_on = np.linalg.eigvalsh(res["R_ONeill"])
            ev_bq, vec_bq = np.linalg.eigh(res["B_Q"])
            v_hv = vec_hv[:, 0]
            v_bq = vec_bq[:, 0]
            ipr_h, maxe_h, zm_h = inspect_mode(dims, edges, res["H_basis"], v_hv)
            ipr_b, maxe_b, zm_b = inspect_mode(dims, edges, res["H_basis"], v_bq)
            # Also check trace / mean diagonal of B_Q and of HessV_H and R_ONeill!
            n_neg_hv = int(np.sum(ev_hv < 0))
            n_neg_bq = int(np.sum(ev_bq < 0))
            print(f"  beta={beta:5.1f} | H_HV={ev_hv[0]:+7.2f} (#neg={n_neg_hv:2d}, IPR={ipr_h:.3f}, maxE={maxe_h:.3f}, zm={zm_h:.3f}) | "
                  f"min_ON={ev_on[0]:.3f} | min_BQ={ev_bq[0]:+7.2f} (#neg={n_neg_bq:2d}, "
                  f"HV={v_bq@res['HessV_H']@v_bq:+.2f}, ON={v_bq@res['R_ONeill']@v_bq:+.2f}, 2FF={v_bq@res['R_2FF']@v_bq:+.2f}, "
                  f"IPR={ipr_b:.3f}, zm={zm_b:.3f}) | sv_min(D)={res['min_sv_D']:.4f}")

    print("\n" + "=" * 76)
    print("PART 3: TEST IF NEGATIVE H_HV AT LARGE beta & L IS SAVVIDY (LOCALIZED OR DELOCALIZED)")
    print("Check 3D L=5 at beta=10, 50, 200 (dimH=750? Wait: 3*3*125 - 3*125 = 750, fast!)")
    print("=" * 76)
    for beta in [10.0, 50.0, 200.0]:
        name, V, edges, plaqs, U = thermalize_torus((5, 5, 5), beta, n_sweeps=60, seed=int(500+beta))
        res = compute_quotient_curvature(V, edges, plaqs, U, beta)
        ev_hv, vec_hv = np.linalg.eigh(res["HessV_H"])
        ev_on = np.linalg.eigvalsh(res["R_ONeill"])
        ev_bq, vec_bq = np.linalg.eigh(res["B_Q"])
        v_bq = vec_bq[:, 0]
        ipr_b, maxe_b, zm_b = inspect_mode((5,5,5), edges, res["H_basis"], v_bq)
        print(f"  3D L=5 beta={beta:5.1f} | H_HV[0..2]={ev_hv[:3].round(2)} (#neg={int(np.sum(ev_hv<0)):2d}) | "
              f"min_ON={ev_on[0]:.3f} | min_BQ={ev_bq[0]:+7.2f} (#neg={int(np.sum(ev_bq<0)):2d}, "
              f"HV={v_bq@res['HessV_H']@v_bq:+.2f}, ON={v_bq@res['R_ONeill']@v_bq:+.2f}, IPR={ipr_b:.3f}, zm={zm_b:.3f}) | "
              f"sv_min(D)={res['min_sv_D']:.4f}")

if __name__ == "__main__":
    run()
