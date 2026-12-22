"""Finite arithmetic, contractions and adverse controls for round 162i."""
import os
import resource
from fractions import Fraction as Q
from itertools import product

assert os.getpriority(os.PRIO_PROCESS, 0) >= 10
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS",
            "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    assert os.environ[key] == "1"
import numpy as np


def coefficients():
    for p, floors in [(Q(29, 208), (1202356, 1165525, 1192236)),
                      (Q(7, 50), (1203273, 1166264, 1193104))]:
        c = (1 + p) / (1 - p)
        for x, lo in zip((Q(15, 4), Q(3), Q(60, 17)), floors):
            assert (Q(lo, 10**6)**p.denominator < x**p.numerator
                    < Q(lo + 1, 10**6)**p.denominator)

        def row(x, y, t, ux, vy):
            length = 120 - x - y
            return 2 * ux * (length + (1 - t)*c*x) + vy * (length + 2*c*y)

        def pair(increment):
            u, v, w = [Q(z + increment, 10**6) for z in floors]
            return (row(16, 10, 1, u, v) + Q(3, 5)*row(17, 10, Q(1, 2), w, v)
                    ) / (4*(94 + Q(3, 5)*93))

        u, v, _ = [Q(z, 10**6) for z in floors]
        single = row(16, 10, Q(26, 32), u, v) / (4*94)
        assert single > 1
        if p == Q(29, 208):
            assert pair(1) == Q(536262155739, 536284000000) < 1
            assert p - Q(5, 36) == Q(1, 1872)
        else:
            assert pair(0) > 1
        print("power", p, "bracket", pair(0), pair(1), "single lower", float(single))
    # The hypotheses include every residue, with all inputs strictly earlier.
    for n in range(120, 240):
        h = n // 120
        assert 40*h < n and n - 27*h >= 27*h
    # Check signs on the extremal piecewise linear concave sequences.
    for j in range(1, 61):
        assert 5*min(j, 16) <= 8*min(j, 10)
    assert 5*16 > 7*10  # too little of the second cut


def split(matrix):
    u, s, vt = np.linalg.svd(matrix, full_matrices=False)
    return u*np.sqrt(s), vt.T*np.sqrt(s)


def contract(tile, left, right, reverse=False):
    # Tensor indices around a square are left, bottom, right, top.
    form = "abcd,di,bj->aicj" if reverse else "abcd,bi,dj->aicj"
    return np.einsum(form, tile, left, right).reshape(4, 4)


def direct(tiles, ends):
    total = 0.
    for joins, bottom, top in product(list(product(range(2), repeat=len(tiles))), repeat=3):
        val = ends(bottom, top)
        for i, tile in enumerate(tiles):
            val *= tile[joins[i-1], bottom[i], joins[i], top[i]]
        total += val
    return total


def contractions():
    rng = np.random.default_rng(162)
    tiles = rng.uniform(.1, 1., size=(4, 2, 2, 2, 2))
    w, z, u, v = rng.normal(size=(4, 2, 2))

    def ends(b, d):
        return (w[b[0], b[1]]*z[b[2], b[3]]*u[d[1], d[2]]*v[d[3], d[0]])

    full = direct(tiles, ends)
    a1, a2 = split(w)
    a3, a4 = split(z)
    b2, b3 = split(u)
    b4, b1 = split(v)
    ring = (contract(tiles[0], b1, a1, True) @ contract(tiles[1], a2, b2)
            @ contract(tiles[2], b3, a3, True) @ contract(tiles[3], a4, b4))
    alt = direct(tiles, lambda b, d: ends(b, d[1:] + d[:1]))
    assert abs(full - np.trace(ring)) < 1e-11 and abs(full - alt) > .01
    print("four-square error", abs(full - np.trace(ring)), "wrong pairing", abs(full-alt))

    w, v = rng.normal(size=(2, 2, 2, 2))
    full = direct(tiles[:3], lambda b, d: w[b]*v[d])
    folded = energy = 0.
    for i in range(2):
        a, b = split(w[:, :, i])
        pair = contract(tiles[0], np.eye(2), a, True) @ contract(tiles[1], b, np.eye(2))
        close = np.einsum("caj,bdj->abcd", tiles[2][:, i, :, :], v).reshape(4, 4)
        folded += np.sum(pair*close)
        energy += np.sum(close**2)
    bound = np.linalg.norm(v.reshape(4, 2), 2)**2 * np.sum(tiles[2]**2)
    assert abs(full - folded) < 1e-11 and energy <= bound
    print("two-square error", abs(full-folded), "closing norm ratio", energy/bound)


if __name__ == "__main__":
    coefficients()
    contractions()
    print("peak bytes", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
