"""Finite Haar transfer and substitutions for OP187i. No gauge model inference."""
from itertools import combinations, product

import numpy as np


def sphere():
    # Fourth moments of the 24-cell are precisely the S^3 moments.
    rows = []
    for i, j in combinations(range(4), 2):
        for a, b in product([-1, 1], repeat=2):
            row = np.zeros(4)
            row[i], row[j] = a, b
            rows.append(row)
    return np.array(rows) / np.sqrt(2)


def run():
    x = sphere()
    n = len(x)
    f = x[:, 0]
    w = np.eye(4)[0] - f[:, None] * x
    div = -3 * f
    d = 1 + .16 * x[:, 2]
    vel = .16 * w[:, 2]
    c = .91
    # Kernel matrices include the counting probability weight on the right.
    kernel = 1 + c * (x @ x.T)
    t = np.outer(d, d) * kernel / n
    dt = (np.outer(vel, d) * kernel + np.outer(d, d) * c * (w @ x.T)) / n
    # Independent contraction in feature space, including the Haar divergence.
    base = np.column_stack((np.ones(n), np.sqrt(c) * x))
    b = d[:, None] * base
    db = vel[:, None] * base + d[:, None] * np.column_stack(
        (np.zeros(n), np.sqrt(c) * w))
    gram = b.T @ b / n
    skew = b.T @ (db + .5 * div[:, None] * b) / n
    assert np.max(np.abs(skew + skew.T)) < 1e-14
    eigen, u = np.linalg.eigh(gram)
    transformed = u.T @ skew @ u
    power = np.linalg.matrix_power
    errors, controls = [], []
    for r in (2, 3, 4):
        j = 2 * r
        k = power(t, j)
        z = np.sum(k * k)
        expected = np.sum(np.outer(eigen, eigen)**(j-1) * transformed**2) / z
        # Sum over three rows. Varies the middle cut at r, not the antipode.
        short = power(t, r)
        p = (dt @ power(t, r-1)) / short
        far = (dt @ power(t, j-1)) / k
        joint = short[:, :, None] * short[None, :, :] * k[:, None, :] / z
        v = p[:, :, None] - far[:, None, :]
        # Integrate the score with x, y, z retained before pairing with v.
        score = p.T[None, :, :] + far.T[:, None, :] + div[None, None, :]
        contact = np.sum(joint * v * score)
        collapsed = np.sum(joint * v * (2 * far.T + div[None, :])[:, None, :])
        controls.append(abs(collapsed / (2 * expected)))
        errors.append(abs(contact / (2 * expected) - 1))
        # Omitting the second prediction kills the whole contact.
        bad = np.sum(joint * p[:, :, None] * score)
        controls.append(abs(bad / (2 * expected)))
        assert np.sum(joint * v**2) * np.sum(joint * score**2) >= contact**2
        print("radius", r, "contact", contact, "positive trace", expected)
    print("max relative residual", max(errors), "premature projection or wrong predictor ratio", max(controls))
    assert max(errors) < 2e-10 and max(controls) < 2e-10

    # A non-symmetric finite substitution with a genuinely skew part.
    a = np.outer(1 + .4 * f, 1 + x[:, 2] - .3 * f) / n
    m = a - a.T
    k = power(t, 4)
    direct = -np.trace((m @ k) @ (m @ k))
    determinant = 0.
    for i, j, l, p in product(range(n), repeat=4):
        determinant -= .5 * m[i, j] * m[l, p] * (
            k[j, l] * k[i, p] - k[i, l] * k[j, p])
    print("opposite determinant", determinant, "relative residual", abs(determinant/direct - 1))
    assert direct > 0 and abs(determinant/direct - 1) < 1e-10


if __name__ == "__main__":
    run()
