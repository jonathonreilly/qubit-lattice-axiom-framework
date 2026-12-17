#!/usr/bin/env python3
"""Falsifier (C3) of cmtey-crux-fable.md section 2.  GUIDE ONLY (floating point, local minimisation).

First-order (Jensen) cost functional of a two-sided constant link translation for a single-plane centre twist,
in the form of section 3 of the note: every site y carries one unit vector w[y, e] in R^4 (a point of SU(2) = S^3)
for each of its 2d link-ends e (end 2a = the link leaving y in direction a, end 2a+1 = the link arriving at y in
direction a).  For the plaquette p = (x; a < b) the four corner factors are the inner products
    x      : <w[x, +a],       w[x, +b]>
    x+a    : <w[x+a, -a],     w[x+a, +b]>
    x+a+b  : <w[x+a+b, -b],   w[x+a+b, -a]>
    x+b    : <w[x+b, +a],     w[x+b, -b]>
and the cost is  J(w) = sum_p [ 1 - s_p * (product of the four corner factors) ],  s_p = -1 on the twisted plaquettes
(plane (0,1), x_0 = x_1 = 0, one per transverse position), +1 otherwise.  Jensen exponent = beta * xbar * J when the
mean plaquette is the same for all orientations (hypercubic torus).
Reported: min J / (number of transverse positions).  Thin sheet (all w equal): 2.  Theorem 3.3: at least 1.
"""
import itertools
import sys
import numpy as np
from scipy.optimize import minimize


def build(d, L):
    sites = list(itertools.product(range(L), repeat=d))
    sidx = {s: i for i, s in enumerate(sites)}
    ne = 2 * d

    def vid(site, end):
        return sidx[tuple(c % L for c in site)] * ne + end

    A = []
    B = []
    S = []
    for x in sites:
        for a in range(d):
            for b in range(a + 1, d):
                xa = list(x); xa[a] += 1
                xb = list(x); xb[b] += 1
                xab = list(x); xab[a] += 1; xab[b] += 1
                A.append([vid(x, 2 * a), vid(xa, 2 * a + 1), vid(xab, 2 * b + 1), vid(xb, 2 * a)])
                B.append([vid(x, 2 * b), vid(xa, 2 * b), vid(xab, 2 * a + 1), vid(xb, 2 * b + 1)])
                S.append(-1.0 if (a == 0 and b == 1 and x[0] == 0 and x[1] == 0) else 1.0)
    return len(sites) * ne, np.array(A), np.array(B), np.array(S)


def cost_grad(v, n, A, B, S):
    V = v.reshape(n, 4)
    nrm = np.linalg.norm(V, axis=1, keepdims=True)
    W = V / nrm
    T = np.einsum('pck,pck->pc', W[A], W[B])           # corner factors, shape (P, 4)
    prod = T.prod(axis=1)
    J = float(np.sum(1.0 - S * prod))
    # d prod / d T[p, c] = product of the other three factors (computed without division)
    dT = np.empty_like(T)
    for c in range(4):
        others = [k for k in range(4) if k != c]
        dT[:, c] = T[:, others].prod(axis=1)
    dT *= -S[:, None]
    G = np.zeros_like(W)
    np.add.at(G, A, dT[:, :, None] * W[B])
    np.add.at(G, B, dT[:, :, None] * W[A])
    # through the normalisation w = v/|v|
    G = (G - np.sum(G * W, axis=1, keepdims=True) * W) / nrm
    return J, G.ravel()


def run(d, L, restarts, rng):
    n, A, B, S = build(d, L)
    ntw = int(np.sum(S < 0))
    best = None
    for r in range(restarts):
        base = np.tile(np.array([1.0, 0, 0, 0]), (n, 1))
        if r == 0:
            v0 = base + 0.05 * rng.standard_normal((n, 4))
        elif r % 2 == 1:
            v0 = rng.standard_normal((n, 4))
        else:
            v0 = base + rng.uniform(0.2, 1.5) * rng.standard_normal((n, 4))
        res = minimize(cost_grad, v0.ravel(), args=(n, A, B, S), jac=True, method='L-BFGS-B',
                       options={'maxiter': 20000, 'ftol': 1e-15, 'gtol': 1e-10})
        if best is None or res.fun < best:
            best = res.fun
    thin, _ = cost_grad(np.tile(np.array([1.0, 0, 0, 0]), (n, 1)).ravel(), n, A, B, S)
    print(f"d={d} L={L}: variables={n} unit vectors, twisted plaquettes={ntw}, thin sheet J={thin:.6f}, "
          f"best J found={best:.8f}, per transverse position={best / ntw:.8f}  (restarts={restarts})")
    sys.stdout.flush()
    return best / ntw


def main():
    rng = np.random.default_rng(20261217)
    print("reference values: 4 - 2 sqrt 2 =", 4 - 2 * np.sqrt(2), "; thin sheet = 2; proved lower bound = 1")
    for d, L, restarts in ((2, 2, 60), (2, 3, 60), (2, 4, 60), (3, 2, 60), (3, 3, 40), (4, 2, 60), (4, 3, 24)):
        run(d, L, restarts, rng)


if __name__ == "__main__":
    main()
