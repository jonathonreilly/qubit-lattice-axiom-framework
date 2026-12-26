"""Brute-force cover counts for row 1908 section 2, equation (4).

4-torus with all periods P (axis 0 = time). Active faces: temporal plaquettes
of layer 0 -> 1 only. Blocks: all translates of an N x N vertex square in all
six coordinate planes; a block holds all links incident to its vertices.
For the temporal link T_y (y = spatial origin) count n_T, and the number of
affected outputs summed over blocks not containing T_y: one per spatial bond
yz having at least one free copy (A_yz at time 0 or H_yz at time 1).
"""
from fractions import Fraction as F
import itertools, sys

N = 8
P = int(sys.argv[1]) if len(sys.argv) > 1 else 10

def md(v):
    return tuple(c % P for c in v)

def e(k, s=1):
    v = [0, 0, 0, 0]; v[k] = s; return tuple(v)

def plus(a, b):
    return md(tuple(x + y for x, y in zip(a, b)))

y0 = (0, 0, 0, 0); y1 = (1, 0, 0, 0)
nbrs = [md(e(k, s)) for k in (1, 2, 3) for s in (1, -1)]  # spatial z, time 0
n_T = 0; affected = 0
# spatial copy test: A = (0,y)-(0,y+e1), H = (1,y)-(1,y+e1)
A_ends = {y0, md(e(1))}; H_ends = {y1, plus(y1, e(1))}
n_A = 0; n_H = 0; H_not_A = 0
for mu, nu in itertools.combinations(range(4), 2):
    for base in itertools.product(range(P), repeat=4):
        Q = {md((base[0] + (a if mu == 0 else 0) + (c if nu == 0 else 0),
                 base[1] + (a if mu == 1 else 0) + (c if nu == 1 else 0),
                 base[2] + (a if mu == 2 else 0) + (c if nu == 2 else 0),
                 base[3] + (a if mu == 3 else 0) + (c if nu == 3 else 0)))
             for a in range(N) for c in range(N)}
        inA = bool(A_ends & Q); inH = bool(H_ends & Q)
        n_A += inA; n_H += inH; H_not_A += inH and not inA
        if y0 in Q or y1 in Q:
            n_T += 1
            continue
        for z in nbrs:
            z1 = plus(y1, z)
            if z in Q or z1 in Q:
                affected += 1
print(f"P={P}: n_T={n_T} affected={affected} n_A={n_A} n_H={n_H} H_not_A={H_not_A}")
ratio = F(3, 10) * F(affected, n_T)
print("temporal ratio (3/10)*affected/n_T =", ratio, "=", float(ratio))
ok = n_T == 600 and affected == 1878 and ratio == F(939, 1000) and n_A == n_H == 600
print("PASS" if ok else "FAIL")
