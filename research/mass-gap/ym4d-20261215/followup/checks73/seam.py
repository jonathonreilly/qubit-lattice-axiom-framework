"""Check TS73 by a finite reversible chain with an interacting exterior."""
from itertools import product
import sys

import numpy as np

from faces import budget


def positive(rng, n):
    a = rng.uniform(0.01, 1, (n, n))
    a = a @ a.T + 0.3*np.eye(n)
    return a / np.linalg.eigvalsh(a)[-1]


def close(a, b):
    np.testing.assert_allclose(a, b, rtol=2e-10, atol=2e-12)


def experiment(rng, d, e, coupling):
    # Full symmetric transfer in counting coordinates, local diagonal coupling.
    p, r = positive(rng, d), positive(rng, e)
    h = coupling*rng.uniform(-1, 1, (d, e))
    w = np.exp(h.reshape(-1))
    full = w[:, None]*np.kron(p, r)*w[None, :]
    eig, vec = np.linalg.eigh(full)
    full /= eig[-1]
    psi = abs(vec[:, -1])
    transition = full*psi[None, :]/psi[:, None]
    law = psi**2
    close(transition.sum(axis=1), 1)
    close(law @ transition, law)
    pi = law.reshape(d, e).sum(axis=1)
    mu = law.reshape(d, e).sum(axis=0)
    f = psi.reshape(d, e)/np.sqrt(mu)
    bound = 2*abs(h).max()
    m = r/eig[-1]
    norm = np.linalg.eigvalsh(m)[-1]
    assert np.exp(-bound)-1e-12 <= norm <= np.exp(bound)+1e-12
    # Recover the uncoupled exterior directly from the divided two-end law.
    joint = (law[:, None]*transition).reshape(d, e, d, e)
    restored = joint/(f[:, :, None, None]*f[None, None, :, :])
    value = restored/(p[:, None, :, None]*np.exp(h[:, :, None, None]+h[None, None, :, :]))
    close(value, np.broadcast_to((m*np.sqrt(np.outer(mu, mu)))[None, :, None, :],
                                value.shape))
    # Work in the actual exterior measure for the column recurrence.
    kernel = m*np.sqrt(mu[None, :]/mu[:, None])

    def cols(n):
        return f @ np.linalg.matrix_power(kernel, n).T

    def sizes(n):
        return np.linalg.norm(cols(n), axis=0)

    close(sizes(0), 1)
    excesses = 0
    for j in (1, 2, 3, 5):
        pj = np.linalg.matrix_power(p, j)
        q = (law[:, None]*np.linalg.matrix_power(transition, j)).reshape(d, e, d, e)
        inner = q.sum(axis=(1, 3))
        assert np.all(inner <= np.exp(2*bound*j)*pj*np.sqrt(np.outer(pi, pi))+1e-11)
        reduced = q.sum(axis=1)
        collision = np.sum(reduced**2/(pi[:, None, None]*law.reshape(1, d, e)))
        back = (law[:, None]*np.linalg.matrix_power(transition, 2*j)).reshape(d, e, d, e)
        close(collision, np.sum(np.diag(back.sum(axis=(1, 3)))/pi))
        assert collision <= np.exp(4*bound*j)*np.sum(pj**2)+1e-11
        s = sizes(j)
        assert np.all(s*s <= np.exp(4*j*bound)*sizes(2*j)+1e-11)
        assert np.all(f <= np.exp(j*bound)*(pj @ cols(j))+1e-11)
        assert np.all(f >= np.exp(-j*bound)*(pj @ cols(j))-1e-11)
        assert np.all(f*f <= np.exp(2*j*bound)*np.sum(pj**2, axis=1)[:, None]*s**2+1e-11)
        excesses += int(s.max() > norm**j + 1e-8)
    return excesses


if __name__ == "__main__":
    budget()
    random = np.random.default_rng(731)
    total = failures = 0
    for d, e, h in product((2, 3, 4), (2, 3, 6), (0, 0.01, 0.25, 0.9)):
        for _ in range(3):
            failures += experiment(random, d, e, h)
            total += 1
    assert failures > 0
    print("NumPy", np.__version__)
    print(total, "coupled or product transfers,", 4*total, "powers")
    print("two-end division, Markov returns, full collision and dyadic bounds passed")
    print("column maximum H_j exceeds the norm of the exterior power in cases", failures)
    print("peak resident bytes", budget(), file=sys.stderr)
