"""Exact finite controls for VP232. Run with Python 3, no third-party imports."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod


def variation(p, q):
    return sum(abs(p.get(x, 0) - q.get(x, 0)) for x in set(p) | set(q)) / 2


def finite_gauge_square():
    """4 by 4 vertices, signs on edges, face weights 3 or 1.

    In the free planar model the plaquette bits are independent by row
    elimination. A prescribed outer word fixes only their total parity:
    vertex sign changes act transitively on words with that parity.
    This gives an independent prediction for the four central edges.
    """
    vertices = list(product(range(4), repeat=2))
    rim = {v for v in vertices if any(x in (0, 3) for x in v)}
    edges = [(u, v) for u in vertices for v in vertices
             if (v[0] - u[0], v[1] - u[1]) in ((1, 0), (0, 1))]
    boundary = [e for e in edges if set(e) <= rim]
    internal = [e for e in edges if e not in boundary]
    core = [e for e in edges if not set(e) & rim]
    assert (len(boundary), len(internal), len(core)) == (12, 12, 4)
    faces = []
    for i, j in product(range(3), repeat=2):
        square = set(product((i, i + 1), (j, j + 1)))
        faces.append([e for e in edges if set(e) <= square])

    def conditional(pin):
        weights = Counter()
        for word in product((-1, 1), repeat=12):
            field = dict(zip(internal, word))
            field.update(pin)
            weight = prod(3 if prod(field[e] for e in face) == 1 else 1
                          for face in faces)
            weights[tuple(field[e] for e in core)] += weight
        total = sum(weights.values())
        return {word: F(count, total) for word, count in weights.items()}

    predictions = {}
    for sign in (-1, 1):
        pins = dict.fromkeys(boundary, 1)
        pins[boundary[0]] = sign
        predictions[sign] = conditional(pins)
        changed = {e: value * (-1 if (1, 0) in e else 1)
                   for e, value in pins.items()}
        assert changed != pins and conditional(changed) == predictions[sign]
        for word, observed in predictions[sign].items():
            flux = prod(word)
            expected = ((1 + flux * F(1, 2)) * (1 + sign * flux * F(1, 2)**8)
                        / (1 + sign * F(1, 2)**9) / 16)
            assert expected == observed
    distance = variation(predictions[1], predictions[-1])
    assert 0 < distance < 1
    return distance


def step(a, b, n):
    return (1 + a * b * F(1, 2)**n) / 2


def bridge(a, b, i, length):
    return step(a, 1, i) * step(1, b, length - i) / step(a, b, length)


def chain_pressure():
    """Stationary binary chain, conditional interior predictor at radius 2."""
    n = 7
    count = n - 4
    law = Counter()
    disagreement = F(0)
    for path in product((-1, 1), repeat=n):
        weight = prod(step(a, b, 1) for a, b in zip(path, path[1:])) / 2
        readings = [bridge(path[z-2], path[z+2], 2, 4) for z in range(2, n-2)]
        law[sum(readings) / count] += weight
        disagreement += weight * abs(readings[0] - readings[-1])
    assert sum(law.values()) == 1
    assert sum(v * p for v, p in law.items()) == F(1, 2)
    assert disagreement > 0

    # Choose t=34 log(1+1/1000) so every tilted weight is rational.
    base = F(1001, 1000)
    z = plain = changed = F(0)
    for x, px in law.items():
        for y, py in law.items():
            distance = abs(x - y)
            exponent = 34 * count * distance
            assert exponent.denominator == 1
            weight = px * py * base ** int(exponent)
            z += weight
            plain += px * py * distance
            changed += weight * distance
            # Clipped density test with the fair reference and gamma=1/4.
            gamma = F(1, 4)
            clip = lambda v: min(1, max(0, v / gamma))
            detected = (x - y) * (clip(2*(x-y)) - clip(2*(y-x)))
            assert detected <= distance <= detected + gamma
    changed /= z
    # Twice the arctanh series lies between 2u and 2u/(1-u**2).
    u, v = (z - 1) / (z + 1), (base - 1) / (base + 1)
    lower = u * (1 - v*v) / (34 * count * v)
    upper = u / (34 * count * v * (1 - u*u))
    assert 0 < plain <= lower <= upper <= changed < 1

    for size in (7, 13, 25):
        means = []
        for a, b in product((-1, 1), repeat=2):
            observations = []
            for i in range(3, size - 1):
                posterior = sum(step(a, u, i-2) * step(u, v, 4)
                                * step(v, b, size-1-i) * bridge(u, v, 2, 4)
                                for u, v in product((-1, 1), repeat=2))
                posterior /= step(a, b, size + 1)
                assert posterior == bridge(a, b, i, size+1)
                observations.append(posterior)
            means.append(sum(observations) / len(observations))
        diameter = max(means) - min(means)
        assert 0 < diameter <= F(2, size - 4)
    return plain


def phase_and_rate_controls():
    # A failure bit is assigned to the complement. The false alarm rate
    # must scale with the rare prior for the relative decision bound.
    q, eta, eps = F(1, 10**40), F(1, 4096), F(1, 512)
    good_positive = (1 - eta) * (1 - eps)
    good_false = (1 - eta) * eps * q / (1 - q)
    mistakes = q * (1 - good_positive) + (1 - q) * good_false
    assert mistakes <= (eta + 2 * eps) * q
    assert good_positive - good_false >= 1 - mistakes / q
    assert q * (1 - q) * (good_positive - good_false)**2 < q
    # Even a perfect predictor gives a false alarm for a naive finite TV
    # test if the alphabet grows much faster than the sample count.
    letters, samples = 10**7, 100
    assert (1 - F(1, letters))**samples >= 1 - F(samples, letters)
    # Gapped persistence, a positive continuum of rates down to zero,
    # and a separate static sign. Only the first squares exactly at 2T.
    for t in (1, 2, 4, 8, 16, 32):
        x = F(1, 2)**t
        y = F(1, (1 + t)**2)
        assert F(1, 2)**(2*t) == x*x
        assert F(1, (1 + 2*t)**2) > y*y
        assert all(u * (1 - u) > 0 for u in (x, y))
        assert [u - u*u for u in (1, 1, x, x)] == [0, 0, x*(1-x), x*(1-x)]


if __name__ == "__main__":
    print("Finite gauge surface TV", finite_gauge_square())
    print("Binary prediction mean TV", chain_pressure())
    phase_and_rate_controls()
    print("Rare label and spectral controls passed")
