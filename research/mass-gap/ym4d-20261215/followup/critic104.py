"""RS104. Finite combinatorial and transfer tests, not asymptotic evidence."""
from collections import Counter, defaultdict
from itertools import product
from math import comb, exp, gcd, log, sqrt

import numpy as np


def shift(x, h):
    return x[h:] + x[:h]


def counts(t):
    return {h: comb(2*t, t+h) for h in range(-t, t+1)}


def test_transfer(n=5, B=4, divisor=64):
    # Integer numerator over divisor**(3*n) for each local weight.
    words = list(product(range(2), repeat=n))
    labels = {x: i for i, x in enumerate(words)}
    N = len(words)
    F = np.zeros((N, N), dtype=object)
    M = np.zeros_like(F)
    T0 = np.zeros_like(F)
    for a, x in enumerate(words):
        for d in words:
            w = sum(d[j-1] != d[j] for j in range(n))
            images = [(j+d[j]) % n for j in range(n)]
            assert n - len(set(images)) <= w
            F[a, labels[tuple(x[j] for j in images)]] += divisor**(n-w)
        for b, y in enumerate(words):
            M[a, b] = divisor**sum(u == v for u, v in zip(x, y))
        for h in (0, 0, 1, -1):
            T0[a, labels[shift(x, h)]] += 1
    T = F @ M @ F.T
    scale = divisor**(3*n)
    assert (T >= T0*scale).all()
    assert max(T.sum(axis=1)) <= 4*(divisor+1)**(2*n)*(divisor+2)**n
    assert np.array_equal(T, T.T)
    # Evaluate the unmodified and zero-error traces independently.
    Z0 = np.trace(np.linalg.matrix_power(T0, B))
    Z = np.trace(np.linalg.matrix_power(T, B))
    assert Z0 == sum(c*2**gcd(n, h) for h, c in counts(B).items())
    good = counts(B)[0] * 2**n
    assert good*scale**B <= Z0*scale**B <= Z
    excess = (Z - Z0 * scale**B)/(scale**B * N * 4**B)
    assert 0 <= excess <= exp(4*n*B/divisor) - 1
    vals = np.linalg.eigvalsh(np.array(T/scale, dtype=float))
    orbits = len({min(shift(x, j) for j in range(n)) for x in words})
    assert vals[0] >= -1e-10 and vals[-1] >= 4-1e-10
    assert vals[-orbits]/vals[-1] >= 2*exp(-4*n/divisor)-1-1e-10
    print(f"n={n} B={B} good={good} zero-error trace={Z0} orbits={orbits}")
    print(f"trace excess scaled={excess:.9f} slow ratio={vals[-orbits]/vals[-1]:.9f}")


def test_shifts(t=4):
    # Enumerate both sets of selectors including the time-zero display offset.
    obs = Counter()
    for d in product((0, 1), repeat=2*t):
        for e in product((0, 1), repeat=2*t):
            if sum(d) == sum(e):
                offset = sum(d[:t])-sum(e[:t])+d[t]-d[0]
                obs[offset] += 1
    assert obs == Counter({j: x*x for j, x in counts(t).items()})
    assert sum(obs.values()) == counts(2*t)[0]
    print(f"t={t} bridge counts={[obs[j] for j in sorted(obs)]}")


def test_forest(n=17, t=4):
    J = (1, 2, 5, 7)
    for h in range(1, 2*t+1):
        assert n//gcd(n, h) > len(J)
        agreements = sum(all((word >> i ^ word >> ((i+h) % n)) & 1 == 0 for i in J)
                         for word in range(1 << n))
        assert agreements == 2**(n-len(J))
    print(f"forest n={n} constraints={len(J)} shifts={2*t} agreements={agreements}")


def test_information(n=9, t=3):
    # Conditional entropy of the omitted sign given the exact opposite word
    # and the exact other signs in a window. Only entropy uses floating point.
    weights = {h: c*c for h, c in counts(t).items()}
    norm = sum(weights.values())
    gains = []
    for R in range((n+1)//2):
        J = [i for i in range(-R, R+1) if i]
        conditional = 0.0
        collision = 0
        for u in product((0, 1), repeat=n):
            bins = defaultdict(lambda: [0, 0])
            for h, w in weights.items():
                bins[tuple(u[(j-h) % n] for j in J)][u[-h]] += w
            for pair in bins.values():
                collision += sum(z*z for z in pair)
                conditional += sum(z*log(sum(pair)/z) for z in pair if z)
        factor = 2**(len(J)+1)
        denom = (2**n)*norm**2
        chi_num = factor*collision - denom
        assert 0 <= chi_num*norm <= denom*factor*(4*R+1)*max(weights.values())
        gain = log(2)-conditional/((2**n)*norm)
        assert -1e-11 <= gain <= chi_num/denom + 1e-11
        assert not gains or gain >= gains[-1]-1e-11
        gains.append(gain)
    print("exact-word local gains", *(f"{g:.7f}" for g in gains))


def test_crossing():
    for beta in (0.5, 4., 15.):
        for u, v in product((-1, 1), repeat=2):
            for z in (-2., 0., 1.5):
                bsum = -z*z/2-beta+sqrt(beta/2)*(u+v)*z
                direct = -(z-sqrt(beta/2)*(u+v))**2/2-beta*(u != v)
                assert abs(bsum-direct) < 1e-12


if __name__ == "__main__":
    test_transfer()
    test_shifts()
    test_forest()
    test_information()
    test_crossing()
