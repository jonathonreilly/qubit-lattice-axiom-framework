"""
Split A (Observable Combination Selection at b = s = 17/20):
  - Dedicated nu_b^train run: 4 independent starts (2 cold, 2 hot), 2,000 burn-in +
    6,000 measurement compound sweeps = 24,000 sweeps (48 blocks of 500), seed_base = 100000.
  - Dedicated mu_{b,s,U}^train run for each of the 6 preregistered backgrounds:
    4 independent starts (2 cold, 2 hot), 2,000 burn-in + 6,000 measurement compound sweeps
    = 24,000 sweeps (48 blocks of 500), seed_base = 110000 + 10000 * idx.
  - Applies preregistered zero/collinearity pruning before covariance inversion, freezes
    the selected linear combination weights w_U^train and orthogonal projection scalars
    proj_{k | base}^train, and writes _out/split_a_selection.json.
"""

import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

import json
import time
import numpy as np

import su2_slice_core as core
import su2_fast_lattice as fast

OUT_DIR = "~/ym4d-lead/carbon-cmtex/_out"
B_VAL = 17.0 / 20.0
S_VAL = 17.0 / 20.0
L = 8
BG_NAMES = ["identity", "centre", "noncomm_pi4", "noncomm_pi3", "rough_haar", "rough_z2"]


def main():
    t0 = time.perf_counter()
    fl = fast.FastLattice(L)
    ctxs = {nm: core.BackgroundContext(nm, core.build_background(nm, L)) for nm in BG_NAMES}
    fctxs = [fast.FastBackgroundContext(ctxs[nm]) for nm in BG_NAMES]

    print("[Split A] Running nu_b^train (4 chains x [2000 burn + 6000 meas] = 24000 sweeps)...", flush=True)
    tnu = time.perf_counter()
    nu_train_all = fast.run_ensemble_fast(
        fl=fl,
        bg_measure_flat=fctxs[0].U_flat,
        fast_contexts=fctxs,
        b=B_VAL,
        s=0.0,
        n_chains=4,
        n_burn=2000,
        n_meas=6000,
        seed_base=100000,
        n_overrelax=3,
    )
    print(f"[Split A] nu_b^train finished in {time.perf_counter() - tnu:.1f}s.", flush=True)

    selections = {}
    for idx, nm in enumerate(BG_NAMES):
        tm = time.perf_counter()
        fctx = fctxs[idx]
        seed_bg = 110000 + 10000 * idx
        mu_train = fast.run_ensemble_fast(
            fl=fl,
            bg_measure_flat=fctx.U_flat,
            fast_contexts=[fctx],
            b=B_VAL,
            s=S_VAL,
            n_chains=4,
            n_burn=2000,
            n_meas=6000,
            seed_base=seed_bg,
            n_overrelax=3,
        )[nm]

        sel = core.select_linear_combination_split_a(
            H_nu_chains=nu_train_all[nm],
            H_mu_chains=mu_train,
            sd_floor=1e-10,
            resid_tol=1e-4,
            eig_floor=1e-3,
        )

        # Also record per-observable Split-A blocked shift & ratio stats for transparency
        per_obs_train = {}
        for k in range(6):
            if k in sel["dropped_reasons"] and "zero" in sel["dropped_reasons"][k]:
                per_obs_train[f"H{k+1}"] = {"status": "dropped_zero", "reason": sel["dropped_reasons"][k]}
                continue
            st = core.blocked_scalar_ratio_stats(
                nu_train_all[nm][:, :, k],
                mu_train[:, :, k],
                block_len=500,
                n_boot=2000,
                boot_seed=190000 + 100 * idx + k,
            )
            per_obs_train[f"H{k+1}"] = {
                "active": (k in sel["active_indices"]),
                "drop_reason": sel["dropped_reasons"].get(k, None),
                "delta": st["delta"],
                "se_delta": st["se_delta"],
                "var_nu": st["var_nu"],
                "r_plugin": st["r_plugin"],
                "r_adj": st["r_adj"],
                "se_r": st["se_r"],
                "tau_int_mu": st["tau_int_mu"],
                "rhat_mu": st["rhat_mu"],
            }

        selections[nm] = {
            "seed_base_mu": seed_bg,
            "active_indices_0based": sel["active_indices"],
            "active_labels": [f"H{k+1}" for k in sel["active_indices"]],
            "dropped_reasons": {f"H{k+1}": v for k, v in sel["dropped_reasons"].items()},
            "base_idx_0based": sel["base_idx"],
            "base_label": f"H{sel['base_idx']+1}",
            "frozen_weights_full": sel["weights_full"].tolist(),
            "frozen_proj_onto_base": sel["proj_onto_base"].tolist(),
            "r_train_base_insample": sel["r_train_base"],
            "r_train_opt_insample": sel["r_train_opt"],
            "train_corr_active": sel["train_corr_active"].tolist(),
            "per_observable_train": per_obs_train,
            "elapsed_sec": time.perf_counter() - tm,
        }
        print(
            f"[Split A] {nm}: active={selections[nm]['active_labels']}, R_train_base={sel['r_train_base']:.5f}, R_train_opt={sel['r_train_opt']:.5f} ({selections[nm]['elapsed_sec']:.1f}s)",
            flush=True,
        )

    out = {
        "seed_base_nu": 100000,
        "n_chains": 4,
        "n_burn": 2000,
        "n_meas": 6000,
        "block_len": 500,
        "elapsed_sec": time.perf_counter() - t0,
        "peak_rss_mb": core.peak_rss_mb(),
        "backgrounds": selections,
    }
    with open(os.path.join(OUT_DIR, "split_a_selection.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
    print(f"[Split A] Complete in {out['elapsed_sec']:.1f}s, peak RSS {out['peak_rss_mb']:.1f} MiB.", flush=True)


if __name__ == "__main__":
    main()
