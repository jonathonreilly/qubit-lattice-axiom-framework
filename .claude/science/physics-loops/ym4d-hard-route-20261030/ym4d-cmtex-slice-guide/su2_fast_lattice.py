"""
Pre-indexed flat-array accelerator for (Z/8)^3 SU(2) heatbath, overrelaxation,
and gauge-invariant observable evaluation.
Performs the exact same IEEE-754 quaternion operations as su2_slice_core.py
without per-step np.roll allocations, and restricts staple evaluations during
each sublattice update to the 256 active parity sites.
"""

import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import numpy as np
import su2_slice_core as core


def q_mul_inplace_friendly(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    a0, a1, a2, a3 = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    b0, b1, b2, b3 = b[..., 0], b[..., 1], b[..., 2], b[..., 3]
    out = np.empty_like(a)
    out[..., 0] = a0 * b0 - (a1 * b1 + a2 * b2 + a3 * b3)
    out[..., 1] = a0 * b1 + b0 * a1 - (a2 * b3 - a3 * b2)
    out[..., 2] = a0 * b2 + b0 * a2 - (a3 * b1 - a1 * b3)
    out[..., 3] = a0 * b3 + b0 * a3 - (a1 * b2 - a2 * b1)
    return out


def q_mul_dag_b(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Compute M(a) M(b)^dagger directly without allocating q_dag(b)."""
    a0, a1, a2, a3 = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    b0, b1, b2, b3 = b[..., 0], b[..., 1], b[..., 2], b[..., 3]
    out = np.empty_like(a)
    out[..., 0] = a0 * b0 + (a1 * b1 + a2 * b2 + a3 * b3)
    out[..., 1] = -a0 * b1 + b0 * a1 + (a2 * b3 - a3 * b2)
    out[..., 2] = -a0 * b2 + b0 * a2 + (a3 * b1 - a1 * b3)
    out[..., 3] = -a0 * b3 + b0 * a3 + (a1 * b2 - a2 * b1)
    return out


def q_mul_dag_a(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Compute M(a)^dagger M(b) directly without allocating q_dag(a)."""
    a0, a1, a2, a3 = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    b0, b1, b2, b3 = b[..., 0], b[..., 1], b[..., 2], b[..., 3]
    out = np.empty_like(a)
    out[..., 0] = a0 * b0 + (a1 * b1 + a2 * b2 + a3 * b3)
    out[..., 1] = a0 * b1 - b0 * a1 + (a2 * b3 - a3 * b2)
    out[..., 2] = a0 * b2 - b0 * a2 + (a3 * b1 - a1 * b3)
    out[..., 3] = a0 * b3 - b0 * a3 + (a1 * b2 - a2 * b1)
    return out


class FastLattice:
    """Precomputed flat index tables on (Z/L)^3 (V = L^3 sites)."""

    def __init__(self, L: int = 8):
        self.L = L
        self.V = L * L * L
        grid = np.arange(self.V, dtype=np.int64).reshape(L, L, L)
        self.p1 = [np.roll(grid, shift=-1, axis=d).ravel() for d in range(3)]
        self.m1 = [np.roll(grid, shift=1, axis=d).ravel() for d in range(3)]
        self.p2 = [np.roll(grid, shift=-2, axis=d).ravel() for d in range(3)]

        coords = np.arange(L)
        X0, X1, X2 = np.meshgrid(coords, coords, coords, indexing="ij")
        par = ((X0 + X1 + X2) % 2).ravel()
        self.p_idx = (np.nonzero(par == 0)[0], np.nonzero(par == 1)[0])

        # Precompute sublattice staple neighbor index tuples for (d0, c, dj)
        self.transverse = ((1, 2), (0, 2), (0, 1))
        self.sub_nb = {}
        for d0 in range(3):
            for c in (0, 1):
                p = self.p_idx[c]
                nb_list = []
                for dj in self.transverse[d0]:
                    p_pdj = self.p1[dj][p]
                    p_pd0 = self.p1[d0][p]
                    y = self.m1[dj][p]
                    yp0 = self.p1[d0][y]
                    nb_list.append((dj, p_pdj, p_pd0, y, yp0))
                self.sub_nb[(d0, c)] = (p, nb_list)

    def sublattice_field(self, A_flat: np.ndarray, U_flat: np.ndarray, b: float, s: float, d0: int, c: int) -> np.ndarray:
        """Compute w_e on the 256 sites of sublattice (d0, c). A_flat shape: (V, 3, 4)."""
        p, nb_list = self.sub_nb[(d0, c)]
        w = np.zeros((p.size, 4), dtype=np.float64)
        if b != 0.0:
            ssum = np.zeros((p.size, 4), dtype=np.float64)
            for dj, p_pdj, p_pd0, y, yp0 in nb_list:
                sp = q_mul_dag_b(
                    q_mul_inplace_friendly(A_flat[p, dj], A_flat[p_pdj, d0]),
                    A_flat[p_pd0, dj],
                )
                sm = q_mul_inplace_friendly(
                    q_mul_dag_a(A_flat[y, dj], A_flat[y, d0]),
                    A_flat[yp0, dj],
                )
                ssum += sp + sm
            w += b * ssum
        if s != 0.0:
            w += s * U_flat[p, d0]
        return w

    def compound_sweep_flat(
        self,
        A_flat: np.ndarray,
        U_flat: np.ndarray,
        b: float,
        s: float,
        rng: np.random.Generator,
        n_overrelax: int = 3,
        step_idx: int = 0,
    ) -> None:
        if b == 0.0:
            w_all = (s * U_flat) if (s != 0.0) else np.zeros_like(A_flat)
            A_flat[...] = core.sample_su2_from_field(rng, w_all)
            return

        # 1 exact Gibbs heatbath sweep
        for d0 in range(3):
            for c in (0, 1):
                p = self.p_idx[c]
                w_sub = self.sublattice_field(A_flat, U_flat, b, s, d0, c)
                A_flat[p, d0] = core.sample_su2_from_field(rng, w_sub)

        # n_overrelax microcanonical overrelaxation sweeps
        for _ in range(n_overrelax):
            for d0 in range(3):
                for c in (0, 1):
                    p = self.p_idx[c]
                    w_sub = self.sublattice_field(A_flat, U_flat, b, s, d0, c)
                    alpha = np.linalg.norm(w_sub, axis=-1, keepdims=True)
                    pos = alpha[:, 0] > 1e-14
                    if np.any(pos):
                        a_cur = A_flat[p, d0]
                        wh = w_sub[pos] / alpha[pos]
                        ac = a_cur[pos]
                        dot = np.sum(ac * wh, axis=-1, keepdims=True)
                        a_cur[pos] = 2.0 * dot * wh - ac
                        A_flat[p, d0] = a_cur

        if (step_idx + 1) % 50 == 0:
            A_flat /= np.linalg.norm(A_flat, axis=-1, keepdims=True)

    def raw_loop_traces_flat(self, A_flat: np.ndarray):
        """
        Compute xp (V, 3), xr (V, 6), xc (V, 3, 4) from A_flat (V, 3, 4).
        """
        V = self.V
        xp = np.empty((V, 3), dtype=np.float64)
        planes = ((0, 1), (0, 2), (1, 2))
        for idx, (d1, d2) in enumerate(planes):
            path1 = q_mul_inplace_friendly(A_flat[:, d1], A_flat[self.p1[d1], d2])
            path2 = q_mul_inplace_friendly(A_flat[:, d2], A_flat[self.p1[d2], d1])
            xp[:, idx] = np.sum(path1 * path2, axis=-1)

        A2 = [q_mul_inplace_friendly(A_flat[:, d], A_flat[self.p1[d], d]) for d in range(3)]
        xr = np.empty((V, 6), dtype=np.float64)
        pairs = ((0, 1), (1, 0), (0, 2), (2, 0), (1, 2), (2, 1))
        for idx, (d1, d2) in enumerate(pairs):
            path1 = q_mul_inplace_friendly(A2[d1], A_flat[self.p2[d1], d2])
            path2 = q_mul_inplace_friendly(A_flat[:, d2], A2[d1][self.p1[d2]])
            xr[:, idx] = np.sum(path1 * path2, axis=-1)

        xc = np.empty((V, 3, 4), dtype=np.float64)
        for d0 in range(3):
            d1, d2 = self.transverse[d0]
            s1p, s1m = self._full_staples_flat(A_flat, d0, d1)
            s2p, s2m = self._full_staples_flat(A_flat, d0, d2)
            xc[:, d0, 0] = np.sum(s1p * s2p, axis=-1)
            xc[:, d0, 1] = np.sum(s1p * s2m, axis=-1)
            xc[:, d0, 2] = np.sum(s1m * s2p, axis=-1)
            xc[:, d0, 3] = np.sum(s1m * s2m, axis=-1)

        return xp, xr, xc

    def _full_staples_flat(self, A_flat: np.ndarray, d0: int, dj: int):
        sp = q_mul_dag_b(
            q_mul_inplace_friendly(A_flat[:, dj], A_flat[self.p1[dj], d0]),
            A_flat[self.p1[d0], dj],
        )
        y = self.m1[dj]
        yp0 = self.p1[d0][y]
        sm = q_mul_inplace_friendly(
            q_mul_dag_a(A_flat[y, dj], A_flat[y, d0]),
            A_flat[yp0, dj],
        )
        return sp, sm


class FastBackgroundContext:
    def __init__(self, ctx: core.BackgroundContext):
        self.name = ctx.name
        self.U_flat = ctx.U.reshape(-1, 3, 4).copy()
        self.x_Up_f = ctx.x_Up.ravel().copy()
        self.x_Ur_f = ctx.x_Ur.ravel().copy()
        self.x_Uc_f = ctx.x_Uc.ravel().copy()
        self.chi1_Up_f = ctx.chi1_Up.ravel().copy()


def run_ensemble_fast(
    fl: FastLattice,
    bg_measure_flat: np.ndarray,
    fast_contexts: list,
    b: float,
    s: float,
    n_chains: int,
    n_burn: int,
    n_meas: int,
    seed_base: int,
    n_overrelax: int = 3,
) -> dict:
    """
    Bit-for-bit identical Markov chain and observable evaluation to core.run_ensemble,
    using pre-indexed flat arrays.
    """
    V = fl.V
    L = fl.L
    n_ctx = len(fast_contexts)
    data = [np.empty((n_chains, n_meas, 6), dtype=np.float64) for _ in range(n_ctx)]

    for ch in range(n_chains):
        rng = np.random.Generator(np.random.PCG64(seed_base + 1009 * ch))
        if (ch % 2) == 0:
            if s == 0.0:
                A_flat = np.zeros((V, 3, 4), dtype=np.float64)
                A_flat[:, :, 0] = 1.0
            else:
                A_flat = bg_measure_flat.copy()
        else:
            A_flat = core.random_haar_q(rng, (L, L, L, 3)).reshape(V, 3, 4)

        for t in range(n_burn):
            fl.compound_sweep_flat(A_flat, bg_measure_flat, b, s, rng, n_overrelax=n_overrelax, step_idx=t)

        for t in range(n_meas):
            fl.compound_sweep_flat(
                A_flat, bg_measure_flat, b, s, rng, n_overrelax=n_overrelax, step_idx=n_burn + t
            )
            xp, xr, xc = fl.raw_loop_traces_flat(A_flat)
            xp_f = xp.ravel()
            xr_f = xr.ravel()
            xc_f = xc.ravel()
            chi1_f = 4.0 * (xp_f * xp_f) - 1.0
            h2 = float(np.sum(xp_f))
            h4 = float(np.sum(xr_f))
            for k, fctx in enumerate(fast_contexts):
                row = data[k][ch, t]
                row[0] = float(np.dot(fctx.x_Up_f, xp_f))
                row[1] = h2
                row[2] = float(np.dot(fctx.x_Ur_f, xr_f))
                row[3] = h4
                row[4] = float(np.dot(fctx.x_Uc_f, xc_f))
                row[5] = float(np.dot(fctx.chi1_Up_f, chi1_f))

    return {fctx.name: data[k] for k, fctx in enumerate(fast_contexts)}
