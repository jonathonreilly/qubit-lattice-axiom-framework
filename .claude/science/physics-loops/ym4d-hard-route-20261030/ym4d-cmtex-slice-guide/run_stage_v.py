"""
Stage V: Deterministic validation (V1), b=0 exact benchmark + independent 2x2 matrix
Metropolis cross-check (V2), s=0 null-shift + random-gauge background invariance (V3),
and b=s=17/20 pilot mixing/autocorrelation/signal-scale check (V4).
Writes machine-readable results to _out/stage_v_results.json and saves quenched rough
backgrounds to _out/backgrounds_rough.npz. Never prints host names.
"""

import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

import json
import math
import time
from fractions import Fraction
import numpy as np

import su2_slice_core as core

OUT_DIR = "~/ym4d-lead/carbon-cmtex/_out"
S_VAL = 17.0 / 20.0
B_VAL = 17.0 / 20.0
L = 8


def rational_bessel_enclosure(n: int, s_frac: Fraction, n_terms: int = 18):
    """
    Exact rational lower and upper bounds for I_n(s) (s > 0) using n_terms of the
    positive monotone power series plus geometric tail majorant.
    """
    hs = s_frac / 2
    hs2 = hs * hs
    term = (hs ** n) / math.factorial(n)
    partial = term
    for m in range(1, n_terms):
        term = term * hs2 / (m * (m + n))
        partial += term
    # Next ratio is hs2 / (n_terms * (n_terms + n)) < 1
    r = hs2 / (n_terms * (n_terms + n))
    next_term = term * r
    tail_upper = next_term / (1 - r)
    return partial, partial + tail_upper


def run_v1(bgs: dict) -> dict:
    rng = np.random.Generator(np.random.PCG64(20260001))
    # 1. Quaternion <-> 2x2 complex SU(2) homomorphism
    qa = core.random_haar_q(rng, (200,))
    qb = core.random_haar_q(rng, (200,))
    ma = core.q_to_matrix(qa)
    mb = core.q_to_matrix(qb)
    qab = core.q_mul(qa, qb)
    mab_from_q = core.q_to_matrix(qab)
    mab_direct = ma @ mb
    hom_err = float(np.max(np.abs(mab_from_q - mab_direct)))

    # Unitarity and determinant
    eye2 = np.broadcast_to(np.eye(2, dtype=np.complex128), ma.shape)
    unit_err = float(np.max(np.abs(ma @ np.swapaxes(np.conj(ma), -1, -2) - eye2)))
    det_err = float(np.max(np.abs(ma[:, 0, 0] * ma[:, 1, 1] - ma[:, 0, 1] * ma[:, 1, 0] - 1.0)))
    dag_err = float(np.max(np.abs(core.q_to_matrix(core.q_dag(qa)) - np.swapaxes(np.conj(ma), -1, -2))))
    roundtrip_err = float(np.max(np.abs(core.matrix_to_q(ma) - qa)))

    # 2. Bessel series vs Simpson quadrature & exact rational enclosure at s = 17/20
    z0_ser = core.z0_series(S_VAL)
    z0_quad = core.su2_class_quadrature(lambda x: np.exp(S_VAL * x), n_pts=4000)
    u_ser = core.bessel_ratio_u(S_VAL)
    u_quad = core.su2_class_quadrature(lambda x: x * np.exp(S_VAL * x), n_pts=4000) / z0_quad

    i1_lo, i1_hi = rational_bessel_enclosure(1, Fraction(17, 20), n_terms=18)
    i2_lo, i2_hi = rational_bessel_enclosure(2, Fraction(17, 20), n_terms=18)
    u_lo = i2_lo / i1_hi
    u_hi = i2_hi / i1_lo
    u4_lo, u4_hi = float(u_lo ** 4), float(u_hi ** 4)
    r_b0_1536_lo = float(4 * 1536 * (u_lo ** 8))
    r_b0_1536_hi = float(4 * 1536 * (u_hi ** 8))

    # 3. Direct radial sampler test across alpha = 1.5 branch threshold
    radial_checks = []
    for alpha_val in (0.0, 0.85, 1.499, 1.501, 3.0):
        n_draw = 300000
        r0_draws = core.sample_su2_radial_r0(rng, np.full(n_draw, alpha_val, dtype=np.float64))
        z_a = core.su2_class_quadrature(lambda x, a=alpha_val: np.exp(a * x), n_pts=2000)
        m1_exact = core.su2_class_quadrature(lambda x, a=alpha_val: x * np.exp(a * x), n_pts=2000) / z_a
        m2_exact = core.su2_class_quadrature(lambda x, a=alpha_val: (x * x) * np.exp(a * x), n_pts=2000) / z_a
        m1_emp = float(np.mean(r0_draws))
        m1_se = float(np.std(r0_draws, ddof=1) / math.sqrt(n_draw))
        m2_emp = float(np.mean(r0_draws * r0_draws))
        m2_se = float(np.std(r0_draws * r0_draws, ddof=1) / math.sqrt(n_draw))
        radial_checks.append({
            "alpha": alpha_val,
            "m1_emp": m1_emp,
            "m1_exact": m1_exact,
            "z_m1": (m1_emp - m1_exact) / m1_se,
            "m2_emp": m2_emp,
            "m2_exact": m2_exact,
            "z_m2": (m2_emp - m2_exact) / m2_se,
        })

    # 4. Quaternion observable evaluator vs slow 2x2 complex matrix evaluator + gauge invariance
    A_rand = core.random_haar_q(rng, (L, L, L, 3))
    g_rand = core.random_haar_q(rng, (L, L, L))
    A_gauged = core.apply_gauge_q(A_rand, g_rand)
    Am_rand = core.q_to_matrix(A_rand)

    obs_q_vs_m_max_err = 0.0
    obs_gauge_A_max_err = 0.0
    obs_gauge_AU_max_err = 0.0
    action_gauge_AU_max_err = 0.0

    for name, ctx in bgs.items():
        hq = core.evaluate_observables_q(A_rand, ctx)
        hm = core.evaluate_observables_matrix_slow(Am_rand, core.q_to_matrix(ctx.U))
        obs_q_vs_m_max_err = max(obs_q_vs_m_max_err, float(np.max(np.abs(hq - hm))))

        hq_gA = core.evaluate_observables_q(A_gauged, ctx)
        obs_gauge_A_max_err = max(obs_gauge_A_max_err, float(np.max(np.abs(hq - hq_gA))))

        U_gauged = core.apply_gauge_q(ctx.U, g_rand)
        ctx_gU = core.BackgroundContext(name + "_g", U_gauged)
        hq_gAU = core.evaluate_observables_q(A_gauged, ctx_gU)
        obs_gauge_AU_max_err = max(obs_gauge_AU_max_err, float(np.max(np.abs(hq - hq_gAU))))

        # Local tilted exponent b sum_p x(A_p) + s sum_e x(A_e U_e^-1)
        act_orig = B_VAL * float(np.sum(core.compute_plaquettes_q(A_rand))) + S_VAL * float(
            np.sum(core.q_dot(A_rand, ctx.U))
        )
        act_g = B_VAL * float(np.sum(core.compute_plaquettes_q(A_gauged))) + S_VAL * float(
            np.sum(core.q_dot(A_gauged, U_gauged))
        )
        action_gauge_AU_max_err = max(action_gauge_AU_max_err, abs(act_orig - act_g))

    # 5. Claim P5 exact background identities and centre <-> -i sigma_k gauge equivalence
    coords = np.arange(L)
    X0, X1, X2 = np.meshgrid(coords, coords, coords, indexing="ij")
    # Build g(x) = (i sigma_1)^{x0} (i sigma_2)^{x1} (i sigma_3)^{x2}
    q_is = [
        np.array([0.0, 1.0, 0.0, 0.0]),
        np.array([0.0, 0.0, 1.0, 0.0]),
        np.array([0.0, 0.0, 0.0, 1.0]),
    ]

    def q_pow(q_base, exp_grid):
        out = np.zeros(exp_grid.shape + (4,), dtype=np.float64)
        out[..., 0] = 1.0
        for r in range(1, 4):
            qp = np.array([1.0, 0.0, 0.0, 0.0])
            for _ in range(r):
                qp = core.q_mul(qp, q_base)
            out[exp_grid % 4 == r] = qp
        return out

    g_p5 = core.q_mul(core.q_mul(q_pow(q_is[0], X0), q_pow(q_is[1], X1)), q_pow(q_is[2], X2))
    # Claim P5: g(x) U_centre(x) g(x + e_k)^(-1) = (U_centre)^{g^{-1}} = -i sigma_k
    u_centre_gauged = core.apply_gauge_q(bgs["centre"].U, core.q_dag(g_p5))
    u_neg_isigma = core.build_background("const_neg_isigma", L)
    centre_gauge_equiv_err = float(np.max(np.abs(u_centre_gauged - u_neg_isigma)))

    bg_summaries = {}
    for name, ctx in bgs.items():
        bg_summaries[name] = {
            "sha256": core.array_sha256(ctx.U),
            "sum_xUp_sq": float(np.sum(ctx.x_Up ** 2)),
            "min_xUp": float(np.min(ctx.x_Up)),
            "max_xUp": float(np.max(ctx.x_Up)),
            "sum_xUr_sq": float(np.sum(ctx.x_Ur ** 2)),
            "min_xUr": float(np.min(ctx.x_Ur)),
            "max_xUr": float(np.max(ctx.x_Ur)),
            "sum_xUc_sq": float(np.sum(ctx.x_Uc ** 2)),
            "sum_chi1Up_sq": float(np.sum(ctx.chi1_Up ** 2)),
        }

    passed = (
        hom_err < 1e-14
        and unit_err < 1e-14
        and det_err < 1e-14
        and dag_err < 1e-15
        and roundtrip_err < 1e-15
        and abs(z0_ser - z0_quad) < 1e-14
        and abs(u_ser - u_quad) < 1e-14
        and all(abs(rc["z_m1"]) < 3.5 and abs(rc["z_m2"]) < 3.5 for rc in radial_checks)
        and obs_q_vs_m_max_err < 1e-11
        and obs_gauge_A_max_err < 1e-11
        and obs_gauge_AU_max_err < 1e-11
        and action_gauge_AU_max_err < 1e-11
        and centre_gauge_equiv_err < 1e-14
    )

    return {
        "passed": passed,
        "hom_err": hom_err,
        "unit_err": unit_err,
        "det_err": det_err,
        "dag_err": dag_err,
        "roundtrip_err": roundtrip_err,
        "z0_series": z0_ser,
        "z0_quadrature": z0_quad,
        "z0_diff": abs(z0_ser - z0_quad),
        "u_series": u_ser,
        "u_quadrature": u_quad,
        "u_diff": abs(u_ser - u_quad),
        "u4_exact_enclosure": [u4_lo, u4_hi],
        "u6_series": u_ser ** 6,
        "r_b0_1536_exact_enclosure": [r_b0_1536_lo, r_b0_1536_hi],
        "radial_checks": radial_checks,
        "obs_q_vs_m_max_err": obs_q_vs_m_max_err,
        "obs_gauge_A_max_err": obs_gauge_A_max_err,
        "obs_gauge_AU_max_err": obs_gauge_AU_max_err,
        "action_gauge_AU_max_err": action_gauge_AU_max_err,
        "centre_gauge_equiv_err": centre_gauge_equiv_err,
        "backgrounds": bg_summaries,
    }


def run_v2(bgs: dict) -> dict:
    """b = 0, s = 17/20 analytical prediction test + independent 2x2 complex Metropolis check."""
    u = core.bessel_ratio_u(S_VAL)
    u4 = u ** 4
    u6 = u ** 6
    test_names = ["identity", "centre", "noncomm_pi4", "rough_haar"]

    # Nu_0 baseline (b = 0, s = 0)
    ctxs = [bgs[nm] for nm in test_names]
    nu0_res = core.run_ensemble(
        bg_measure=bgs["identity"].U,
        eval_contexts=ctxs,
        b=0.0,
        s=0.0,
        n_chains=4,
        n_burn=100,
        n_meas=5000,
        seed_base=11000,
        n_overrelax=0,
    )

    b0_checks = {}
    all_ok = True
    for idx, nm in enumerate(test_names):
        ctx = bgs[nm]
        mu0_res = core.run_ensemble(
            bg_measure=ctx.U,
            eval_contexts=[ctx],
            b=0.0,
            s=S_VAL,
            n_chains=4,
            n_burn=100,
            n_meas=5000,
            seed_base=12000 + 100 * idx,
            n_overrelax=0,
        )[nm]
        # H1: sum_p x(U_p) x(A_p), exact mean = u^4 sum_p x(U_p)^2
        sum_up2 = float(np.sum(ctx.x_Up ** 2))
        h1_samples = mu0_res[:, :, 0].ravel()
        h1_mean = float(np.mean(h1_samples))
        h1_se = float(np.std(h1_samples, ddof=1) / math.sqrt(h1_samples.size))
        h1_exact = u4 * sum_up2
        z_h1 = (h1_mean - h1_exact) / h1_se
        rel_se_h1 = h1_se / abs(h1_exact)

        # H5: chairs (6-link loops), exact mean = u^6 sum_c x(U_c)^2
        sum_uc2 = float(np.sum(ctx.x_Uc ** 2))
        h5_samples = mu0_res[:, :, 4].ravel()
        h5_mean = float(np.mean(h5_samples))
        h5_se = float(np.std(h5_samples, ddof=1) / math.sqrt(h5_samples.size))
        h5_exact = u6 * sum_uc2
        z_h5 = (h5_mean - h5_exact) / h5_se

        # H3: planar 1x2 rectangles, exact mean = u^6 sum_r x(U_r)^2
        sum_ur2 = float(np.sum(ctx.x_Ur ** 2))
        h3_samples = mu0_res[:, :, 2].ravel()
        h3_mean = float(np.mean(h3_samples))
        h3_se = float(np.std(h3_samples, ddof=1) / math.sqrt(h3_samples.size)) if sum_ur2 > 0 else 0.0
        h3_exact = u6 * sum_ur2
        z_h3 = ((h3_mean - h3_exact) / h3_se) if h3_se > 0 else 0.0

        # Full b=0 ratio R_U(H1) vs exact 4 u^8 sum_p x(U_p)^2
        r_stats = core.blocked_scalar_ratio_stats(
            nu0_res[nm][:, :, 0], mu0_res[:, :, 0], block_len=500, n_boot=2000, boot_seed=13000 + idx
        )
        r_exact = 4.0 * (u ** 8) * sum_up2
        z_r = (r_stats["r_plugin"] - r_exact) / r_stats["se_r"]

        ok = (abs(z_h1) <= 3.5) and (rel_se_h1 < 0.015) and (abs(z_h5) <= 3.5) and (abs(z_h3) <= 3.5) and (abs(z_r) <= 3.5)
        all_ok = all_ok and ok
        b0_checks[nm] = {
            "h1_mean": h1_mean,
            "h1_se": h1_se,
            "h1_exact": h1_exact,
            "per_plaq_weighted": h1_mean / sum_up2,
            "per_plaq_exact_u4": u4,
            "z_h1": z_h1,
            "rel_se_h1": rel_se_h1,
            "h3_mean": h3_mean,
            "h3_se": h3_se,
            "h3_exact": h3_exact,
            "z_h3": z_h3,
            "h5_mean": h5_mean,
            "h5_se": h5_se,
            "h5_exact": h5_exact,
            "z_h5": z_h5,
            "r_b0_plugin": r_stats["r_plugin"],
            "r_b0_adj": r_stats["r_adj"],
            "r_b0_se": r_stats["se_r"],
            "r_b0_exact": r_exact,
            "z_r_b0": z_r,
        }

    # Independent 2x2 complex matrix Metropolis cross-check at b = s = 17/20 on noncomm_pi4
    ctx_nc = bgs["noncomm_pi4"]
    Um_nc = core.q_to_matrix(ctx_nc.U)
    pmasks = core.ParityMasks(L)
    n_ch_m, n_burn_m, n_meas_m = 4, 600, 1500
    metro_series = np.empty((n_ch_m, n_meas_m, 6), dtype=np.float64)
    acc_rates = []
    for ch in range(n_ch_m):
        rng_m = np.random.Generator(np.random.PCG64(15000 + 97 * ch))
        if ch % 2 == 0:
            Am = Um_nc.copy()
        else:
            Am = core.q_to_matrix(core.random_haar_q(rng_m, (L, L, L, 3)))
        for _ in range(n_burn_m):
            core.metropolis_matrix_sweep(Am, Um_nc, B_VAL, S_VAL, rng_m, pmasks, eps_prop=0.9)
        for t in range(n_meas_m):
            acc_rates.append(core.metropolis_matrix_sweep(Am, Um_nc, B_VAL, S_VAL, rng_m, pmasks, eps_prop=0.9))
            # Evaluate every sweep using independent matrix evaluator on a stride of 5 for speed, else q
            if (t % 10) == 0:
                metro_series[ch, t, :] = core.evaluate_observables_matrix_slow(Am, Um_nc)
            else:
                metro_series[ch, t, :] = core.evaluate_observables_q(core.matrix_to_q(Am), ctx_nc)

    hb_nc = core.run_ensemble(
        bg_measure=ctx_nc.U,
        eval_contexts=[ctx_nc],
        b=B_VAL,
        s=S_VAL,
        n_chains=4,
        n_burn=500,
        n_meas=3000,
        seed_base=16000,
        n_overrelax=3,
    )["noncomm_pi4"]

    metro_vs_hb = []
    for k in range(6):
        # Compare block means (block size 250)
        bm_m = np.mean(metro_series[:, :, k].reshape(n_ch_m * (n_meas_m // 250), 250), axis=1)
        bm_h = np.mean(hb_nc[:, :, k].reshape(4 * (3000 // 250), 250), axis=1)
        mm, mh = float(np.mean(bm_m)), float(np.mean(bm_h))
        sem = math.sqrt(float(np.var(bm_m, ddof=1)) / bm_m.size)
        seh = math.sqrt(float(np.var(bm_h, ddof=1)) / bm_h.size)
        se_diff = math.hypot(sem, seh)
        z_diff = 0.0 if se_diff == 0.0 else (mm - mh) / se_diff
        if abs(z_diff) > 3.5:
            all_ok = False
        metro_vs_hb.append({
            "obs_idx": k + 1,
            "metro_mean": mm,
            "metro_se": sem,
            "hb_mean": mh,
            "hb_se": seh,
            "z_diff": z_diff,
        })

    return {
        "passed": all_ok,
        "b0_checks": b0_checks,
        "metropolis_accept_rate": float(np.mean(acc_rates)),
        "metropolis_vs_heatbath_noncomm_pi4": metro_vs_hb,
    }


def run_v3(bgs: dict) -> dict:
    """s = 0, b = 17/20 vanishing-shift check + gauge-transformed background invariance check."""
    ctxs = [bgs["identity"], bgs["centre"], bgs["noncomm_pi4"], bgs["rough_z2"]]
    run1 = core.run_ensemble(
        bg_measure=bgs["identity"].U,
        eval_contexts=ctxs,
        b=B_VAL,
        s=0.0,
        n_chains=4,
        n_burn=1000,
        n_meas=5000,
        seed_base=21000,
        n_overrelax=3,
    )
    run2 = core.run_ensemble(
        bg_measure=bgs["centre"].U,
        eval_contexts=ctxs,
        b=B_VAL,
        s=0.0,
        n_chains=4,
        n_burn=1000,
        n_meas=5000,
        seed_base=22000,
        n_overrelax=3,
    )

    s0_null = {}
    max_abs_z_s0 = 0.0
    for ctx in ctxs:
        nm = ctx.name
        z_list = []
        for k in range(6):
            sd1 = float(np.std(run1[nm][:, :, k]))
            if sd1 < 1e-12:
                z_list.append(0.0)
                continue
            st = core.blocked_scalar_ratio_stats(
                run1[nm][:, :, k], run2[nm][:, :, k], block_len=500, n_boot=1000, boot_seed=23000 + k
            )
            z = st["delta"] / st["se_delta"]
            z_list.append(z)
            max_abs_z_s0 = max(max_abs_z_s0, abs(z))
        s0_null[nm] = z_list

    # Random vertex gauge transformation on noncomm_pi4 at b = s = 17/20
    rng_g = np.random.Generator(np.random.PCG64(20269999))
    g_rand = core.random_haar_q(rng_g, (L, L, L))
    ctx_orig = bgs["noncomm_pi4"]
    U_gauged = core.apply_gauge_q(ctx_orig.U, g_rand)
    ctx_gauged = core.BackgroundContext("noncomm_pi4_gauged", U_gauged)

    res_orig = core.run_ensemble(
        bg_measure=ctx_orig.U,
        eval_contexts=[ctx_orig],
        b=B_VAL,
        s=S_VAL,
        n_chains=4,
        n_burn=1000,
        n_meas=5000,
        seed_base=24000,
        n_overrelax=3,
    )["noncomm_pi4"]
    res_gauged = core.run_ensemble(
        bg_measure=ctx_gauged.U,
        eval_contexts=[ctx_gauged],
        b=B_VAL,
        s=S_VAL,
        n_chains=4,
        n_burn=1000,
        n_meas=5000,
        seed_base=25000,
        n_overrelax=3,
    )["noncomm_pi4_gauged"]

    gauge_bg_checks = []
    max_abs_z_g = 0.0
    for k in range(6):
        if float(np.std(res_orig[:, :, k])) < 1e-12:
            gauge_bg_checks.append({"obs_idx": k + 1, "diff": 0.0, "se": 0.0, "z": 0.0})
            continue
        st = core.blocked_scalar_ratio_stats(
            res_orig[:, :, k], res_gauged[:, :, k], block_len=500, n_boot=1000, boot_seed=26000 + k
        )
        z = st["delta"] / st["se_delta"]
        max_abs_z_g = max(max_abs_z_g, abs(z))
        gauge_bg_checks.append({
            "obs_idx": k + 1,
            "mean_orig": st["mean_nu"],
            "mean_gauged": st["mean_mu"],
            "diff": st["delta"],
            "se": st["se_delta"],
            "z": z,
        })

    # Also test exact gauge equivalence predicted by Claim P5: 'centre' vs 'const_neg_isigma'
    ctx_centre = bgs["centre"]
    ctx_isig = core.BackgroundContext("const_neg_isigma", core.build_background("const_neg_isigma", L))
    res_c = core.run_ensemble(
        bg_measure=ctx_centre.U,
        eval_contexts=[ctx_centre],
        b=B_VAL,
        s=S_VAL,
        n_chains=4,
        n_burn=1000,
        n_meas=5000,
        seed_base=27000,
        n_overrelax=3,
    )["centre"]
    res_isig = core.run_ensemble(
        bg_measure=ctx_isig.U,
        eval_contexts=[ctx_isig],
        b=B_VAL,
        s=S_VAL,
        n_chains=4,
        n_burn=1000,
        n_meas=5000,
        seed_base=28000,
        n_overrelax=3,
    )["const_neg_isigma"]
    st_c_vs_isig = core.blocked_scalar_ratio_stats(
        res_c[:, :, 0], res_isig[:, :, 0], block_len=500, n_boot=1000, boot_seed=29000
    )
    z_c_vs_isig = st_c_vs_isig["delta"] / st_c_vs_isig["se_delta"]

    passed = (max_abs_z_s0 <= 3.5) and (max_abs_z_g <= 3.5) and (abs(z_c_vs_isig) <= 3.5)
    return {
        "passed": passed,
        "max_abs_z_s0": max_abs_z_s0,
        "s0_null_z_scores": s0_null,
        "max_abs_z_gauged_bg": max_abs_z_g,
        "gauged_noncomm_pi4_checks": gauge_bg_checks,
        "centre_vs_const_neg_isigma_H1": {
            "mean_centre": st_c_vs_isig["mean_nu"],
            "mean_isigma": st_c_vs_isig["mean_mu"],
            "diff": st_c_vs_isig["delta"],
            "se": st_c_vs_isig["se_delta"],
            "z": z_c_vs_isig,
        },
    }


def run_v4(bgs: dict) -> dict:
    """Pilot mixing, autocorrelation tau_int, split-Rhat, cold-vs-hot, timing, and signal scale."""
    t0 = time.perf_counter()
    ctxs = [bgs["identity"], bgs["centre"]]
    nu_pilot = core.run_ensemble(
        bg_measure=bgs["identity"].U,
        eval_contexts=ctxs,
        b=B_VAL,
        s=0.0,
        n_chains=4,
        n_burn=1500,
        n_meas=4000,
        seed_base=31000,
        n_overrelax=3,
    )
    t1 = time.perf_counter()
    sweeps_nu = 4 * (1500 + 4000)
    sweeps_per_sec = sweeps_nu / (t1 - t0)

    pilot_summary = {}
    max_tau = 0.0
    max_rhat = 1.0
    max_cold_hot_z = 0.0

    for nm in ("identity", "centre"):
        ctx = bgs[nm]
        mu_pilot = core.run_ensemble(
            bg_measure=ctx.U,
            eval_contexts=[ctx],
            b=B_VAL,
            s=S_VAL,
            n_chains=4,
            n_burn=1500,
            n_meas=4000,
            seed_base=32000 if nm == "identity" else 33000,
            n_overrelax=3,
        )[nm]

        obs_diag = {}
        for k in range(6):
            s_nu = nu_pilot[nm][:, :, k]
            s_mu = mu_pilot[:, :, k]
            if float(np.std(s_nu)) < 1e-12:
                continue
            tau_nu = core.integrated_autocorr_time(s_nu)
            tau_mu = core.integrated_autocorr_time(s_mu)
            rh_nu = core.split_rhat(s_nu)
            rh_mu = core.split_rhat(s_mu)
            max_tau = max(max_tau, tau_nu, tau_mu)
            max_rhat = max(max_rhat, rh_nu, rh_mu)

            # Cold chains (0, 2) vs Hot chains (1, 3) on mu_pilot (8 blocks of 500 each)
            cold_blks = s_mu[0::2, :].reshape(-1, 500).mean(axis=1)
            hot_blks = s_mu[1::2, :].reshape(-1, 500).mean(axis=1)
            se_ch = math.sqrt(float(np.var(cold_blks, ddof=1)) / cold_blks.size + float(np.var(hot_blks, ddof=1)) / hot_blks.size)
            z_ch = (float(np.mean(cold_blks)) - float(np.mean(hot_blks))) / se_ch
            max_cold_hot_z = max(max_cold_hot_z, abs(z_ch))

            st = core.blocked_scalar_ratio_stats(s_nu, s_mu, block_len=500, n_boot=2000, boot_seed=34000 + k)
            obs_diag[f"H{k+1}"] = {
                "tau_int_nu": tau_nu,
                "tau_int_mu": tau_mu,
                "rhat_nu": rh_nu,
                "rhat_mu": rh_mu,
                "cold_vs_hot_z_mu": z_ch,
                "pilot_delta": st["delta"],
                "pilot_se_delta": st["se_delta"],
                "pilot_r_plugin": st["r_plugin"],
                "pilot_se_r": st["se_r"],
            }
        pilot_summary[nm] = obs_diag

    scale_factor = max(1, math.ceil(max_tau / 10.0))
    passed = (max_rhat < 1.02) and (max_cold_hot_z <= 3.5) and (max_tau <= 10.0)
    return {
        "passed": passed,
        "sweeps_per_sec": sweeps_per_sec,
        "max_tau_int": max_tau,
        "max_split_rhat": max_rhat,
        "max_cold_vs_hot_z": max_cold_hot_z,
        "run_length_scale_factor": scale_factor,
        "pilot_summary": pilot_summary,
    }


def main():
    t_start = time.perf_counter()
    bg_names = ["identity", "centre", "noncomm_pi4", "noncomm_pi3", "rough_haar", "rough_z2"]
    bgs = {nm: core.BackgroundContext(nm, core.build_background(nm, L)) for nm in bg_names}

    # Save reproducible quenched rough backgrounds
    np.savez_compressed(
        os.path.join(OUT_DIR, "backgrounds_rough.npz"),
        rough_haar=bgs["rough_haar"].U,
        rough_z2=bgs["rough_z2"].U,
    )

    print("[Stage V] Running V1 (deterministic algebra, quadrature, gauge invariance)...", flush=True)
    v1 = run_v1(bgs)
    print(f"[Stage V] V1 passed={v1['passed']} (obs_q_vs_m={v1['obs_q_vs_m_max_err']:.2e}, gauge={v1['obs_gauge_A_max_err']:.2e})", flush=True)

    print("[Stage V] Running V2 (b=0 exact Bessel benchmark & 2x2 matrix Metropolis cross-check)...", flush=True)
    v2 = run_v2(bgs)
    print(f"[Stage V] V2 passed={v2['passed']} (Metropolis accept={v2['metropolis_accept_rate']:.3f})", flush=True)

    print("[Stage V] Running V3 (s=0 null shift & random-gauge background invariance)...", flush=True)
    v3 = run_v3(bgs)
    print(f"[Stage V] V3 passed={v3['passed']} (max|z_s0|={v3['max_abs_z_s0']:.2f}, max|z_gauge|={v3['max_abs_z_gauged_bg']:.2f})", flush=True)

    print("[Stage V] Running V4 (b=s=17/20 pilot mixing, tau_int, Rhat, signal scale)...", flush=True)
    v4 = run_v4(bgs)
    print(
        f"[Stage V] V4 passed={v4['passed']} (sweeps/s={v4['sweeps_per_sec']:.1f}, max_tau={v4['max_tau_int']:.2f}, max_Rhat={v4['max_split_rhat']:.4f})",
        flush=True,
    )

    elapsed = time.perf_counter() - t_start
    out = {
        "all_passed": bool(v1["passed"] and v2["passed"] and v3["passed"] and v4["passed"]),
        "elapsed_sec": elapsed,
        "peak_rss_mb": core.peak_rss_mb(),
        "V1": v1,
        "V2": v2,
        "V3": v3,
        "V4": v4,
    }
    out_path = os.path.join(OUT_DIR, "stage_v_results.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
    print(f"[Stage V] Complete in {elapsed:.1f}s, peak RSS {out['peak_rss_mb']:.1f} MiB. All passed={out['all_passed']}.", flush=True)


if __name__ == "__main__":
    main()
