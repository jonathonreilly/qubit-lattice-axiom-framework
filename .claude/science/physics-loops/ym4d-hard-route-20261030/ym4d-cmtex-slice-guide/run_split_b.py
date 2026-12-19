"""
Split B (Held-Out Primary Evaluation at b = s = 17/20):
  - Completely disjoint RNG seed stream (seed_base = 200000 for nu_b^eval,
    210000 + 10000 * idx for mu_{b,s,U}^eval), zero shared chains with Split A.
  - nu_b^eval: 8 independent starts (4 cold, 4 hot), 2,000 burn-in + 10,000 measurement
    compound sweeps = 80,000 sweeps (160 blocks of 500).
  - mu_{b,s,U}^eval for each of the 6 backgrounds: 8 independent starts (4 cold, 4 hot),
    2,000 burn-in + 8,000 measurement compound sweeps = 64,000 sweeps (128 blocks of 500).
  - Evaluates the 12 primary held-out family tests ({H_U^base, H_U^star} across 6 backgrounds)
    with frozen weights from _out/split_a_selection.json, plus frozen-projection orthogonal
    extra-shift observables H_{k perp base} for rectangles, 3D chairs, and adjoint plaquettes.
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
Z_FWER = 3.50
BG_NAMES = ["identity", "centre", "noncomm_pi4", "noncomm_pi3", "rough_haar", "rough_z2"]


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

    fl = fast.FastLattice(L)
    ctxs = {nm: core.BackgroundContext(nm, core.build_background(nm, L)) for nm in BG_NAMES}
    fctxs = [fast.FastBackgroundContext(ctxs[nm]) for nm in BG_NAMES]

    print("[Split B] Running nu_b^eval (8 chains x [2000 burn + 10000 meas] = 80000 sweeps)...", flush=True)
    tnu = time.perf_counter()
    nu_eval_all = fast.run_ensemble_fast(
        fl=fl,
        bg_measure_flat=fctxs[0].U_flat,
        fast_contexts=fctxs,
        b=B_VAL,
        s=0.0,
        n_chains=8,
        n_burn=2000,
        n_meas=10000,
        seed_base=200000,
        n_overrelax=3,
    )
    print(f"[Split B] nu_b^eval finished in {time.perf_counter() - tnu:.1f}s.", flush=True)

    eval_results = {}
    max_r_eval = -1.0
    strongest_bg = None

    for idx, nm in enumerate(BG_NAMES):
        tm = time.perf_counter()
        fctx = fctxs[idx]
        seed_bg = 210000 + 10000 * idx
        mu_eval = fast.run_ensemble_fast(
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
        nu_eval = nu_eval_all[nm]

        sel_bg = split_a["backgrounds"][nm]
        base_idx = int(sel_bg["base_idx_0based"])
        w_full = np.array(sel_bg["frozen_weights_full"], dtype=np.float64)
        proj = np.array(sel_bg["frozen_proj_onto_base"], dtype=np.float64)
        active = [int(k) for k in sel_bg["active_indices_0based"]]

        # 1. Primary Test 1: H_U^base
        nu_base = nu_eval[:, :, base_idx]
        mu_base = mu_eval[:, :, base_idx]
        st_base = core.blocked_scalar_ratio_stats(
            nu_base, mu_base, block_len=500, n_boot=10000, boot_seed=280000 + 100 * idx + 1
        )
        st_base["cold_vs_hot_z_mu"] = cold_vs_hot_z(mu_base, 500)
        st_base["cold_vs_hot_z_nu"] = cold_vs_hot_z(nu_base, 500)
        st_base["fwer_upper"] = st_base["r_plugin"] + Z_FWER * st_base["se_r"]
        st_base["fwer_lower_adj"] = st_base["r_adj"] - Z_FWER * st_base["se_r"]
        st_base["log_lower_bound_adj"] = math.log(1.0 + max(-0.999999, st_base["r_adj"]))

        # 2. Primary Test 2: Frozen linear combination H_U^star
        nu_star = np.tensordot(nu_eval, w_full, axes=([2], [0]))
        mu_star = np.tensordot(mu_eval, w_full, axes=([2], [0]))
        st_star = core.blocked_scalar_ratio_stats(
            nu_star, mu_star, block_len=500, n_boot=10000, boot_seed=280000 + 100 * idx + 2
        )
        st_star["cold_vs_hot_z_mu"] = cold_vs_hot_z(mu_star, 500)
        st_star["cold_vs_hot_z_nu"] = cold_vs_hot_z(nu_star, 500)
        st_star["fwer_upper"] = st_star["r_plugin"] + Z_FWER * st_star["se_r"]
        st_star["fwer_lower_adj"] = st_star["r_adj"] - Z_FWER * st_star["se_r"]
        st_star["log_lower_bound_adj"] = math.log(1.0 + max(-0.999999, st_star["r_adj"]))

        if st_star["r_plugin"] > max_r_eval:
            max_r_eval = st_star["r_plugin"]
            strongest_bg = nm

        # 3. Orthogonal extra-shift tests H_{k perp base} = H_k - proj_k^train * H_base
        extra_shifts = {}
        for k in active:
            if k == base_idx:
                continue
            nu_perp = nu_eval[:, :, k] - proj[k] * nu_base
            mu_perp = mu_eval[:, :, k] - proj[k] * mu_base
            st_p = core.blocked_scalar_ratio_stats(
                nu_perp, mu_perp, block_len=500, n_boot=4000, boot_seed=285000 + 100 * idx + k
            )
            st_p["z_extra_shift"] = st_p["delta"] / st_p["se_delta"]
            extra_shifts[f"H{k+1}_perp_H{base_idx+1}"] = st_p

        # Combined 6-link loop extra shift (H3 + H5) perp H1 when both H3 and H5 are active
        if (2 in active) and (4 in active) and (base_idx == 0):
            nu_6l = (nu_eval[:, :, 2] + nu_eval[:, :, 4]) - (proj[2] + proj[4]) * nu_base
            mu_6l = (mu_eval[:, :, 2] + mu_eval[:, :, 4]) - (proj[2] + proj[4]) * mu_base
            st_6l = core.blocked_scalar_ratio_stats(
                nu_6l, mu_6l, block_len=500, n_boot=4000, boot_seed=289000 + idx
            )
            st_6l["z_extra_shift"] = st_6l["delta"] / st_6l["se_delta"]
            extra_shifts["H3_plus_H5_perp_H1"] = st_6l

        # 4. Individual raw observables on Split B
        raw_obs = {}
        for k in range(6):
            if float(np.std(nu_eval[:, :, k])) < 1e-10:
                raw_obs[f"H{k+1}"] = {"status": "zero"}
                continue
            st_k = core.blocked_scalar_ratio_stats(
                nu_eval[:, :, k], mu_eval[:, :, k], block_len=500, n_boot=2000, boot_seed=290000 + 100 * idx + k
            )
            raw_obs[f"H{k+1}"] = {
                "mean_nu": st_k["mean_nu"],
                "mean_mu": st_k["mean_mu"],
                "delta": st_k["delta"],
                "se_delta": st_k["se_delta"],
                "var_nu": st_k["var_nu"],
                "se_var_nu": st_k["se_var_nu"],
                "r_plugin": st_k["r_plugin"],
                "r_adj": st_k["r_adj"],
                "se_r": st_k["se_r"],
                "tau_int_mu": st_k["tau_int_mu"],
                "rhat_mu": st_k["rhat_mu"],
            }

        dt_bg = time.perf_counter() - tm
        eval_results[nm] = {
            "seed_base_mu": seed_bg,
            "elapsed_sec": dt_bg,
            "base_label": f"H{base_idx+1}",
            "primary_base": st_base,
            "primary_frozen_star": st_star,
            "orthogonal_extra_shifts": extra_shifts,
            "raw_observables": raw_obs,
        }
        print(
            f"[Split B] {nm}: R_base={st_base['r_plugin']:.5f}+/-{st_base['se_r']:.5f} (adj {st_base['r_adj']:.5f}), "
            f"R_star={st_star['r_plugin']:.5f}+/-{st_star['se_r']:.5f} (FWER_hi={st_star['fwer_upper']:.5f} vs tau*={TAU_STAR:.5f}) [{dt_bg:.1f}s]",
            flush=True,
        )

    out = {
        "tau_star": TAU_STAR,
        "z_fwer": Z_FWER,
        "seed_base_nu": 200000,
        "nu_n_chains": 8,
        "nu_n_burn": 2000,
        "nu_n_meas": 10000,
        "mu_n_chains": 8,
        "mu_n_burn": 2000,
        "mu_n_meas": 8000,
        "block_len": 500,
        "strongest_witness_bg": strongest_bg,
        "max_r_eval_plugin": max_r_eval,
        "elapsed_sec": time.perf_counter() - t0,
        "peak_rss_mb": core.peak_rss_mb(),
        "backgrounds": eval_results,
    }
    with open(os.path.join(OUT_DIR, "split_b_evaluation.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
    print(
        f"[Split B] Complete in {out['elapsed_sec']:.1f}s, peak RSS {out['peak_rss_mb']:.1f} MiB. "
        f"Strongest witness: {strongest_bg} (R_star={max_r_eval:.5f}).",
        flush=True,
    )


if __name__ == "__main__":
    main()
