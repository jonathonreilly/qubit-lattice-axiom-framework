"""Deterministic finite algebra and geometry checks for NS110, standard library."""
from cmath import exp
from itertools import product
from math import cos, pi, sqrt, log, exp as real_exp
from random import Random

rng = Random(110)
tol = 2e-10


def norm(v):
    return sqrt(sum(abs(a) ** 2 for a in v) / len(v))


def orbit_checks():
    s = 8
    sites = list(product(range(s), repeat=3))
    qlist = list(product((-1, 0, 1), repeat=3))
    weights = [2.0 ** (-sum(k != 0 for k in q)) for q in qlist]
    chars = [[exp(-2j * pi * sum(a * b for a, b in zip(q, y)) / s)
              for y in sites] for q in qlist]
    n = len(sites)
    assert sum(weights) == 8
    circle = [1 + cos(2 * pi * t / s) for t in range(s)]

    def vec(x):
        length = norm(x)
        if length == 0:
            return [0j] * len(qlist)
        return [sum(c * a * a for c, a in zip(row, x)) / (n * length)
                for row in chars]

    def kernel(y, z):
        return (circle[(y[0] - z[0]) % s] * circle[(y[1] - z[1]) % s]
                * circle[(y[2] - z[2]) % s])

    def at(y):
        return [sqrt(n) if z == y else 0 for z in sites]

    cases = [([0] * n, [1] * n), ([1] * n, [1] * n),
             (at((0, 0, 0)), at((s // 2, 2, 1))),
             (at((1, 3, 4)), at((1, 3, 4)))]
    for _ in range(12):
        x = [rng.random() ** 6 for _ in sites]
        y = [rng.random() ** 6 for _ in sites]
        cases.append((x, y))
    totals = []
    for x, y in cases:
        a, b = vec(x), vec(y)
        delta = norm([l - r for l, r in zip(x, y)])
        for q, l, r in zip(qlist, a, b):
            assert abs(l - r) <= (1 + int(any(q))) * delta + tol
        t = sum(w * l.conjugate() * r for w, l, r in zip(weights, a, b))
        direct = 0
        if norm(x) * norm(y):
            direct = sum(l * l * r * r * kernel(i, j)
                         for i, l in zip(sites, x) if l
                         for j, r in zip(sites, y) if r)
            direct /= n ** 2 * norm(x) * norm(y)
        assert abs(t - direct) < tol and t.real >= -tol
        totals.append(t.real)
    assert max(abs(l - r) for l, r in zip(totals[:4], (0, 1, 0, 8))) < tol
    print("orbit pairs:", len(cases), "character tests:", len(qlist) * len(cases))
    print("zero, uniform, opposite and identical pinned totals:", (0, 1, 0, 8))


def grid_checks():
    count = 0
    # Every arc has a grid interval even on sides with a nonempty remainder.
    for s in range(8, 158, 2):
        for length in range(4, s // 2 + 1):
            r = 1 << ((length // 4).bit_length() - 1)
            assert 4 * r <= length < 8 * r
            for start in range(s):
                assert any((a - start) % s + r <= length
                           for a in range(0, s - r + 1, r))
                count += 1
    assert count > 0
    for s in (128, 518, 1024, 10000, 2**27 + 2):
        for w in (2, 8, 32, 64):
            vals = [2**j for j in range(s.bit_length()) if 4 * w <= 2**j <= s]
            price = sum((r / s) ** 2 * (s / r) * (w / r) ** (2 / 3) for r in vals)
            assert price ** 3 <= (w / s) ** 2 / (1 - 2**(-1/3)) ** 3 + 1e-27
    print("cyclic grid containments:", count, "dyadic price tests:", 20)


def loss_checks():
    # Synthetic momentum data obey the positive-root weight restriction.
    for _ in range(2000):
        number = rng.randrange(2, 50)
        prob = [1] + [rng.random() ** 5 for _ in range(number - 1)]
        prob = [p / sum(prob) for p in prob]
        g = [rng.random() ** 3 for _ in prob]
        z = rng.random()
        eta = prob[0] * (1 - z) * g[0] + sum(p * h for p, h in zip(prob[1:], g[1:]))
        bound = eta + sum(max(0, eta - h) for h in g[1:])
        assert g[0] * (1 - z) <= bound + tol
        assert prob[0] >= 0.5 / (1 + sum(h < 2 * eta for h in g[1:])) - tol
    # A low loss outside the tested orbits invalidates the all-sector ratio.
    eta = 0.0001
    gamma = 1 - 2 * eta / (8 * eta) - 7 * (4 * eta / (112 * eta))
    assert abs(gamma - 0.5) < tol and 2 * eta / (eta / 100) > 1
    for p in (0.01, 0.1, 0.25, 0.49):
        d = -log(1 - p)
        assert abs(1 - 2 * (1 - real_exp(-d)) / (2 * p)) < tol
    print("synthetic loss comparisons:", 2000, "hidden-orbit margin:", round(gamma, 5))
    print("pinned scalar threshold equalities:", 4)


if __name__ == "__main__":
    orbit_checks()
    grid_checks()
    loss_checks()
    print("Finite checks passed. No physical Wilson bounds inferred.")
