"""Finite diagnostics for TC136. Run with Python 3 and NumPy.

Tests the coefficient by rational arithmetic and the gluing on a small
positive binary face model. No Wilson data or asymptotic inference.
"""

from fractions import Fraction as Q
from math import exp, pi, sqrt
import numpy as np


def coefficients():
    s = Q(2, 15)
    x, y = Q(1223, 1000), Q(912, 1000)
    assert x**15 > Q(9, 2)**2 and y**15 > Q(1, 4)
    a = (1 + s) / (1 - s)
    cost = x * (2 + y * (1 + Q(2, 7) * a)) / 4
    assert cost < Q(995, 1000)
    # Restore the unprojected second cost. Even a lower bound now fails.
    x0, y0 = Q(122, 100), Q(91, 100)
    assert x0**15 < Q(9, 2)**2 and y0**15 < Q(1, 4)
    old = x0 * (2 + y0 + Q(2, 7) * a * (1 + y0)) / 4
    assert old > 1
    z = s
    for _ in range(5):
        z = min(4, 2 * z - Q(1, 32))
    assert z - 3 == Q(143, 480)
    print("induction upper, unaltered lower, five-step surplus", cost, old, z - 3)


def cell_tensor():
    # Q(ab,dc) is the sum of three outer products.
    cell = np.ones((2, 2, 2, 2))
    for i in [0, 1]:
        cell[i, i, i, i] += 1
    return cell


def rectangle(x, y):
    # a bottom, b right, c top, d left. All side words read in
    # increasing coordinates. Contract rows left to right, then stack.
    cell = cell_tensor()
    row = cell.copy()
    for _ in range(x - 1):
        row = np.einsum("abcd,efgb->aefcgd", row, cell).reshape(
            2 * row.shape[0], 2, 2 * row.shape[2], 2
        )
    out = row
    for _ in range(y - 1):
        out = np.einsum("abcd,cefg->abefdg", out, row).reshape(
            2**x, 2 * out.shape[1], 2**x, 2 * out.shape[3]
        )
    return out


def transfer(n):
    # Independent construction. For each pair of length-n strings,
    # take the two-dimensional trace around the periodic row.
    bits = (np.arange(2**n)[:, None] >> np.arange(n - 1, -1, -1)) & 1
    cell = cell_tensor()
    result = np.empty((len(bits), len(bits)))
    for i, b in enumerate(bits):
        for j, d in enumerate(bits):
            t = np.eye(2)
            for p, q in zip(b, d):
                t = t @ cell[:, p, :, q]
            result[i, j] = np.trace(t)
    return result


def half_projection(rect, basis, duration):
    h = int(np.log2(len(basis)))
    assert basis.shape[0] == rect.shape[1] == rect.shape[3]
    proj = basis @ basis.T
    rank = basis.shape[1]
    joined = np.einsum("abcd,bu,dv->aucv", rect, basis, basis)
    hs2 = np.sum(joined**2)
    # Fold the second rectangle backwards, reversing its y-coordinate.
    end = proj.reshape([2] * (2*h)).transpose(
        list(range(h)) + list(range(2*h - 1, h - 1, -1))
    ).ravel()
    cylinder = np.linalg.matrix_power(transfer(2*h), duration)
    val = end @ cylinder @ end
    top = np.linalg.eigvalsh(cylinder)[-1]
    assert np.isclose(end @ end, rank)
    assert np.isclose(val, hs2) and hs2 <= rank * top * (1 + 1e-12)
    return hs2 / top


def entropy(w, j):
    svals = np.linalg.svd(w.reshape(2**j, -1), compute_uv=False)
    p = svals**2
    return -sum(x * np.log(x) for x in p if x > 0)


def geometry():
    L = 4
    half = rectangle(L, 1)
    strip = rectangle(L, 2)
    square = rectangle(L, L)
    T = transfer(6)
    vals, vecs = np.linalg.eigh(T)
    w = vecs[:, -1]
    order = np.arange(64).reshape([2]*6).transpose(1, 2, 3, 4, 5, 0).ravel()
    assert np.allclose(w[order], w)
    S = np.array([entropy(w, j) for j in range(7)])
    assert np.all(np.diff(S, 2) <= 1e-12)
    assert S[1] <= S[4] and np.isclose(S[4], S[2])
    # Breaking cyclicity can invalidate the required ordering.
    bad = np.zeros((16, 2, 2))
    bad[0] = np.eye(2) / sqrt(2)
    assert entropy(bad.transpose(1, 2, 0), 1) > entropy(bad, 4) + 0.5
    # Glue the three pieces directly and compare with T_6^4.
    D = np.einsum("abcd,cexf,xgai->dbefgi", square, half, half, optimize=True)
    direct = np.einsum("dbefgi->dfibeg", D).reshape(64, 64)
    assert np.allclose(direct, np.linalg.matrix_power(T, L))
    assert np.isclose(w @ direct @ w, vals[-1]**L)
    basis = np.array([[1.0, -2.0], [2.0, 1.0]]) / sqrt(5)
    ratios = []
    for r in (1, 2):
        B = basis[:, :r]
        ratios.append(half_projection(half, B, L))
        U = np.kron(B, B)
        ratios.append(half_projection(strip, U, L))
        # Project all four short legs. Check the trace bound before
        # replacing the two half norms by periodic norms.
        K = np.einsum("abcd,bu,dv->aucv", half, B, B)
        H = np.einsum("auxv,xqcl->auclqv", K, K)
        trace_sum = 0.0
        for q in range(r):
            for v in range(r):
                Y = H[:, :, :, :, q, v].reshape(16*r, 16*r)
                trace_sum += sum(np.linalg.svd(Y, compute_uv=False))**2
        assert trace_sum <= (1 + 1e-12) * np.sum(K**2)**2
        assert np.isclose(np.sum(H**2), np.sum(
            np.einsum("abcd,bu,dv->aucv", strip, U, U)**2))
    # Test the rank price separately at small propagation. Dropping it
    # fails already for one square cell at full projected support.
    assert half_projection(cell_tensor(), np.eye(2), 1) > 1
    print("binary interval entropies", S.round(6))
    print("projected squared norms divided by periodic top", np.round(ratios, 6))


def costs():
    # Without the integrated pin price a normalized evaluation can be huge.
    p = Q(1, 1000)
    eval_norm_sq = 1 / p
    assert eval_norm_sq > 1 and p * eval_norm_sq == 1
    # Each retained subspace uses the same type probabilities. Copying
    # one observed letter d times does not give the product law.
    from math import comb
    d = 1000
    product_mass = sum(comb(d, j) * 3**(d-j)
                       for j in range(200, 301)) / 4**d
    copied_mass = sum(p for p, j in [(0.75, 0), (0.25, d)] if 200 <= j <= 300)
    assert product_mass > 0.999 and copied_mass == 0
    w = exp(-pi)
    assert 2*w/(1+w) > 88/2025
    assert 2*1/(1+1)**2 == 0.5
    print("independent typical mass, copied mass", product_mass, copied_mass)


if __name__ == "__main__":
    coefficients()
    geometry()
    costs()
