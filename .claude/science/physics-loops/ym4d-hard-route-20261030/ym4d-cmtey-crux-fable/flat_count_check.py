#!/usr/bin/env python3
"""Brute-force cross-check (GUIDE) of the counting formula used in Proposition 5.1 of cmtey-crux-fable.md:
    #{U in G^links : U_p = s_p for all p} = |G|^(V-1) * N_tau(G)
on the smallest case that can be enumerated: G = Q_8 on the two-dimensional 2 x 2 torus (V = 4 sites, 8 links,
4 plaquettes, 8^8 = 16 777 216 configurations).  Expected: untwisted 8^3 * c_2(Q_8) = 512 * 40 = 20480;
one negative plaquette 8^3 * #{anticommuting pairs} = 512 * 24 = 12288; two negative plaquettes = untwisted class.
Integer arithmetic only (numpy int8 tables).
"""
import itertools
import numpy as np

AX = [[0, 1, 2, 3], [1, 0, 3, 2], [2, 3, 0, 1], [3, 2, 1, 0]]
SG = [[0, 0, 0, 0], [0, 1, 0, 1], [0, 1, 1, 0], [0, 0, 1, 1]]
MUL = np.zeros((8, 8), dtype=np.int8)
for x in range(8):
    for y in range(8):
        a1, s1, a2, s2 = x // 2, x % 2, y // 2, y % 2
        MUL[x, y] = 2 * AX[a1][a2] + (s1 + s2 + SG[a1][a2]) % 2
INV = np.zeros(8, dtype=np.int8)
for x in range(8):
    for y in range(8):
        if MUL[x, y] == 0:
            INV[x] = y

L = 2
sites = list(itertools.product(range(L), repeat=2))
link_index = {}
for s in sites:
    for a in range(2):
        link_index[(s, a)] = len(link_index)


def plaq_links(x):
    xa = ((x[0] + 1) % L, x[1])
    xb = (x[0], (x[1] + 1) % L)
    return link_index[(x, 0)], link_index[(xa, 1)], link_index[(xb, 0)], link_index[(x, 1)]


plaqs = [plaq_links(x) for x in sites]


def count(signs):
    # signs[k] = target value of plaquette k: 0 (= +1) or 1 (= -1)
    total = 0
    grids = np.meshgrid(*[np.arange(8, dtype=np.int8)] * 6, indexing='ij')
    for u0 in range(8):
        for u1 in range(8):
            vals = [np.full(grids[0].shape, u0, dtype=np.int8), np.full(grids[0].shape, u1, dtype=np.int8)] + list(grids)
            ok = np.ones(grids[0].shape, dtype=bool)
            for k, (l1, l2, l3, l4) in enumerate(plaqs):
                w = MUL[vals[l1], vals[l2]]
                w = MUL[w, INV[vals[l3]]]
                w = MUL[w, INV[vals[l4]]]
                ok &= (w == signs[k])
            total += int(ok.sum())
    return total


if __name__ == "__main__":
    print("untwisted:", count([0, 0, 0, 0]), "expected", 512 * 40)
    print("one negative plaquette:", count([1, 0, 0, 0]), "expected", 512 * 24)
    print("two negative plaquettes:", count([1, 1, 0, 0]), "expected", 512 * 40)
