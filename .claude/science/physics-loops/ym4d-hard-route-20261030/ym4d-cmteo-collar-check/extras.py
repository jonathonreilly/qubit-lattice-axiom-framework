import numpy as np, modes
from budget import mode_list, grid_half
# (a) share of the per-mode envelope integral carried by s within 10*omega of an edge (soft mode)
for mr, D in [(8, 128), (8, 512), (24, 512), (24, 2048)]:
    ma = mr / D; w = D // 8; om = float(modes.omega_of_M(np.array(ma * ma)))
    S, W = grid_half(1e-7, 8); ss, tt = np.meshgrid(S, S, indexing='ij')
    v0 = 4 * modes.per_mode(D, w, np.array([om]), ss[..., None], tt[..., None])[0][..., 0]
    f = np.sqrt(v0.max(axis=1)); tot = W @ f
    edge = (S < 10 * om) | (S > 1 - 10 * om)
    print(f"(a) mr={mr} D={D} om={om:.4f}: int sup sqrt v0={tot:.4e}; share from 10*om edge strips={W[edge]@f[edge]/tot:.4f}; edge strip total width={W[edge].sum():.4f}")
# (b) total Var(J0) and mean conditional variance vs v0, all modes, j=0
for mr in [24.0]:
    for D in [16, 32, 64]:
        ma = mr / D; w = D // 8; h = D // 2
        om, mu = mode_list(D, 0, ma, 50.0)   # all modes
        s = t = 0.25
        tot = 0.0
        for o, m in zip(om, mu):
            G = np.linalg.inv(modes.chain_prec(D, o, s, t))
            tot += m * 4 * (G[0, 0] * G[1, 1] + G[0, 1] ** 2)
        v0, v1, cv = modes.per_mode(D, w, om, s, t)
        v0 = 4 * np.sum(mu * v0)
        print(f"(b) mr={mr} D={D}: Var(J0)={tot:.4e}  v0=Var(m0)={v0:.4e}  E Var(J0|ext)={tot - v0:.4e}  modes={mu.sum():.0f}  Var(J0)/D^3={tot/D**3:.4f}")
