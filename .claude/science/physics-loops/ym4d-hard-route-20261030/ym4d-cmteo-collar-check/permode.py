import numpy as np, sys
import modes
from budget import grid_half
np.set_printoptions(precision=5)
for mr in [8.0, 24.0]:
    for D in [64, 128, 256, 512]:
        ma = mr / D; w = D // 8; N = 2 * w + 1
        for label, M in [("soft k=0", ma * ma), ("k=(1,0,0),L=D", ma * ma + 4 * np.sin(np.pi / D) ** 2),
                         ("k=(1,1,0),L=2D", ma * ma + 8 * np.sin(np.pi / (2 * D)) ** 2)]:
            om = float(modes.omega_of_M(np.array(M)))
            S, W = grid_half(min(1e-5, om / 1000), 8)
            bl = modes.blocks(D, w, np.array([om]))
            d, kap = bl['d'][0], bl['kap'][0]
            c = 1 - 2 * S
            ab = kap**2 * (d * d + c * c) / (d * d - c * c) ** 2
            e2 = W @ ab; e2t = np.sinh(om) / np.sinh(N * om)
            ss, tt = np.meshgrid(S, S, indexing='ij')
            v0, v1, cv = modes.per_mode(D, w, np.array([om]), ss[..., None], tt[..., None])
            v0, v1, cv = 4 * v0[..., 0], 4 * v1[..., 0], 4 * cv[..., 0]
            env_act = W @ np.sqrt(v0.max(axis=1))
            env4 = 4 / np.tanh(D * om / 2) / np.sinh(N * om)
            Uk = 0.5 * W @ np.sqrt(v0 * v1) @ W
            fold = np.log(1 / np.tanh(D * om / 2))
            halfcov = 0.5 * W @ cv @ W
            # window: s at which sup_t sqrt v0 falls to half its s=0 value
            f = np.sqrt(v0.max(axis=1)); half = S[np.argmax(f < f[0] / 2)]
            print(f"mr={mr:g} D={D:4d} {label:16s} om={om:.5f} D*om={D*om:.4f} | int|a||b|={e2:.10e} formula={e2t:.10e} | "
                  f"int sup sqrt v0={env_act:.4e} 4coth/sinh={env4:.4e} ratio={env_act/env4:.4f} | "
                  f"U_k={Uk:.4e} fold_k={fold:.4e} (1/2)intCov={halfcov:.4e} | half-window s={half:.2e} om/s={om/half:.2f}")
            sys.stdout.flush()
