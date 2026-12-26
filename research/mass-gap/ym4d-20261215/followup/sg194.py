"""Finite algebra diagnostics for SG194. A hidden binary law, not Wilson data."""
import itertools
import math
import numpy as np


def outcomes(n):
    return np.array(list(itertools.product((-1, 1), repeat=n)), dtype=int)


def divergence(p, q):
    return float(np.sum(p * np.log(p / q)))


def interlacing():
    # Axes are pin, G_0,F_0,...,G_3,F_3. Alternating sites are the thin lists.
    x = outcomes(9)
    latent = outcomes(4)
    w = np.prod(1 + .35 * latent * np.roll(latent, 1, axis=1), axis=1)
    w /= w.sum()
    means = np.zeros((len(w), 9))
    means[:, 0] = .72 * latent[:, 0]
    means[:, 1::2] = .38 * (latent - np.roll(latent, 1, axis=1))
    means[:, 2::2] = .61 * latent
    # Form the joint law by a sum over latent paths.
    p = sum(a * np.prod((1 + x * m) / 2, axis=1) for a, m in zip(w, means))

    def groups(cols):
        return ((x[:, cols]+1)//2) @ (1 << np.arange(len(cols)))

    def marginal(cols):
        g = groups(cols)
        return np.bincount(g, weights=p)[g]

    def forecast(j, cols, law):
        g = groups(cols)
        return (np.bincount(g, weights=law * x[:, j]) /
                np.bincount(g, weights=law))[g]

    # Two retained arcs and an intervening deleted pair, still in real prefixes.
    q = marginal([0]) * marginal([1,2,3,4]) * .25 * marginal([7,8])
    np.testing.assert_allclose([p.sum(),q.sum()], [1,1], atol=1e-14)
    chain = sq = extra = 0.
    for j in range(1,9):
        u = forecast(j, list(range(j)), p)
        v = forecast(j, list(range(j)), q)
        chain += p @ np.log((1+x[:, j]*u)/(1+x[:, j]*v))
        sq += p @ (u-v)**2
        if j % 2:
            earlier = [0] + list(range(j-3, 0, -4))
            a = forecast(j, earlier, p)
            np.testing.assert_allclose(p @ (u*u-a*a), p @ (u-a)**2, atol=1e-14)
            extra += p @ (u-a)**2
    np.testing.assert_allclose(chain, divergence(p,q), atol=1e-14)
    assert 0 < sq <= 2*chain and extra > 1.e-6
    # A current ordinary sign carries information absent from the arc prefix.
    assert p @ forecast(7, [8], q)**2 > 1.e-6
    np.testing.assert_allclose(forecast(7, list(range(7)), q), 0, atol=1e-14)


def ordered_pairs():
    # Compare raw matrix products with the restricted thermal sum of section 3.
    R = np.array([[.78,.22],[.22,.78]])
    A = np.array([[.8,-.25],[.15,-.1]]) * np.linalg.matrix_power(R, 2)
    H, w, l, t, E = 26, 2, 3, 10, .18
    z = np.trace(np.linalg.matrix_power(R,H))
    s, U = np.linalg.eigh(R)
    f = (U.T @ A @ U)**2 / z
    inside = s[None,:] / s[:,None] >= math.exp(-E)
    def pairs(k):
        a = f * s[None,:]**k * s[:,None]**(H-2*w-k)
        raw = np.trace(A @ np.linalg.matrix_power(R,k) @ A.T @
                       np.linalg.matrix_power(R,H-2*w-k)) / z
        np.testing.assert_allclose(a.sum(),raw,atol=1e-14)
        return a
    a, b, c = map(pairs,(0,l,t))
    assert 0 < b[0,1] < c[0,1] and inside[0,1] and not inside[1,0]
    assert b[inside].sum() <= math.exp((t-l)*E)*c[inside].sum()
    assert b[~inside].sum() <= math.exp(-l*E)*a.sum()


if __name__ == "__main__":
    interlacing()
    ordered_pairs()
    print("SG194 finite prefix and thermal pair diagnostics passed")
