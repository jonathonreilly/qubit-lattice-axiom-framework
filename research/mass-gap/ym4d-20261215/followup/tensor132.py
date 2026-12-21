"""TW132 finite checks. Python 3 and NumPy. No Monte Carlo inference."""
from itertools import combinations, permutations, product
from math import atanh, exp, fsum, isclose, log, log1p, sqrt

import numpy as np


def close(a, b, tol=2e-11):
    assert isclose(a, b, rel_tol=tol, abs_tol=tol * max(abs(a), abs(b), 1e-16)), (a, b)


def partitions(t):
    """Explicit sum over terminal assignments for a two-copy row kernel."""
    m = len(t)
    x, y = np.indices((m, m))
    return np.array([np.sum(t[x, x ^ ((x ^ y) & a)] * t[y, y ^ ((x ^ y) & a)])
                     for a in range(m)])


def check_logs():
    # Strictly positive, non-product PSD transfer. Construct independently
    # of the swap ratios and diagonalize for the heat comparison.
    b = np.arange(1, 65, dtype=float).reshape(8, 8)
    t = (np.sin(b * 1.7) + 1.2) @ (np.sin(b * 1.7) + 1.2).T + 27 * np.eye(8)
    t /= np.linalg.norm(t, ord=2)
    eig = np.linalg.eigvalsh(t)
    z = partitions(np.linalg.matrix_power(t, 4))
    heat = 2 * log(sum(eig ** 4)) - log(sum(eig ** 8))
    wrong = []
    for order in permutations((1, 2, 4)):
        a = 0
        total = lost = 0.
        for e in order:
            other = 7 ^ (a | e)
            p = z[a | e] / (z[a] + z[a | e])
            q = z[other] / (z[other] + z[other | e])
            disagree = (1 - p) * q + p * (1 - q)
            d = (q - p) / disagree
            close(2 * atanh(d), log(q / (1 - q)) - log(p / (1 - p)))
            total += atanh(d)
            lost += atanh(q - p)  # deliberately omit conditioning
            for prob in (p, q, 1 - p, 1 - q):
                close(fsum((1 - prob) ** k / k for k in range(1, 201)), -log(prob))
            a |= e
        close(total, heat)
        wrong.append(abs(lost - heat))
    assert min(wrong) > 1e-3
    return heat


def gauge_square():
    # One square per row with Z2 gauge links and n=4. Integrate its four
    # temporal links by exhaustive Haar sums. In this graph temporal peeling
    # leaves either the complete square or nothing in each step.
    beta, n = .38, 4
    rows = 1 - 2 * ((np.arange(16)[:, None] >> np.arange(4)) & 1)
    spatial = np.exp(-.5 * beta * (1 - rows.prod(axis=1)))
    gauges = rows * np.roll(rows, 1, axis=1)
    faces = rows[:, None, None, :] * rows[None, :, None, :] * gauges[None, None, :, :]
    w = np.exp(-beta * (1 - faces))
    bare = w.prod(axis=3).mean(axis=2)
    t = bare * np.outer(spatial, spatial) / 16
    erased = np.outer(spatial, spatial) / 16
    # Direct leaf-sum check for each nonempty proper subset of the cycle.
    kappa = (1 + exp(-2 * beta)) / 2
    for k in range(1, 4):
        for edges in combinations(range(4), k):
            np.testing.assert_allclose(w[..., list(edges)].prod(axis=3).mean(axis=2),
                                       kappa ** k, rtol=1e-13)
    assert np.ptp(bare) > 1e-3  # erasing the cycle as a tree is false
    # For each missing edge of the cycle the four sheets factor. Inclusion
    # and exclusion thus give the constant removed from the joint crossing.
    a = exp(-8 * beta)
    removed = kappa ** 16 - (kappa ** 4 - a) ** 4
    traces = {}
    for mask in product((0, 1), repeat=n):
        kernel = np.eye(16)
        for cut in mask:
            kernel = kernel @ (erased if cut else t)
        traces[mask] = partitions(kernel)
    full = traces[(0,) * n]
    biggest = 0.
    for e in (1, 2, 4, 8):
        for prefix in range(16):
            if prefix & e:
                continue
            b = 15 ^ (prefix | e)

            def pair(v):
                return np.array([v[prefix] * v[b], v[prefix | e] * v[b | e]])

            all_z = pair(full)
            wind = np.zeros(2)
            for mask, v in traces.items():
                term = pair(v)
                # A cut creates an exact orientation cancellation even when
                # the individual two-copy products use nonsymmetric kernels.
                if any(mask):
                    close(*term)
                wind += (-removed) ** sum(mask) * term
            assert np.all(wind > 0) and np.all(wind < all_z)
            close(*(all_z - wind))
            d = (all_z[0] - all_z[1]) / all_z.sum()
            assert abs(d) <= wind.sum() / all_z.sum() + 1e-11
            biggest = max(biggest, abs(d))
    assert biggest > 1e-8
    return biggest


def winding(n, closed):
    # Strip of n spatial squares by n periodic time steps. An inconsistent
    # potential is detected exactly by a second visit with opposite bit.
    root = (n // 2, 0)
    if root in closed:
        return False
    bit = {root: 0}
    stack = [root]
    while stack:
        x, t = stack.pop()
        for y, u in ((x+1, t), (x-1, t), (x, (t+1) % n), (x, (t-1) % n)):
            if not (0 <= y < n) or (y, u) in closed:
                continue
            flip = {t, u} == {n//2 - 1, n//2}
            v = bit[x, t] ^ flip
            if (y, u) not in bit:
                bit[y, u] = v
                stack.append((y, u))
            elif bit[y, u] != v:
                return True
    return False


def check_labels():
    # Verify every endpoint offset in the proposed four-sheet permutation.
    # Flipping c at an unrelated terminal must not change its assignment.
    wrong = 0
    for j, h, c, l in product((0, 1), repeat=4):
        for terminal in ("remote", "edge", "old", "ordinary"):
            def offset(run, orientation):
                return {"remote": run, "edge": run ^ orientation,
                        "old": 1, "ordinary": 0}[terminal]
            old = j ^ offset(h, c)
            new = (j ^ l) ^ offset(1 ^ h, 1 ^ c)
            assert new == old ^ l ^ (terminal == "remote")
            wrong += new != old ^ l  # omitted crossing correction
    assert wrong > 0
    n = 8
    assert winding(n, set())
    assert not winding(n, {(x, 3) for x in range(n)})
    assert winding(n, {(x, 3) for x in range(1, n)})
    blocked = {(n//2, 1), (n//2, n-1), (n//2+1, 0), (n//2-1, 0)}
    assert not winding(n, blocked)  # winding elsewhere does not reach root
    # With n=8 a small witness has size one. Without a diagonal pair
    # of closed sites and with the root open, winding must persist.
    sites = set(product(range(n), repeat=2)) - {(n//2, 0)}
    for u, v in combinations(sites, 2):
        if abs(u[0]-v[0]) > 1 or 1 < abs(u[1]-v[1]) < n-1:
            assert winding(n, {u, v})


def sign_control():
    # Two four-level registers, then a qubit. Compute reduced purities
    # directly from the full thermal matrix via explicit partial traces.
    u = np.zeros((4, 4, 4, 2))
    for i, j in product((0, 1), repeat=2):
        u[i, j, i+2, j] = 1 / sqrt(2)
        u[i+2, i+2, j, j] = 1 / sqrt(2)
    u = u.reshape(4, 32)
    for eps in (0., 1.e-5):
        t = u.T @ u + eps * (np.eye(32) + np.ones((32, 32)) / 32)
        rho = np.linalg.matrix_power(t, 4)
        rho = (rho / rho.trace()).reshape((4, 4, 2) * 2)
        ae = np.einsum("abcdef->acdf", rho * np.eye(4)[None, :, None, None, :, None])
        a = np.einsum("abcb->ac", ae)
        if not eps:
            close((ae ** 2).sum(), 5 / 16)
            close((a ** 2).sum(), 1 / 4)
        else:
            assert t.min() > 0 and np.linalg.eigvalsh(t)[0] > 0
        assert (ae ** 2).sum() > (a ** 2).sum()


def spectral():
    for n in (32, 64, 128):
        v = (16 * n) ** 3
        eps, lam = 1. / v, exp(-1. / v)
        p = np.array([1-eps, eps])
        t = lam * np.eye(2) + (1 - lam) * np.tile(p, (2, 1))
        assert abs(np.trace(np.linalg.matrix_power(t, n)) - 1 - lam ** n) < 1e-11
        assert log1p(lam ** n) / v <= log(2) / v
        assert -log(lam) < 1. / n
        close(log(2) / v, log1p(1.) / v)
        assert log1p(exp(-n)) <= exp(-n)
        # At least this many zero-deleted box modes have n E <= 1.
        m = (2 * int(round(v ** (1/3)) / (12*n)) + 1) ** 3 - 1
        assert m * -log1p(-exp(-1)) / v > 1e-3 / n ** 3


if __name__ == "__main__":
    heat, signal = check_logs(), gauge_square()
    check_labels()
    sign_control()
    spectral()
    print("TW132 finite controls passed. Log purity", heat, "square bias", signal)
