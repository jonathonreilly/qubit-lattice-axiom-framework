"""GUIDE (Monte Carlo, not load-bearing): Wilson heat bath on the periodic 8^4 torus,
weight exp(beta sum_p tr U_p/2); cut the closed tile [0,6]^4 at the origin, fold, top eigenvalue.
Check of normalisation: mean plaquette near r(beta) = M'(beta)/M(beta) at strong coupling."""
import sys, math, random, numpy as np
from itertools import product
from scipy.sparse.linalg import eigsh
from fold import build, operator
L = 8; beta = float(sys.argv[1]); NS = int(sys.argv[2]); rng = random.Random(2155)
def qm(p, q):
    a,b,c,d = p; e,f,g,h = q
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g, a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)
def qc(p): return (p[0], -p[1], -p[2], -p[3])
def hq():
    while True:
        v = [rng.gauss(0,1) for _ in range(4)]; n = math.sqrt(sum(x*x for x in v))
        if n > 1e-9: return tuple(x/n for x in v)
def add(z, i, s=1):
    t = list(z); t[i] = (t[i]+s) % L; return tuple(t)
sites = list(product(range(L), repeat=4))
U = {(z,i): hq() for z in sites for i in range(4)}
def staple(z, i):
    S = [0.,0.,0.,0.]
    for j in range(4):
        if j == i: continue
        p = qm(qm(U[add(z,i),j], qc(U[add(z,j),i])), qc(U[z,j]))
        zm = add(z,j,-1)
        q = qm(qm(qc(U[add(zm,i),j]), qc(U[zm,i])), U[zm,j])
        for k in range(4): S[k] += p[k]+q[k]
    return S
def sweep():
    for z in sites:
        for i in range(4):
            S = staple(z,i); k = math.sqrt(sum(x*x for x in S)); a = beta*k
            if k < 1e-12: U[z,i] = hq(); continue
            V = tuple(x/k for x in S)
            while True:      # x ~ sqrt(1-x^2) exp(a x)
                u = rng.random()
                x = math.log(math.exp(-a) + u*(math.exp(a)-math.exp(-a)))/a if a > 1e-9 else 2*u-1
                if rng.random() < math.sqrt(max(0., 1-x*x)): break
            while True:
                v = [rng.gauss(0,1) for _ in range(3)]; n = math.sqrt(sum(t*t for t in v))
                if n > 1e-9: break
            s = math.sqrt(max(0., 1-x*x))/n
            U[z,i] = qm((x, v[0]*s, v[1]*s, v[2]*s), qc(V))
def plaqmean():
    t = 0.; n = 0
    for z in sites[::7]:
        for i in range(4):
            t += sum(a*b for a,b in zip(U[z,i], qc([x/6 for x in staple(z,i)]))); n += 1
    return t/n
sel, comp, faces = build(6)
vals = []
for it in range(8): sweep()
for s in range(NS):
    for it in range(3): sweep()
    Q = np.array([U[k] for k in comp])
    val = eigsh(operator(sel, comp, faces, Q), k=1, which="LA", tol=1e-7)[0][0]
    vals.append(val); print(f"beta {beta} sample {s} plaq {plaqmean():.4f} folded top {val:.4f}", flush=True)
print(f"beta {beta}: {sum(v>=5 for v in vals)}/{NS} samples with folded top >= 5; min {min(vals):.4f}")
