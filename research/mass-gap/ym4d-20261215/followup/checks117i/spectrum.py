"""Finite algebra checks for the one-step comparison. Not a gap test."""
from itertools import product
from math import log
import os

import numpy as np

from controls import check_memory


def singular(x):
    return np.linalg.svd(x, compute_uv=False)


def spin_pair():
    # Z/2 links on a spatial 2x2 torus. Keep the two orientations at
    # extent two distinct. Build the pair table by explicit time-link
    # summation and the transfer by a different, closed-edge expansion.
    beta = 0.54
    sites = list(range(4))
    edges = [(i, i ^ axis) for i in sites for axis in (1, 2)]
    x = np.array(list(product([-1., 1.], repeat=8)))
    squares = [[2*i, 2*(i ^ 1)+1, 2*(i ^ 2), 2*i+1] for i in sites]
    mag = np.prod(x[:, squares], axis=2).sum(axis=1)
    gauges = np.array(list(product([-1., 1.], repeat=4)))
    links = np.array([gauges[:,i]*gauges[:,j] for i, j in edges]).T
    tree = [0, 1, 3]
    orbit = []
    reps = []
    for row in x:
        gauged = links*row
        fixed = gauged[(gauged[:,tree] == 1).all(axis=1)]
        assert len(fixed) == 2 and np.array_equal(fixed[0], fixed[1])
        orbit.append(tuple(fixed[0]))
        if np.all(row[tree] == 1):
            reps.append(tuple(row))
    assert len(reps) == 32
    lab = np.array([reps.index(row) for row in orbit])
    table = np.zeros((32, 32))
    for i, row in enumerate(x):
        # Independently integrate out the outgoing and return temporal links.
        u = np.exp(beta*((x*row) @ links.T))
        w = np.einsum("ja,jb->j", u, u)*np.exp(beta*(mag[i]+mag))
        table[lab[i]] += np.bincount(lab, weights=w, minlength=32)
    table /= table.sum()
    check_memory()

    cycles = []
    for bits in product([0, 1], repeat=8):
        degree = [0]*4
        for k, (i, j) in enumerate(edges):
            degree[i] += bits[k]
            degree[j] += bits[k]
        if all(t % 2 == 0 for t in degree):
            cycles.append(bits)
    assert len(cycles) == 32
    r = np.array(reps)
    p = np.prod(r[:,squares], axis=2).sum(axis=1)
    chars = np.stack([r[:,np.array(c, dtype=bool)].prod(axis=1) for c in cycles], axis=1)
    eigen = np.tanh(beta)**np.sum(cycles, axis=1)
    kernel = ((chars*eigen) @ chars.T)*np.exp(beta*(p[:,None]+p)/2)
    kernel /= np.linalg.norm(kernel, "fro")
    assert np.max(abs(kernel-np.sqrt(table))) < 1e-12
    values = np.linalg.eigvalsh(kernel)[::-1]
    assert values[-1] > 0
    s = singular(np.sqrt(table))
    assert np.max(abs(values-s)) < 1e-12
    groups = np.eye(16)[np.arange(32)//2]
    coarse = np.sqrt(groups.T @ table @ groups)
    h = singular(coarse)
    for k in [1, 2, 3, 6, 13]:
        assert np.sum(s**(2*k)) <= np.sum(h**(2*k)) + 1e-13
        heat = np.trace(np.linalg.matrix_power(kernel/values[0], 2*k))
        estimate = np.sum((s/s[0])**(2*k))
        assert abs(log(heat)-log(estimate)) < 1e-11
    print("spin pair: 256 rows, 32 gauge-fixed states, 32 even edge sets")
    print("even powers tested 2 4 6 12 26, max log error below 1e-11")
    print("spin pair: G2 and value after merging", *(f"{-2*log(z[0]):.8f}" for z in (s,h)))


def angular():
    # Smooth positive transfer on a circle. Compare two-sided compression
    # against a first-order error. No SU(2) constants are fitted here.
    n = 192
    x = 2*np.pi*np.arange(n)/n
    a = np.exp(2*np.cos(x[:,None]-x)+.2*(np.cos(2*x[:,None])+np.cos(2*x)))
    a /= np.linalg.norm(a, "fro")
    s = singular(a)
    rows = []
    for m in [6, 12, 24, 48]:
        g = np.eye(m)[np.arange(n)//(n//m)]
        b = np.sqrt(g.T @ (a*a) @ g)
        proj = (g @ g.T)*(m/n)
        rest = np.eye(n)-proj
        side = singular(rest @ a)[0]
        both = singular(rest @ a @ rest)[0]
        level = np.max(abs(np.pad(singular(b), (0, n-m))-s))
        rows.append((m, side, both, level))
        assert both <= side+1e-13
        print("angular: cells and errors", m,
              *(f"{v:.7g}" for v in (side, both, level)))
    assert rows[0][2] > 32*rows[-1][2] and rows[0][3] > 32*rows[-1][3]


if __name__ == "__main__":
    check_memory()
    spin_pair()
    angular()
    print("resource nice", os.getpriority(os.PRIO_PROCESS, 0), "peak bytes", check_memory())
