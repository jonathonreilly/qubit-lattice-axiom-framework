"""Floating-point guide on three Haar tiles. Prints Rayleigh quotients only."""

import os
from itertools import combinations, product
from math import sqrt

for option in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
               "VECLIB_MAXIMUM_THREADS", "BLIS_NUM_THREADS"):
    os.environ[option] = "1"

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh

from check import colour, plaquette


SIDE = 6


def multiplicity(site, active):
    return 2**sum(axis in active or 0 < x < SIDE for axis, x in enumerate(site))


def multiply(left, right):
    a, u = left[:, 0], left[:, 1:]
    b, v = right[:, 0], right[:, 1:]
    real = a*b - np.sum(u*v, axis=1)
    vector = a[:, None]*v + b[:, None]*u + np.cross(u, v)
    return np.column_stack((real, vector))


def folded_operator(seed):
    selected = {}
    complementary = {}
    faces = []
    for site in product(range(SIDE+1), repeat=4):
        for axis in range(4):
            if site[axis] < SIDE:
                index = selected if colour(site, axis) < 2 else complementary
                index[site, axis] = len(index)
        for first, second in combinations(range(4), 2):
            if site[first] < SIDE and site[second] < SIDE:
                faces.append((plaquette(site, first, second), (first, second)))

    rng = np.random.default_rng(seed)
    quaternions = rng.normal(size=(len(complementary), 4))
    quaternions /= np.linalg.norm(quaternions, axis=1)[:, None]
    links = np.zeros((4, len(faces), 4))
    slots = np.empty((len(faces), 2), dtype=int)
    endpoints = np.empty_like(slots)
    weights = np.empty(len(faces))
    for i, (face, axes) in enumerate(faces):
        slots[i] = [k for k, edge in enumerate(face) if edge in selected]
        first, second = (face[k] for k in slots[i])
        endpoints[i] = selected[first], selected[second]
        site = face[0][0]
        weights[i] = multiplicity(site, axes) / sqrt(
            multiplicity(first[0], (first[1],)) * multiplicity(second[0], (second[1],)))
        for k, edge in enumerate(face):
            if edge in complementary:
                links[k, i] = quaternions[complementary[edge]]

    basis = np.eye(4)
    conjugate = np.array([1, -1, -1, -1])
    rows = []
    columns = []
    values = []
    indices = np.arange(len(faces))
    for a, b in product(range(4), repeat=2):
        links[slots[:, 0], indices] = basis[a]
        links[slots[:, 1], indices] = basis[b]
        left = multiply(links[0], links[1])
        right = multiply(links[2]*conjugate, links[3]*conjugate)
        trace = left[:, 0]*right[:, 0] - np.sum(left[:, 1:]*right[:, 1:], axis=1)
        rows.append(4*endpoints[:, 0] + a)
        columns.append(4*endpoints[:, 1] + b)
        values.append(weights*trace)
    size = 4*len(selected)
    half = coo_matrix((np.concatenate(values), (np.concatenate(rows), np.concatenate(columns))),
                      shape=(size, size)).tocsr()
    return half + half.T


if __name__ == "__main__":
    for seed in (1, 2, 3):
        matrix = folded_operator(seed)
        start = np.random.default_rng(2145).normal(size=matrix.shape[0])
        _, vectors = eigsh(matrix, k=1, which="LA", v0=start, tol=1e-8)
        vector = vectors[:, 0]
        quotient = (vector @ (matrix @ vector)) / (vector @ vector)
        print(f"Haar seed {seed}, folded trial quotient {quotient:.6f} (guide only)")
