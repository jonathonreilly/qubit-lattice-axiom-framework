"""Guide: Wilson-measure mean of the 2x2 Wilson loop (the K_{2,2} right holonomy H_z of row 2130)
and of the 1x1 plaquette, by the heat bath of gibbs_spectrum.py. Monte Carlo, not a proof.
Usage: python3 -I loops2x2.py L beta ntherm nmeas gap"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gibbs_spectrum as G
T = G.T
qm, qc, add = T.qmul, T.qconj, T.add
def loop2(z, i, j):
    p = (1.0, 0.0, 0.0, 0.0)
    path = [((z, i), 0), ((add(z, i), i), 0), ((add(add(z, i), i), j), 0), ((add(add(add(z, i), i), j), j), 0),
            ((add(add(z, j), i), i), 1), ((add(z, j), i), 1), ((add(z, j), j), 1), ((z, j), 1)]
    for l, inv in path:
        q = G.U[l]
        p = qm(p, qc(q) if inv else q)
    return p[0]
for _ in range(G.NTH):
    G.sweep()
for m in range(G.NMEAS):
    for _ in range(G.GAP):
        G.sweep()
    w = sum(loop2(z, i, j) for z in T.sites for i in range(4) for j in range(i+1, 4))/(6*len(T.sites))
    print(f"beta={G.beta} meas {m}: plaquette {G.plaquette_mean():.4f}  W(2x2) {w:.5f}  r^4={T.r_ratio(G.beta)**4:.5f}", flush=True)
