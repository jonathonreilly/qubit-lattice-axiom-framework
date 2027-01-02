"""
Stage V2b:
  1. Verify exact trajectory equivalence between su2_slice_core.run_ensemble and
     su2_fast_lattice.run_ensemble_fast on identical PCG64 seeds, and benchmark
     accelerated compound sweeps/sec.
  2. High-statistics follow-up b = 0, s = 17/20 plaquette benchmark so that relative
     standard error on the b = 0 plaquette expectation is < 1.0% on every tested
     background ('identity', 'centre', 'noncomm_pi4', 'rough_haar'), supplementing
     the initial 20,000-sweep V2 run where theoretical relative SE was 4.97% / 9.93%.
"""

import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

import json
import math
import time
import numpy as np

import su2_slice_core as core
import su2_fast_lattice as fast

OUT_DIR = "~/ym4d-lead/carbon-cmtex/_out"
S_VAL = 17.0 / 20.0
B_VAL = 17.0 / 20.0
L = 8


def verify_fast_equivalence() -> dict:
    fl = fast.FastLattice(L)
    bg_names = ["identity", "centre", "noncomm_pi4", "rough_haar"]
    ctxs = [core.BackgroundContext(nm, core.build_background(nm, L)) for nm in bg_names]
    fctxs = [fast.FastBackgroundContext(c) for c in ctxs]

    u_meas = ctxs[2].U  # noncomm_pi4
    res_core = core.run_ensemble(
        bg_measure=u_meas,
        eval_contexts=ctxs,
        b=B_VAL,
        s=S_VAL,
        n_chains=2,
        n_burn=15,
        n_meas=40,
        seed_base=77777,
        n_overrelax=3,
    )
    res_fast = fast.run_ensemble_fast(
        fl=fl,
        bg_measure_flat=u_meas.reshape(-1, 3, 4),
        fast_contexts=fctxs,
        b=B_VAL,
        s=S_VAL,
        n_chains=2,
        n_burn=15,
        n_meas=40,
        seed_base=77777,
        n_overrelax=3,
    )
    max_diff = 0.0
    for nm in bg_names:
        max_diff = max(max_diff, float(np.max(np.abs(res_core[nm] - res_fast[nm]))))

    # Speed benchmark on 2,000 compound sweeps
    t0 = time.perf_counter()
    _ = fast.run_ensemble_fast(
        fl=fl,
        bg_measure_flat=u_meas.reshape(-1, 3, 4),
        fast_contexts=[fctxs[2]],
        b=B_VAL,
        s=S_VAL,
        n_chains=1,
        n_burn=200,
        n_meas=1800,
        seed_base=88888,
        n_overrelax=3,
    )
    dt = time.perf_counter() - t0
    return {
        "passed": max_diff < 1e-12,
        "max_trajectory_abs_diff": max_diff,
        "fast_compound_sweeps_per_sec": 2000.0 / dt,
    }


def sample_b0_plaquette_batches(
    fl: fast.FastLattice,
    fctx: fast.FastBackgroundContext,
    s: float,
    n_configs: int,
    batch_size: int,
    seed: int,
) -> dict:
    """
    Exact i.i.d. full-lattice b=0 draws from mu_{0,s,U} in batches of `batch_size`
    lattices to achieve < 1% relative SE on H_{U,1} = sum_p x(U_p) x(A_p) while keeping
    RSS < 150 MiB.
    """
    rng = np.random.Generator(np.random.PCG64(seed))
    V = fl.V
    n_batches = n_configs // batch_size
    if n_batches * batch_size != n_configs:
        raise ValueError("n_configs must be divisible by batch_size")

    batch_means = np.empty(n_batches, dtype=np.float64)
    u_bcast = fctx.U_flat[None, :, :, :]  # (1, 512, 3, 4)
    x_up = fctx.x_Up_f  # (1536,)
    planes = ((0, 1), (0, 2), (1, 2))

    for b_idx in range(n_batches):
        m = batch_size * V * 3
        # Exact S^3 rejection draw for constant alpha = s <= 1.5
        r0 = np.empty(m, dtype=np.float64)
        rem = np.arange(m, dtype=np.int64)
        while rem.size > 0:
            z = rng.standard_normal((rem.size, 4))
            z0 = z[:, 0] / np.linalg.norm(z, axis=1)
            acc = rng.random(rem.size) <= np.exp(s * (z0 - 1.0))
            if np.any(acc):
                r0[rem[acc]] = z0[acc]
                rem = rem[~acc]

        vec = rng.standard_normal((m, 3))
        vec /= np.linalg.norm(vec, axis=1, keepdims=True)
        rad = np.sqrt(np.maximum(0.0, 1.0 - r0 * r0))[:, None]
        R = np.concatenate((r0[:, None], rad * vec), axis=1).reshape(batch_size, V, 3, 4)
        A = fast.q_mul_inplace_friendly(R, u_bcast)

        xp = np.empty((batch_size, V, 3), dtype=np.float64)
        for p_i, (d1, d2) in enumerate(planes):
            path1 = fast.q_mul_inplace_friendly(A[:, :, d1], A[:, fl.p1[d1], d2])
            path2 = fast.q_mul_inplace_friendly(A[:, :, d2], A[:, fl.p1[d2], d1])
            xp[:, :, p_i] = np.sum(path1 * path2, axis=-1)

        h1_vals = xp.reshape(batch_size, -1) @ x_up
        batch_means[b_idx] = float(np.mean(h1_vals))

    u = core.bessel_ratio_u(s)
    u4 = u ** 4
    sum_up2 = float(np.sum(x_up * x_up))
    h1_exact = u4 * sum_up2
    h1_mean = float(np.mean(batch_means))
    h1_se = float(np.std(batch_means, ddof=1) / math.sqrt(n_batches))
    rel_se = h1_se / abs(h1_exact)
    z = (h1_mean - h1_exact) / h1_se
    return {
        "n_configs": n_configs,
        "h1_mean": h1_mean,
        "h1_se": h1_se,
        "h1_exact": h1_exact,
        "per_plaq_weighted": h1_mean / sum_up2,
        "per_plaq_exact_u4": u4,
        "rel_se_h1": rel_se,
        "z_h1": z,
        "passed": (abs(z) <= 3.5) and (rel_se < 0.01),
    }


def main():
    t0 = time.perf_counter()
    print("[Stage V2b] Checking fast-lattice trajectory equivalence & speed...", flush=True)
    eq = verify_fast_equivalence()
    print(
        f"[Stage V2b] Fast equivalence passed={eq['passed']} (max_diff={eq['max_trajectory_abs_diff']:.2e}, speed={eq['fast_compound_sweeps_per_sec']:.1f} sweeps/s)",
        flush=True,
    )

    fl = fast.FastLattice(L)
    configs_plan = [
        ("identity", 600000, 51001),
        ("centre", 600000, 51002),
        ("noncomm_pi4", 2400000, 51003),
        ("rough_haar", 2400000, 51004),
    ]
    results = {}
    all_ok = eq["passed"]
    for nm, n_cfg, sd in configs_plan:
        tb = time.perf_counter()
        ctx = core.BackgroundContext(nm, core.build_background(nm, L))
        fctx = fast.FastBackgroundContext(ctx)
        r = sample_b0_plaquette_batches(fl, fctx, S_VAL, n_configs=n_cfg, batch_size=500, seed=sd)
        r["elapsed_sec"] = time.perf_counter() - tb
        results[nm] = r
        all_ok = all_ok and r["passed"]
        print(
            f"[Stage V2b] {nm}: n={n_cfg}, per_plaq={r['per_plaq_weighted']:.7f} vs exact={r['per_plaq_exact_u4']:.7f}, rel_SE={r['rel_se_h1']*100:.3f}%, z={r['z_h1']:+.3f} ({r['elapsed_sec']:.1f}s)",
            flush=True,
        )

    out = {
        "passed": all_ok,
        "elapsed_sec": time.perf_counter() - t0,
        "peak_rss_mb": core.peak_rss_mb(),
        "fast_equivalence": eq,
        "b0_high_stat": results,
    }
    with open(os.path.join(OUT_DIR, "stage_v2b_results.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
    print(f"[Stage V2b] Complete in {out['elapsed_sec']:.1f}s, peak RSS {out['peak_rss_mb']:.1f} MiB, passed={all_ok}", flush=True)


if __name__ == "__main__":
    main()
