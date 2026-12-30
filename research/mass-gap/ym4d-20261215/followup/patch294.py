"""RP294 (6). Small alternating records with arbitrary internal weights."""
from itertools import product

import numpy as np


def alternating_checks():
    tau = np.tanh(1 / 8)
    for n in (2, 3, 4):
        spins = np.array(list(product((-1., 1.), repeat=n)))
        # Each connecting factor exp(x_i y_j / 8) has log cross-ratio 1/2.
        interaction = spins @ (spins + np.roll(spins, 1, axis=1)).T / 8
        for scale in (0., .3, 3.):
            logs = interaction + scale * (spins.sum(1)[:, None] -
                                           (spins @ np.arange(n))[None, :])
            joint = np.exp(logs - logs.max())
            joint /= joint.sum()
            a, b = joint.sum(1), joint.sum(0)
            whitened = joint / np.sqrt(a[:, None] * b[None, :])
            singular = np.linalg.svd(whitened, compute_uv=False)
            assert abs(singular[0] - 1) < 1e-12
            assert singular[1] <= 2 * tau + 1e-12
            if n == 2 and scale == 0.:
                # The two incident factors cannot be charged as one.
                assert singular[1] > tau + .05
            # Directly check the spectral form inequality in (6).
            root = np.sqrt(joint)
            p = (root[:, :, None] * np.eye(len(a))[:, None, :]).reshape(
                -1, len(a)) / np.sqrt(a)
            q = (root[:, :, None] * np.eye(len(b))[None, :, :]).reshape(
                -1, len(b)) / np.sqrt(b)
            ident = np.eye(joint.size)
            slack = (2 * ident - p @ p.T - q @ q.T -
                     (1 - 2 * tau) * (ident - np.outer(root, root)))
            assert np.linalg.eigvalsh(slack).min() >= -1e-11
    print("sparse redraw comparison and one-neighbor control pass")


if __name__ == "__main__":
    alternating_checks()
