"""NS110a. Finite checks of marginal entropy, scalar comparison and seams."""
from itertools import product
from math import exp, log, sqrt, floor, ceil
from random import Random

rng = Random(110)
tol = 2e-11


def normalize(w):
    z = sum(w)
    return [v / z for v in w]


def kl(p, q):
    return sum(a * log(a / b) for a, b in zip(p, q) if a)


def marginal_tests():
    # The eight coordinates form a (Z/2)^3 orbit. Use its reflections
    # both on a nonsymmetric candidate and on a Gibbs tilt at fixed mean.
    points = list(product((0, 1), repeat=8))
    index = {x: n for n, x in enumerate(points)}
    avg = [sum(x) / 8 for x in points]
    orbit = [[index[tuple(x[i ^ t] for i in range(8))] for t in range(8)]
             for x in points]
    for _ in range(24):
        b = rng.uniform(-1, 1)
        j = rng.uniform(0.06, 0.4)
        ref = normalize([exp(b * sum(x) +
                             j * sum(x[i] * x[i ^ bit] for i in range(8)
                                     for bit in (1, 2, 4))) for x in points])
        candidate = normalize([rng.random()**3 for _ in points])
        sym = [sum(candidate[t] for t in row) / 8 for row in orbit]
        mean = sum(a * p for a, p in zip(avg, candidate))
        for i in range(8):
            assert abs(sum(x[i] * p for x, p in zip(points, sym)) - mean) < tol
        assert kl(sym, ref) <= kl(candidate, ref) + tol
        # Solve the scalar dual for the same averaged marginal.
        lo, hi = -200.0, 200.0
        for _ in range(70):
            h = (lo + hi) / 2
            weights = [p * exp(h * v) for p, v in zip(ref, avg)]
            tilt = normalize(weights)
            if sum(a * p for a, p in zip(avg, tilt)) < mean:
                lo = h
            else:
                hi = h
        dual = h * mean - log(sum(weights))
        assert abs(dual - kl(tilt, ref)) < tol
        assert dual <= kl(sym, ref) + tol
        for i in range(8):
            assert abs(sum(x[i] * p for x, p in zip(points, tilt)) - mean) < tol
        # A product of eight target marginals need not minimize entropy.
        independent = [mean ** sum(x) * (1 - mean) ** (8 - sum(x)) for x in points]
        assert kl(independent, ref) > dual + 1e-6
    print("Eight-marginal symmetry and dual checks:", 24, "laws on", len(points), "states")


def seams():
    # In one coordinate, two opposite cuts can hit at most one cube.
    # Test all triples of possible hit masks for three independent shifts.
    counts = 0
    triples = 0
    sizes = list(range(64, 770, 2)) + [1024, 1986, 4096, 4098]
    for s in sizes:
        half = s // 2
        intervals = [(floor(k * s / 7 - s / 80), ceil(k * s / 7 + s / 80))
                     for k in range(7)]
        masks = set()
        for shift in range(half):
            hit = [k for k, (l, r) in enumerate(intervals)
                   if (shift - l) % half <= r - l]
            assert len(hit) <= 1
            masks.add(sum(1 << k for k in hit))
            counts += 1
        for a, b, c in product(masks, repeat=3):
            assert 7 - (a | b | c).bit_count() >= 4
            triples += 1
    print("Seam grids:", len(sizes), "sides,", counts, "axis placements,", triples, "mask triples")


def scalar_checks():
    for _ in range(1500):
        n = rng.randrange(2, 36)
        stat = normalize([rng.random() for _ in range(n)])
        p = normalize([rng.random()**2 for _ in range(n)])
        q = normalize([rng.random()**2 for _ in range(n)])
        g = rng.random()
        # Kernel (1-g)I+g Pi_stat, scalar loss g.
        def loss(mu):
            return g * (1 - sum(sqrt(a * b) for a, b in zip(stat, mu))**2)
        eta = max(loss(p), loss(q))
        aff = sum(sqrt(a * b) for a, b in zip(p, q))
        assert aff + tol >= 1 - 2 * eta / g
        miss = sum(a for a, b in zip(p, q) if a < b)
        false = sum(b for a, b in zip(p, q) if a >= b)
        assert aff <= sqrt(miss) + sqrt(false) + tol
    for q in (0.00001, 0.01, 0.1, 0.25, 0.49):
        d = -log(1 - q)
        assert abs(1 - 2 * (1 - exp(-d)) / (2 * q)) < tol
    print("Scalar affinity tests:", 1500, "pinned threshold equalities:", 5)


if __name__ == "__main__":
    marginal_tests()
    seams()
    scalar_checks()
    print("Finite comparisons passed. No Wilson sector estimate inferred.")
