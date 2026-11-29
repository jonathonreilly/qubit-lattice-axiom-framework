#!/usr/bin/env python3
"""Quick check of exact crossing on Q_4x4 and Q_5x5."""
import sys
sys.path.insert(0, ".claude/science/physics-loops/ym4d-hard-route-20261030/carbon2")
from probe_frontiers import build_square_block, opt_forest_orbit

for m, betas in [(4, [0.423, 0.4235, 0.424]), (5, [0.424, 0.425, 0.4255, 0.426])]:
    Q_set, O_set, B_list, Ev_list, adj_nbrs, adj_Ev, orbits = build_square_block(m)
    print(f"=== Q_{m}x{m}: |B|={len(B_list)}, |Ev|={len(Ev_list)}, #orbits={len(orbits)} ===")
    for beta in betas:
        x = beta / 4.0
        tot = 0.0
        for j, mult in orbits:
            b_vec = [x * adj_Ev[c][j] for c in range(len(B_list))]
            F, val = opt_forest_orbit(Q_set, O_set, B_list, adj_nbrs, b_vec, x)
            tot += mult * val
        alpha = tot / len(B_list)
        print(f"  beta={beta:.4f}: alpha={alpha:.6f}")
