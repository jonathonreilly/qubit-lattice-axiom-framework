"""Finite algebra and failure controls for AD36. Run with Python 3 and NumPy."""
from itertools import product
from math import asinh, cosh, exp, factorial, log, pi, sinh, sqrt

import numpy as np


def require_close(x, y):
    assert np.allclose(x, y, rtol=5e-11, atol=5e-12), (x, y)


def normalized(raw):
    ev, v = np.linalg.eigh(raw)
    assert ev[0] > 0
    return raw / ev[-1], np.abs(v[:, -1]), ev / ev[-1], v


def finite_transfer():
    n, a, u = 4, 0.3, 3
    x = np.array(list(product([-1, 1], repeat=n)), dtype=float)
    m = np.exp(0.082 * (x * np.roll(x, 1, axis=1)).sum(axis=1))
    k = np.array([[0.81, 0.19], [0.19, 0.81]])
    full_k = np.ones((1, 1))
    for _ in range(n):
        full_k = np.kron(full_k, k)
    r, om, ev, vectors = normalized(m[:, None] * full_k * m[None, :])
    f = x[:, 0]
    b = om * f
    d = (np.linalg.solve(r, b) - r @ b) / (2 * a)
    sub = np.linalg.solve(k, np.diag([-1.0, 1.0]) @ k)
    op = np.kron(sub, np.eye(2 ** (n - 1))) * m[None, :] / m[:, None]
    require_close((op - op.T) @ om, 2 * a * d)
    # Orthogonality against each atom of *all* the remaining links.
    exterior = np.tile(np.eye(2 ** (n - 1)), (2, 1))
    require_close(exterior.T @ (om * d), 0)
    forward_bias = np.linalg.norm(exterior.T @ (om * (b - r @ b)))
    assert forward_bias > 1e-4

    # Conditional probabilities from the full transfer, local ratio from k.
    p = r * om[None, :] / om[:, None]
    require_close(p.sum(axis=1), 1)
    j = np.empty_like(p)
    for i, spin in enumerate(x):
        pair = np.where(np.all(x[:, 1:] == spin[1:], axis=1))[0]
        for sign in range(2):
            h = m[pair] ** 2 * k[:, sign]
            j[i, x[:, 0] == (2 * sign - 1)] = ((sub @ h) / h)[int(spin[0] > 0)] - (2 * sign - 1)
    require_close(om * (p * j).sum(axis=1), 2 * a * d)
    # Sum over two different neighbors, given the middle slice.
    joint = (om**2)[:, None, None] * p[:, :, None] * p[:, None, :]
    pair_cost = np.einsum("ijk,ij,ik", joint, j, j)
    single_cost = np.einsum("ijk,ij,ij->", joint, j, j)
    require_close(pair_cost, 4 * a**2 * (d @ d))
    assert single_cost > pair_cost + 0.02
    print(f"finite crossing   pair={pair_cost:.8f} single={single_cost:.8f} forward defect={forward_bias:.8f}")

    # E includes the entire first band and leaves a nonempty upper band.
    e = 2.2
    low = vectors[:, ev >= exp(-a * e)]
    proj = low @ low.T
    assert 1 < low.shape[1] < len(om)
    v = proj @ b / np.linalg.norm(proj @ b)
    eta = np.linalg.norm(v - b)
    ratio = abs(v @ d) / np.linalg.norm(d)
    lhs = n * exp(-2 * u * a * e) * max(0, ratio - eta) ** 4 / 2
    pu = np.linalg.matrix_power(p, u)
    info = np.sum(om[:, None] ** 2 * pu * np.log(pu / (om[None, :] ** 2)))
    heat = log(np.sum(ev ** (2 * u)))
    assert 0.0001 < lhs <= info <= heat + 1e-12
    print(f"finite pressure   lower={lhs:.8f} information={info:.8f} log_heat={heat:.8f}")

    # A coupled *temporal* rank-one perturbation destroys the product identity.
    perturbed = full_k + 0.009 * np.outer(1 + 0.6 * x[:, 0] + 0.3 * x[:, 1],
                                          1 + 0.6 * x[:, 0] + 0.3 * x[:, 1])
    rb, ob, _, _ = normalized(m[:, None] * perturbed * m[None, :])
    db = (np.linalg.solve(rb, ob * f) - rb @ (ob * f)) / (2 * a)
    defect = np.linalg.norm(exterior.T @ (ob * db))
    assert defect > 1e-4
    print(f"broken crossing   inverse-step defect={defect:.8f}")


def multipliers():
    # Character integral over Haar SU(2), checked against the independent series.
    t = (np.arange(1024) + 0.5) * (pi / 1024)
    for beta in (0.8, 2.5, 7.0):
        for j in range(7):
            integral = 2 * np.mean(np.exp(beta * np.cos(t)) * np.sin(t) *
                                   np.sin((j + 1) * t)) / (j + 1)
            bessel = sum((0.5 * beta) ** (2 * k + j + 1) /
                         (factorial(k) * factorial(k + j + 1)) for k in range(50))
            require_close(integral, 2 * bessel / beta)
    print("SU(2) multipliers 21 character integrals agree with Bessel series")


def spatial_coloring():
    # Build the incidence structure independently on an even and an odd torus.
    for n in (4, 5):
        points = list(product(range(n), repeat=3))
        edges = {(x, axis): [] for x in points for axis in range(3)}

        def shift(x, axis):
            return tuple((v + int(i == axis)) % n for i, v in enumerate(x))

        faces = []
        for x in points:
            for a, b in ((0, 1), (0, 2), (1, 2)):
                face = ((x, a), (x, b), (shift(x, b), a), (shift(x, a), b))
                for edge in face:
                    edges[edge].append(face)
                faces.append(face)
        colors = {}
        for edge, incident in edges.items():
            assert len(incident) == 4
            for face in incident:
                opposite = face[(face.index(edge) + 2) % 4]
                assert [p for p in incident if opposite in p] == [face]
            used = {colors.get(other) for face in incident for other in face}
            colors[edge] = min(set(range(13)) - used)
        assert all(len({colors[edge] for edge in face}) == 4 for face in faces)
        print(f"spatial side={n} private opposite edges={4*len(faces)} colors={len(set(colors.values()))}")

    # Haar angle integration of the two possible covariance eigenvalues.
    t = (np.arange(4096) + 0.5) * (pi / 4096)
    for r in (0, 0.125, 1, 7, 60, 600):
        weights = np.sin(t)**2 * np.exp(r * (np.cos(t) - 1))
        weights /= weights.sum()
        axial = weights @ ((np.cos(t) - weights @ np.cos(t))**2)
        transverse = weights @ (np.sin(t)**2 / 3)
        assert axial * (1+r)**2 > 0.2 and transverse * (1+r) > 0.2
    print("SU(2) staple covariance axial/transverse scales on six test strengths")


def controls():
    # Integrate the Gaussian formulas over a normalized three-variable product.
    # Each standard normal enters to degree at most two. Symmetric signs suffice.
    omega = 0.7
    for a in (0.125, 1 / 128, 1 / 2048):
        theta = 2 * asinh(a * omega / 2)
        gamma, q = sinh(theta) / a, exp(-theta)
        x, z, w = np.array(list(product([-1, 1], repeat=3)), dtype=float).T
        left, right = q * x + sqrt(1 - q**2) * z, q * x + sqrt(1 - q**2) * w
        jl, jr = 2 * (cosh(theta) * x - left), 2 * (cosh(theta) * x - right)
        pair, single = np.mean(jl * jr), np.mean(jl**2)
        require_close(pair, 4 * a * a * gamma**2)
        require_close(single - pair, 4 * (1 - q**2))
        assert single / pair > 1 / a
        print(f"oscillator a={a:.9f} cost={gamma:.8f} single/pair={single/pair:.4f}")

    # Count an inscribed cube with |j| <= L/(10T). This is a lower bound.
    for side in (1024, 16384, 262144):
        t = 2 * log(side)
        j = int(side / (10 * sqrt(3) * t))
        assert t * sqrt(1 + 12 * pi**2 * j**2) / side < 1
        lower = (2 * j + 1)**3 * log(1 + exp(-1))
        print(f"gapless L={side:6d} T=2 log L heat-log floor={lower:.5e}")


if __name__ == "__main__":
    finite_transfer()
    multipliers()
    spatial_coloring()
    controls()
