"""
Split C (Held-Out Independent Repeat Run at b = s = 17/20):
  - Completely disjoint RNG seed stream (seed_base = 300000 for nu_b^rep,
    310000 + 10000 * idx for mu_{b,s,U}^rep).
  - Repeats:
      1. 'identity' (strongest Split-B witness, R_star = 0.02352)
      2. 'rough_z2' (second-strongest Split-B witness, R_base = 0.01729)
      3. 'centre'   (third-strongest / periodic centre witness, R_base = 0.01489)
      4. 'rough_haar' (diagnostic repeat to resolve the Split-B cold_vs_hot_z_nu = -4.552 flag)
  - Uses the EXACT SAME frozen Split-A weights w_U^train and proj_{k|base}^train.
  - nu_b^rep: 8 independent starts (4 cold, 4 hot), 2,000 burn-in + 10,000 measurement sweeps = 80,000 sweeps.
  - mu_{b,s,U}^rep: 8 independent starts (4 cold, 4 hot), 2,000 burn-in + 8,000 measurement sweeps = 64,000 sweeps.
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
B_VAL = 17.0 / 20.0
S_VAL = 17.0 / 20.0
L = 8
TAU_STAR = math.exp(1.0 / 16.0) - 1.0
Z_REP = 3.00
Z_FWER = 3.50
ALL_BG_NAMES = ["identity", "centre", "noncomm_pi4", "noncomm_pi3", "rough_haar", "rough_z2"]
REP_BG_NAMES = ["identity", "rough_z2", "centre", "rough_haar"]


def cold_vs_hot_z(chains_scalar: np.ndarray, block_len: int = 500) -> float:
    cold_blks = chains_scalar[0::2, :].reshape(-1, block_len).mean(axis=1)
    hot_blks = chains_scalar[1::2, :].reshape(-1, block_len).mean(axis=1)
    se = math.sqrt(
        float(np.var(cold_blks, ddof=1)) / cold_blks.size
        + float(np.var(hot_blks, ddof=1)) / hot_blks.size
    )
    if se == 0.0:
        return 0.0
    return (float(np.mean(cold_blks)) - float(np.mean(hot_blks))) / se


def main():
    t0 = time.perf_counter()
    with open(os.path.join(OUT_DIR, "split_a_selection.json"), "r", encoding="utf-8") as f:
        split_a = json.load(f)
    with open(os.path.join(OUT_DIR, "split_b_evaluation.json"), "r", encoding="utf-8") as f:
        split_b = json.load(f)

    fl = fast.FastLattice(L)
    ctxs = {nm: core.BackgroundContext(nm, core.build_background(nm, L)) for nm in REP_BG_NAMES}
    fctxs = [fast.FastBackgroundContext(ctxs[nm]) for nm in REP_BG_NAMES]

    print("[Split C] Running nu_b^rep (8 chains x [2000 burn + 10000 meas] = 80000 sweeps)...", flush=True)
    tnu = time.perf_counter()
    nu_rep_all = fast.run_ensemble_fast(
        fl=fl,
        bg_measure_flat=fctxs[0].U_flat,
        fast_contexts=fctxs,
        b=B_VAL,
        s=0.0,
        n_chains=8,
        n_burn=2000,
        n_meas=10000,
        seed_base=300000,
        n_overrelax=3,
    )
    print(f"[Split C] nu_b^rep finished in {time.perf_counter() - tnu:.1f}s.", flush=True)

    rep_results = {}
    for nm in REP_BG_NAMES:
        tm = time.perf_counter()
        global_idx = ALL_BG_NAMES.index(nm)
        fctx = fast.FastBackgroundContext(ctxs[nm])
        seed_bg = 310000 + 10000 * global_idx
        mu_rep = fast.run_ensemble_fast(
            fl=fl,
            bg_measure_flat=fctx.U_flat,
            fast_contexts=[fctx],
            b=B_VAL,
            s=S_VAL,
            n_chains=8,
            n_burn=2000,
            n_meas=8000,
            seed_base=seed_bg,
            n_overrelax=3,
        )[nm]
        nu_rep = nu_rep_all[nm]

        sel_bg = split_a["backgrounds"][nm]
        sb_bg = split_b["backgrounds"][nm]
        base_idx = int(sel_bg["base_idx_0based"])
        w_full = np.array(sel_bg["frozen_weights_full"], dtype=np.float64)
        proj = np.array(sel_bg["frozen_proj_onto_base"], dtype=np.float64)
        active = [int(k) for k in sel_bg["active_indices_0based"]]

        # Base observable H_1
        nu_base = nu_rep[:, :, base_idx]
        mu_base = mu_rep[:, :, base_idx]
        st_base = core.blocked_scalar_ratio_stats(
            nu_base, mu_base, block_len=500, n_boot=10000, boot_seed=380000 + 100 * global_idx + 1
        )
        st_base["cold_vs_hot_z_mu"] = cold_vs_hot_z(mu_base, 500)
        st_base["cold_vs_hot_z_nu"] = cold_vs_hot_z(nu_base, 500)
        st_base["fwer_upper"] = st_base["r_plugin"] + Z_FWER * st_base["se_r"]
        st_base["rep_lower_adj"] = st_base["r_adj"] - Z_REP * st_base["se_r"]
        st_base["z_vs_split_b_ratio"] = (
            st_base["r_plugin"] - sb_bg["primary_base"]["r_plugin"]
        ) / math.hypot(st_base["se_r"], sb_bg["primary_base"]["se_r"])
        st_base["z_vs_split_b_delta"] = (
            st_base["delta"] - sb_bg["primary_base"]["delta"]
        ) / math.hypot(st_base["se_delta"], sb_bg["primary_base"]["se_delta"])

        # Frozen optimal direction H_U^star
        nu_star = np.tensordot(nu_rep, w_full, axes=([2], [0]))
        mu_star = np.tensordot(mu_rep, w_full, axes=([2], [0]))
        st_star = core.blocked_scalar_ratio_stats(
            nu_star, mu_star, block_len=500, n_boot=10000, boot_seed=380000 + 100 * global_idx + 2
        )
        st_star["cold_vs_hot_z_mu"] = cold_vs_hot_z(mu_star, 500)
        st_star["cold_vs_hot_z_nu"] = cold_vs_hot_z(nu_star, 500)
        st_star["fwer_upper"] = st_star["r_plugin"] + Z_FWER * st_star["se_r"]
        st_star["rep_lower_adj"] = st_star["r_adj"] - Z_REP * st_star["se_r"]
        st_star["log_lower_bound_adj"] = math.log(1.0 + max(-0.999999, st_star["r_adj"]))
        st_star["z_vs_split_b_ratio"] = (
            st_star["r_plugin"] - sb_bg["primary_frozen_star"]["r_plugin"]
        ) / math.hypot(st_star["se_r"], sb_bg["primary_frozen_star"]["se_r"])
        st_star["z_vs_split_b_delta"] = (
            st_star["delta"] - sb_bg["primary_frozen_star"]["delta"]
        ) / math.hypot(st_star["se_delta"], sb_bg["primary_frozen_star"]["se_delta"])

        # Orthogonal extra shift repeat for H5_perp_H1 and (H3+H5)_perp_H1
        extra_rep = {}
        if 4 in active and base_idx == 0:
            nu_p5 = nu_rep[:, :, 4] - proj[4] * nu_base
            mu_p5 = mu_rep[:, :, 4] - proj[4] * mu_base
            st_p5 = core.blocked_scalar_ratio_stats(
                nu_p5, mu_p5, block_len=500, n_boot=4000, boot_seed=385000 + global_idx
            )
            st_p5["z_extra_shift"] = st_p5["delta"] / st_p5["se_delta"]
            extra_rep["H5_perp_H1"] = st_p5
        if (2 in active) and (4 in active) and (base_idx == 0):
            nu_6l = (nu_rep[:, :, 2] + nu_rep[:, :, 4]) - (proj[2] + proj[4]) * nu_base
            mu_6l = (mu_rep[:, :, 2] + mu_rep[:, :, 4]) - (proj[2] + proj[4]) * mu_base
            st_6l = core.blocked_scalar_ratio_stats(
                nu_6l, mu_6l, block_len=500, n_boot=4000, boot_seed=389000 + global_idx
            )
            st_6l["z_extra_shift"] = st_6l["delta"] / st_6l["se_delta"]
            extra_rep["H3_plus_H5_perp_H1"] = st_6l

        dt_bg = time.perf_counter() - tm
        rep_results[nm] = {
            "seed_base_mu": seed_bg,
            "elapsed_sec": dt_bg,
            "primary_base": st_base,
            "primary_frozen_star": st_star,
            "orthogonal_extra_shifts": extra_rep,
        }
        print(
            f"[Split C] {nm}: R_base={st_base['r_plugin']:.5f}+/-{st_base['se_r']:.5f} (z_BC={st_base['z_vs_split_b_ratio']:+.2f}), "
            f"R_star={st_star['r_plugin']:.5f}+/-{st_star['se_r']:.5f} (z_BC={st_star['z_vs_split_b_ratio']:+.2f}, cold_hot_nu={st_base['cold_vs_hot_z_nu']:+.2f}) [{dt_bg:.1f}s]",
            flush=True,
        )

    out = {
        "tau_star": TAU_STAR,
        "seed_base_nu": 300000,
        "elapsed_sec": time.perf_counter() - t0,
        "peak_rss_mb": core.peak_rss_mb(),
        "backgrounds": rep_results,
    }
    with open(os.path.join(OUT_DIR, "split_c_repeat.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
    print(f"[Split C] Complete in {out['elapsed_sec']:.1f}s, peak RSS {out['peak_rss_mb']:.1f} MiB.", flush=True)


if __name__ == "__main__":
    main()
