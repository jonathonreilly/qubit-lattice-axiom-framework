"""Finite contraction diagnostics for JA166i and SE166i. Run with assertions on."""

from itertools import product

import numpy as np


def near(a, b):
    np.testing.assert_allclose(a, b, rtol=2e-12, atol=2e-12)


def strip(weights, width, height):
    # Open strips by composing layers with fixed left and right bonds.
    rows = {}
    for left, right in product(range(2), repeat=2):
        layer = 0
        for inner in product(range(2), repeat=width - 1):
            bonds = (left, *inner, right)
            term = np.ones((1, 1))
            for a, b in zip(bonds, bonds[1:]):
                term = np.kron(term, weights[a, b])
            layer = layer + term
        rows[left, right] = layer
    sides = list(product(range(2), repeat=height))
    out = np.empty((2**height, 2**width, 2**height, 2**width))
    for l, left in enumerate(sides):
        for r, right in enumerate(sides):
            block = np.eye(2**width)
            for pair in zip(left, right):
                block = block @ rows[pair]
            out[l, :, r, :] = block
    return out


def torus(weights, width, height):
    # Independently sum periodic horizontal bonds by a trace for each word pair.
    words = list(product(range(2), repeat=width))
    row = np.zeros((len(words), len(words)))
    for i, j in product(range(len(words)), repeat=2):
        block = np.eye(2)
        for a, b in zip(words[i], words[j]):
            block = block @ weights[:, :, a, b]
        row[i, j] = np.trace(block)
    return np.linalg.matrix_power(row, height)


def folded(weights, width, height, start, end):
    def turn(test):
        rev = [int(f"{i:0{width}b}"[::-1], 2) for i in range(2**width)]
        return test[:, rev].ravel()

    transfer = torus(weights, 2 * width, height)
    value = turn(start) @ transfer @ turn(end)
    bound = np.linalg.norm(start) * np.linalg.norm(end) * np.linalg.norm(transfer, 2)
    assert value <= bound * (1 + 1e-12)
    return value, abs(value - start.ravel() @ transfer @ end.ravel())


def joint(rng):
    # A binary vertex model, with two distinct end tests. No Wilson estimates used.
    l, r, i, j = np.indices((2,) * 4) * 2 - 1
    weights = np.exp(.31 * (l*r + i*j) + .14 * (l+r)*(i+j) + .04 * (l+r+i+j))
    x, y, height = 1, 2, 2
    c = strip(weights, x, height)
    d = strip(weights, y, height)
    k = strip(weights, height, height)
    strip_xy = strip(weights, x+y, height)
    w = rng.normal(size=(3, 2**x, 2**y))
    v = rng.normal(size=(2, 2**x, 2**y))
    w /= np.linalg.norm(w)
    v /= np.linalg.norm(v)
    e = np.linalg.qr(rng.normal(size=(4, 3)))[0]
    f = np.linalg.qr(rng.normal(size=(4, 2)))[0]
    square = np.einsum("cbad,bk,dl->akcl", k, e, f).reshape(12, 8)
    full = np.einsum("atcs,kt,ls->akcl", strip_xy,
                     w.reshape(3, -1), v.reshape(2, -1)).reshape(12, 8)
    left = np.einsum("aiup,kij->akujp", c, w).reshape(12, -1)
    right = np.einsum("ujcq,lpq->ujpcl", d, v).reshape(-1, 8)
    near(left @ right, full)
    pairing = (e @ w.reshape(3, -1)).ravel() @ torus(weights, height+x+y, height)
    pairing = pairing @ (f @ v.reshape(2, -1)).ravel()
    near(pairing, (square * full).sum())

    start, end = w.reshape(3, -1), v.reshape(2, -1)
    value, wrong = folded(weights, x+y, height, start.T @ start, end.T @ end)
    near(value, np.sum(full**2))
    assert wrong > 1e-4
    near(folded(weights, x, height, np.einsum("kij,kpj->ip", w, w),
                np.eye(2**x))[0], np.sum(left**2))
    near(folded(weights, y, height, np.eye(2**y),
                np.einsum("lij,liq->jq", v, v))[0], np.sum(right**2))
    sx = np.linalg.svd(square, compute_uv=False)
    sy = np.linalg.svd(full, compute_uv=False)
    assert sy.sum() <= np.linalg.norm(left) * np.linalg.norm(right)
    bound = np.linalg.norm(sx, 4) * np.sqrt(np.linalg.norm(sy) * sy.sum())
    assert abs(pairing) <= bound
    print(f"JA pairing {pairing:.9g} fourth/second/first bound {bound:.9g} "
          f"fold {value:.9g} wrong reversal error {wrong:.9g}")


def entropy(rho):
    values = np.linalg.eigvalsh(rho)
    assert values.min() >= -1e-12
    near(values.sum(), 1)
    a = values[values > 1e-14]
    return -(a * np.log(a)).sum()


def alignment(rng):
    # Quaternion units in the order 1,i,j,k,-1,-i,-j,-k.
    table = np.array([[0, 1, 2, 3], [1, 4, 3, 6], [2, 7, 4, 1], [3, 2, 5, 4]])
    mult = np.block([[table, table ^ 4], [table ^ 4, table]])
    inverse = np.argmin(mult, axis=1)
    rel = mult[inverse]
    proj = np.zeros((64, 64))
    for t in range(8):
        shift = np.eye(8)[mult[t]]
        proj += np.kron(shift, shift) / 8
        np.testing.assert_array_equal(rel[np.ix_(mult[t], mult[t])], rel)
    near(proj @ proj, proj)
    for support in ([0], [0, 1, 2], [0, 1, 4, 5], list(range(8))):
        mask = np.isin(rel, support)
        pe = proj * mask.ravel()
        near(pe, pe.T)
        amplitude = rng.normal(size=(8, 2, 3, 4))
        if len(support) in (1, 4):
            amplitude[:] = 1  # Subgroup coset equalities.
        psi = (amplitude[rel] * mask[:, :, None, None, None]).transpose(0, 2, 1, 3, 4)
        psi /= np.linalg.norm(psi)
        a, b, ab = (psi.reshape(16, -1), psi.transpose(2, 3, 0, 1, 4).reshape(24, -1),
                    psi.reshape(-1, 4))
        info = entropy(a @ a.T) + entropy(b @ b.T) - entropy(ab.T @ ab)
        p = np.bincount(rel.ravel(), weights=(psi**2).sum(axis=(1, 3, 4)).ravel())
        p = p[p > 0]
        twice = 2 * (p * np.log(8 * p)).sum()
        ka = np.einsum("gahbz,Gahbz->gG", psi, psi)
        kb = np.einsum("gahbz,gaHbz->hH", psi, psi)
        overlap = np.trace(np.kron(ka, kb) @ pe)
        cap = (len(support) / 8)**2
        assert overlap <= cap + 1e-12 and info >= twice - 1e-12
        if len(support) in (1, 4):
            near(overlap, cap)
            near(info, twice)
        print(f"SE support {len(support)} I {info:.9g} 2D {twice:.9g} "
              f"overlap {overlap:.9g} cap {cap:.9g}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    random = np.random.default_rng(166)
    joint(random)
    alignment(random)
