"""Small exact-law controls for the two pressure tests in CR201."""
from itertools import product
from math import cos, exp, log, pi, sin, sqrt


def radius(a, b, c, d):
    return (a + d + sqrt((a - d) ** 2 + 4 * b * c)) / 2


def control(n, q, p, t):
    # Stationary reversible resampling chain with second eigenvalue q.
    prob = [1 - p, p]
    h = [-sqrt(p / (1 - p)), sqrt((1 - p) / p)]
    K = [[q * (i == j) + (1 - q) * prob[j] for j in range(2)]
         for i in range(2)]

    def pressure_factor(u):
        f = [1 + 2 * t * u * s + (t * s) ** 2 for s in h]
        return radius(*(K[i][j] * f[j] for i in range(2) for j in range(2)))

    top = max(pressure_factor(-1), pressure_factor(1))
    # The angular constant term through degree n is exact at n+1 roots.
    circle = []
    for a in range(n + 1):
        u = cos(2 * pi * a / (n + 1))
        total = 0.0
        for word in product((0, 1), repeat=n):
            prob_word = prob[word[0]]
            for i, j in zip(word, word[1:]):
                prob_word *= K[i][j]
            for j in word:
                prob_word *= 1 + 2 * t * u * h[j] + t * t * h[j] ** 2
            total += prob_word
        assert total <= pressure_factor(u) ** n * (1 + 1e-10)
        assert pressure_factor(u) <= top * (1 + 1e-10)
        circle.append(total)
    var = n + 2 * sum((n - ell) * q ** ell for ell in range(1, n))
    assert 1 + t * t * var <= sum(circle) / len(circle) + 1e-10
    if q == 0:
        assert abs(top - 1 - t * t) < 1e-12


def gaussian(M, mu, threshold):
    # Exact infinite-lattice dispersion at fixed rescaled momentum.
    p = (0.15 / M, 0.2 / M, 0.25 / M)
    a = (mu / M) ** 2 + 4 * sum(sin(x / 2) ** 2 for x in p)
    two_sinh = sqrt(a * (4 + a))
    energy = M * log(1 + a / 2 + two_sinh / 2)
    weight = 1 / (M * two_sinh) if energy <= threshold else 0.0
    return energy, weight


if __name__ == '__main__':
    for q in (0, 0.45, 0.98):
        for p in (0.5, 0.01, 1e-6):
            for t in (0.012, 0.13):
                control(7, q, p, t)
    # Negative q breaks reflection positivity about bonds
    # for the site convention. For single-site Markov weights the
    # relevant failure here is doubling at a bond.
    K = -0.5
    p = 0.5
    tilt = 0.1
    high = (1 + tilt) ** 2
    low = (1 - tilt) ** 2
    op = radius((1 + K) * high / 2, (1 - K) * low / 2,
                (1 - K) * high / 2, (1 + K) * low / 2)
    assert op < 1 + tilt ** 2
    for M in (16, 64, 256, 1024):
        assert gaussian(M, 1, 0.5)[1] == 0
        assert gaussian(M, 1, 1.3)[1] > 0.4
        assert gaussian(M, 1 / sqrt(M), 0.5)[1] > 1.1
        t = M ** (-2.5)
        # Both a massive noisy scalar and a static sign reach threshold.
        assert abs(M ** 4 * t ** 2 * (1 + M) - (1 + 1 / M)) < 1e-12
        assert abs(M ** 4 * 2 * M ** (-1.5) * t - 2) < 1e-12
    print("CR201 finite checks passed")
