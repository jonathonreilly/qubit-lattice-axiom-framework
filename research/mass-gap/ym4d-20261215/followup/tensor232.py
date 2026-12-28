"""BT232 finite diagnostics. No Wilson continuum or statistical input."""
from fractions import Fraction as F
from itertools import product
from math import asin, exp, log, pi

import numpy as np


def sign(number):
    # Mean of a private fair tie coin.
    return int(number > 0) - int(number < 0)


def bit_pairs(p, x):
    return {(a, b): (p if a else 1 - p) *
            (x * int(a == b) + (1 - x) * (p if b else 1 - p))
            for a, b in product((0, 1), repeat=2)}


def bit_block(pair, n):
    """Enumerate both half-count differences, without a tensor spectral formula."""
    law = {(0, 0): F(1)}
    for slot in range(n):
        step = 1 if slot < n // 2 else -1
        nxt = {}
        for (a, b), mass in law.items():
            for (i, j), weight in pair.items():
                key = a + step * i, b + step * j
                nxt[key] = nxt.get(key, F(0)) + mass * weight
        law = nxt
    assert sum(law.values()) == 1
    assert sum(sign(a) * p for (a, _), p in law.items()) == 0
    assert sum(sign(b) * p for (_, b), p in law.items()) == 0
    return sum(sign(a) * sign(b) * p for (a, b), p in law.items())


def rare():
    from math import ceil
    for p, x, y in [(F(1, 4), F(3, 4), F(0)),
                    (F(1, 6), F(1), F(0)),
                    (F(1, 5), F(2, 3), F(4, 9)),
                    (F(1, 64), F(1), F(0))]:
        m = max(value / bit_pairs(p, F(0))[key]
                for key, value in bit_pairs(p, x).items())
        d = x - y
        n = 2 * ceil(m / (2 * d))
        real = bit_pairs(p, x / 2)
        other = bit_pairs(p, y / 2)
        t = bit_block(real, n) - bit_block(other, n)
        assert d / 16 <= t <= d / 2
        assert sum(abs(real[k] - other[k]) for k in real) == 2*d*p*(1-p)
        assert t <= 2*n*d*p
        print("rare p, x, y, N, difference", p, x, y, n, float(t))
    # Duplicate one pair across all slots. Equal list lengths kill it.
    assert all(sign(4*z - 4*z) == 0 for z in (0, 1))
    # Sharing the same tie coin at both ends of independent zero tests
    # fakes correlation one instead of zero in the product experiment.
    assert sum(a*b for a, b in product((-1, 1), repeat=2)) == 0
    assert sum(a*a for a in (-1, 1)) == 2


def conditional(joint, marginal):
    return joint / np.sqrt(np.outer(marginal, marginal))


def full_joint(joint, marginal, n):
    """Build the product on ordered words directly, with one independent flip per slot."""
    words = np.array(list(product(range(len(marginal)), repeat=n)))
    law = np.ones((len(words), len(words)))
    for j in range(n):
        a = words[:, j, None]
        b = words[None, :, j]
        law *= (joint[a, b] + marginal[a] * marginal[b]) / 2
    return words, law


def noncommuting():
    # Latent stationary chain, observed through one conditional law on both ends.
    nu = np.ones(3) / 3
    chain = np.array([[86, 14, 0], [14, 76, 10], [0, 10, 90]]) / 100
    emit = np.array([[7, 2, 1], [1, 7, 2], [3, 2, 5]]) / 10
    mu = nu @ emit
    joint = emit.T @ np.diag(nu) @ chain @ emit
    late = emit.T @ np.diag(nu) @ chain @ chain @ emit
    a = conditional(joint, mu)
    b = conditional(late, mu)
    assert np.linalg.eigvalsh(b).min() > 0
    assert np.linalg.norm(a @ b - b @ a) > 1e-6
    eig, vec = np.linalg.eigh(a - b)
    d = eig[-1]
    f = vec[:, -1] / np.sqrt(mu)
    assert eig.min() > -1e-13 and abs(mu @ f) < 1e-12
    m = np.max(emit / mu)
    assert d * np.max(f*f) <= m
    # Exact equal-weight list over the three pins, with two predictive assignments.
    c = ((chain - chain @ chain) @ emit @ f) / d
    v = (c @ emit) / emit.sum(axis=0)
    np.testing.assert_allclose(v, f, atol=2e-13)
    # Removing the denominator is detectable because mu is not uniform.
    assert np.linalg.norm((c @ emit) - f) > 1e-3
    rounded = np.round(c*64) / 64
    v2 = (rounded @ emit) / emit.sum(axis=0)
    assert np.max(abs(v2 - f)) < 1/64

    n = 4
    words, earlier = full_joint(joint, mu, n)
    _, later = full_joint(late, mu, n)
    marg = np.prod(mu[words], axis=1)
    np.testing.assert_allclose(earlier.sum(axis=1), marg, atol=1e-14)
    spectrum = np.linalg.eigvalsh(conditional(earlier-later, marg))
    assert spectrum.min() > -1e-12 and abs(spectrum.max()-d/2) < 1e-12
    s = f[words] @ np.array([1, 1, -1, -1]) / np.sqrt(n)
    assert abs(marg @ (s*s)-1) < 1e-12
    np.testing.assert_allclose((earlier-later) @ s, (d/2)*marg*s, atol=1e-14)
    # This example has a cheap fourth moment even below the general copy budget.
    assert marg @ (s**4) <= 4
    responses = np.sign(v2[words][:, :2].sum(axis=1) - v2[words][:, 2:].sum(axis=1))
    t = responses @ (earlier-later) @ responses
    assert abs(marg @ responses) < 1e-13
    assert d/16 <= t <= d/2
    print("noncommuting norm, product norm, signed response", d, spectrum.max(), t)


def controls():
    for n in (4, 20, 100):
        x = exp(-1/n)
        parity = x**n - x**(2*n)
        assert parity > (x - x**2) / 2
        assert 0 < parity / 2**n <= (x - x**2) / 2
    for t in (9, 25, 121):
        x = exp(-t)
        # The static sign gives an additional invariant in the product.
        one = np.array([1, x])
        joint = np.outer([1, 1], one).ravel()
        assert max(joint[1:]) == 1
        assert abs(max(joint - joint**2) - x*(1-x)) < 1e-15
        assert abs(-log(x)/t - 1) < 1e-12
    rates = []
    for k in (3, 8, 40, 200):
        t = k*k
        x = 2*asin((1+t)**-2)/pi
        y = 2*asin((1+2*t)**-2)/pi
        rates.append(-log(x-y)/t)
    assert all(b < a for a, b in zip(rates, rates[1:]))
    print("Gaussian sign difference rates", rates)


if __name__ == "__main__":
    rare()
    noncommuting()
    controls()

def radial():
    w = (F(7, 8), F(1, 8))
    p = (F(1, 16), F(9, 16))
    mu = sum(a*b for a, b in zip(w, p))
    var = sum(a*(b-mu)**2 for a, b in zip(w, p))
    d = var/(mu*(1-mu))
    for r in (F(0), F(1, 100)):
        q = [(1-r)*b + r*mu for b in p]
        J = [var/(b*(1-b)) for b in q]
        inv = sum(a/b for a, b in zip(w, J))
        assert d*((1-r)**2 + inv) == 1
        assert not r or d*((1-r) + inv) > 1


if __name__ == "__main__":
    radial()
