"""Row 2143 guide (AXIAL selection): transported spectrum of A_U for Wilson-typical complementary fields.

SU(2) Wilson heat bath (weight exp(beta sum_p tr U_p / 2)) on the L^4 torus, pure Python.
After thermalisation, keep the complementary links (row-2116 colours {2,3}) and measure
lambda_max(A_U) (Rayleigh lower bound) and local growth ratios, as in transported_spectrum.py.
Monte Carlo: a GUIDE, not a proof.
Usage: python3 -I gibbs_spectrum.py L beta ntherm nmeas gap
"""
import math
import random
import sys

import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import axial_spectrum as T

L = T.L
beta = float(sys.argv[2])
NTH = int(sys.argv[3])
NMEAS = int(sys.argv[4])
GAP = int(sys.argv[5])
rng = random.Random(int(2143 + 1000*beta))

qmul, qconj, add = T.qmul, T.qconj, T.add
links = T.links
U = {l: T.haar_q(rng) for l in links}

# staple recipes: for link (z,i) a list of 3-link words (link, inverted?) W with Re(U_l W) = X_p
recipes = {}
for (z, i) in links:
    ws = []
    for j in range(4):
        if j == i:
            continue
        # forward: U(z,i) U(z+e_i,j) U(z+e_j,i)^* U(z,j)^*
        ws.append([((add(z, i), j), False), ((add(z, j), i), True), ((z, j), True)])
        # backward: U(z,i) U(z+e_i-e_j,j)^* U(z-e_j,i)^* U(z-e_j,j)
        zm = add(z, j, -1)
        ws.append([((add(zm, i), j), True), ((zm, i), True), ((zm, j), False)])
    recipes[(z, i)] = ws


def staple(l):
    s0 = s1 = s2 = s3 = 0.0
    for w in recipes[l]:
        p = (1.0, 0.0, 0.0, 0.0)
        for (m, inv) in w:
            q = U[m]
            if inv:
                q = qconj(q)
            p = qmul(p, q)
        s0 += p[0]; s1 += p[1]; s2 += p[2]; s3 += p[3]
    return (s0, s1, s2, s3)


def sample_x0(a):
    # density ~ sqrt(1-x^2) exp(a x) on [-1,1]
    if a < 1e-8:
        while True:
            x = rng.uniform(-1, 1)
            if rng.random() < math.sqrt(1 - x*x):
                return x
    e2a = math.exp(-2*a)
    while True:
        u = rng.random()
        x = 1.0 + math.log(1.0 - u*(1.0 - e2a))/a
        if rng.random() < math.sqrt(max(0.0, 1 - x*x)):
            return x


def heatbath_link(l):
    V = staple(l)  # action contribution beta * Re(U V)
    n = math.sqrt(V[0]**2 + V[1]**2 + V[2]**2 + V[3]**2)
    x0 = sample_x0(beta*n)
    rr = math.sqrt(max(0.0, 1 - x0*x0))
    while True:
        g = [rng.gauss(0, 1) for _ in range(3)]
        gn = math.sqrt(sum(t*t for t in g))
        if gn > 1e-12:
            break
    X = (x0, rr*g[0]/gn, rr*g[1]/gn, rr*g[2]/gn)
    if n < 1e-12:
        U[l] = X
    else:
        Vh = (V[0]/n, V[1]/n, V[2]/n, V[3]/n)
        # want Re(U V) = n * Re(U Vh) = n x0 with U Vh = X, so U = X Vh^*
        U[l] = qmul(X, qconj(Vh))


def sweep():
    for l in links:
        heatbath_link(l)


def plaquette_mean():
    s = 0.0
    for z in T.sites:
        for i in range(4):
            for j in range(i+1, 4):
                p = qmul(qmul(U[(z, i)], U[(add(z, i), j)]), qmul(qconj(U[(add(z, j), i)]), qconj(U[(z, j)])))
                s += p[0]
    return s/(6*len(T.sites))


if __name__ == "__main__":
    thr = T.threshold_lambda(beta)
    print(f"L={L} beta={beta}: r={T.r_ratio(beta):.6f}, walk-test threshold 1/r+5r={thr:.6f}")
    for t in range(NTH):
        sweep()
        if t % 20 == 19:
            print(f"  therm sweep {t+1}: plaquette {plaquette_mean():.4f}")
            sys.stdout.flush()
    K = 12
    for m in range(NMEAS):
        for _ in range(GAP):
            sweep()
        P = plaquette_mean()
        comp = {l: U[l] for l in T.comp}
        adj = T.build_adj(T.transports(comp))
        lam = T.top_eig(adj, 400, rng)
        roots = rng.sample(range(T.NV), 8)
        rats = []
        for v in roots:
            nm = T.local_growth(adj, v, K)
            rats.append(nm[K]/nm[K-1])
        rats.sort()
        print(f"meas {m}: plaquette {P:.4f}; lambda_max lower bound {lam:.4f} (threshold {thr:.4f}); "
              f"beta where walk test dies at this lambda {T.beta_at_lambda(lam):.4f}; "
              f"local ratio k=11 median {rats[len(rats)//2]:.4f} max {rats[-1]:.4f}")
        sys.stdout.flush()
