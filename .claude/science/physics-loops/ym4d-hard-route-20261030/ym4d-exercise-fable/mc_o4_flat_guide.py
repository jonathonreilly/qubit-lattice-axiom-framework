"""GUIDE ONLY (Monte Carlo, floats, proves nothing).
With every complementary link at the identity, the selected links of the two-colour decimation are an
O(4) spin model on the 6-regular graph G: weight prod_edges exp(beta x_v . x_w), x_v in S^3.
This script estimates <m^2>, m = (1/N) sum x_v, on the torus graphs G_L, L = 4, 6, 8, by heat bath,
from a cold and a hot start.  Reading fixed before the run:
  ORDERED-LOOKING at beta if <m^2> stays above 0.05 for L = 4, 6, 8 from both starts;
  DISORDERED-LOOKING if N <m^2> stays bounded (changes by less than a factor 2 from L = 6 to L = 8).
Usage: python3 -I mc_o4_flat_guide.py"""
import sys, os, math, random, itertools
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from graph import neighbours, colour

def build(L):
    nodes = [z + (i,) for z in itertools.product(range(L), repeat=4) for i in range(4) if colour(z, i) in (0, 1)]
    idx = {n: k for k, n in enumerate(nodes)}
    adj = []
    for n in nodes:
        a = []
        for nb, _ in neighbours(n):
            a.append(idx[tuple(c % L for c in nb[:4]) + (nb[4],)])
        adj.append(a)
    return adj

def heat_bath(x, adj, beta, rng):
    for v in range(len(x)):
        h = [0.0, 0.0, 0.0, 0.0]
        for w in adj[v]:
            xw = x[w]
            h[0] += xw[0]; h[1] += xw[1]; h[2] += xw[2]; h[3] += xw[3]
        hn = math.sqrt(h[0]**2 + h[1]**2 + h[2]**2 + h[3]**2)
        k = beta * hn
        while True:
            if k < 1e-9:
                t = 2 * rng.random() - 1
            else:
                u = rng.random()
                t = 1 + math.log(u + (1 - u) * math.exp(-2 * k)) / k
            if rng.random() <= math.sqrt(max(0.0, 1 - t * t)):
                break
        g = [rng.gauss(0, 1) for _ in range(4)]
        if hn > 1e-12:
            e = [c / hn for c in h]
            d = sum(a * b for a, b in zip(g, e))
            g = [a - d * b for a, b in zip(g, e)]
        else:
            e = [1.0, 0.0, 0.0, 0.0]; g[0] = 0.0
        gn = math.sqrt(sum(a * a for a in g)); s = math.sqrt(max(0.0, 1 - t * t))
        x[v] = [t * e[j] + s * g[j] / gn for j in range(4)]

def m2(x):
    N = len(x)
    return sum((sum(xv[j] for xv in x) / N) ** 2 for j in range(4))

def main():
    rng = random.Random(2128)
    print("GUIDE (Monte Carlo). beta | L | N | start | <m^2> | N<m^2>")
    for L, sweeps in ((4, 400), (6, 300), (8, 160)):
        adj = build(L); N = len(adj)
        assert all(len(a) == 6 for a in adj)
        for beta in (0.7, 0.8222, 0.9, 1.0):
            for start in ("cold", "hot"):
                if start == "cold":
                    x = [[1.0, 0.0, 0.0, 0.0] for _ in range(N)]
                else:
                    x = []
                    for _ in range(N):
                        g = [rng.gauss(0, 1) for _ in range(4)]; gn = math.sqrt(sum(a * a for a in g))
                        x.append([a / gn for a in g])
                acc = 0.0; cnt = 0
                for s in range(sweeps):
                    heat_bath(x, adj, beta, rng)
                    if s >= sweeps // 2:
                        acc += m2(x); cnt += 1
                print(f"{beta:.4f} | {L} | {N} | {start} | {acc/cnt:.5f} | {N*acc/cnt:.2f}", flush=True)

if __name__ == "__main__":
    main()
