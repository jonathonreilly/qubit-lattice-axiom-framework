"""Convergence check of the Rayleigh lower bound for lambda_max(A_U), Haar field, L from argv."""
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import transported_spectrum as T
rng = random.Random(7)
U = {l: T.haar_q(rng) for l in T.comp}
adj = T.build_adj(T.transports(U))
for it in (100, 300, 1000, 3000):
    print(it, round(T.top_eig(adj, it, random.Random(11)), 5), flush=True)
