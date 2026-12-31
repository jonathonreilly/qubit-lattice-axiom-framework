"""Compare two response formulas by exhaustive finite probability sums.

Use six spins with inhomogeneous pair weights. Spins 0 and 1
carry the contrast. Spins 2 through 5 make the initial observation.
Spin rotation has order three in the ternary test. No gauge-theory
or continuum conclusion is inferred from these distributions.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod
from resource import RUSAGE_SELF, getrusage


def run(q, coupling, paired, order):
    def weight(u):
        return prod(1 + coupling * c * (u[i] == u[j])
                    for i, j, c in ((0, 2, 1), (1, 3, 1), (0, 1, 2),
                                    (2, 4, 3), (3, 4, 3), (4, 5, 1),
                                    (0, 5, 1), (1, 5, 1)))

    weights = {u: weight(u) for u in product(range(q), repeat=6)}
    total = sum(weights.values())
    source = {u: (u[0] == 0) - (u[1] == 0) for u in weights}

    def average(f):
        return sum(F(w, total) * f(u) for u, w in weights.items())

    def conditional(keep, f):
        def key(u):
            return tuple(u[i] for i in keep)

        den, num = defaultdict(int), defaultdict(F)
        for u, w in weights.items():
            k = key(u)
            den[k] += w
            num[k] += w * f(u)
        table = {k: num[k] / den[k] for k in den}
        return {u: table[key(u)] for u in weights}

    keep = {2, 3, 4, 5}
    pred = conditional(keep, source.get)
    initial = energy = average(lambda u: pred[u]**2)
    retained = F(1)
    strict = exact = repeated = 0
    for x in order:
        if x not in keep:
            repeated += 1
            continue

        def rotate(u):
            return u[:x] + ((u[x] + 1) % q,) + u[x+1:]

        ratio = {u: F(weights[rotate(u)], weights[u]) for u in weights}
        mean = conditional(keep, ratio.get)
        cov = conditional(keep, lambda u: ratio[u] * (source[u] - pred[u]))
        assert all(cov[u] == mean[u] * (pred[rotate(u)] - pred[u]) for u in weights)
        value = average(lambda u: cov[u]**2 / (mean[u] * (1 + mean[u]))) / 2
        raw = average(lambda u: ratio[u] / (1 + ratio[u])
                      * (pred[rotate(u)] - pred[u])**2) / 2

        old = pred
        remove = {2, 3} if paired and x in {2, 3} else {x}
        keep -= remove
        pred = conditional(keep, source.get)
        new = average(lambda u: pred[u]**2)
        loss = average(lambda u: (old[u] - pred[u])**2)
        assert energy - new == loss
        assert 0 <= raw <= value <= loss
        if len(remove) == 1 and q == 2:
            assert value == loss
        strict += raw < value
        exact += value == loss
        retained *= (1 - value / energy) if energy else 1
        assert new <= initial * retained
        energy = new
        assert getrusage(RUSAGE_SELF).ru_maxrss < 2_000_000_000
    assert not energy
    if paired:
        assert repeated
    print(q, coupling, paired, order, strict, exact, repeated, retained)
    return strict


if __name__ == "__main__":
    hits = sum(run(q, c, paired, order)
               for q in (2, 3) for c in (0, 1, 9) for paired in (False, True)
               for order in ((2, 3, 4, 2), (4, 3, 2, 4)))
    assert hits > 0
    print("strict improvements over raw acceptance", hits)
