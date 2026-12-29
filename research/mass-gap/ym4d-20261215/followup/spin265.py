"""Exact algebraic controls for SP265. No sampled Wilson fields."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial


def character_coefficients(n):
    # F(theta) = cos(theta/2)^(2n) in Laurent coordinates.
    def coeff(k):
        return Q(comb(2 * n, k + n), 4**n) if abs(k) <= n else Q(0)

    weights = {d: d * (coeff(d - 1) - coeff(d + 1)) for d in range(1, n + 2)}
    assert sum(weights.values()) == 1
    assert min(weights.values()) > 0
    # Reconstruct Laurent coefficients via the SU(2) weight strings.
    reconstructed = Counter()
    for d, p in weights.items():
        for j in range(1 - d, d, 2):
            reconstructed[j] += p / d
    assert all(reconstructed[j] == coeff(j) for j in range(-n - 1, n + 2))
    # Direct expansion of cos(theta/2)^(2n) gives F''(0) = -n/2.
    assert sum(p * (d*d - 1) for d, p in weights.items()) == Q(3*n, 2)
    if n:
        assert sum(p / d for d, p in weights.items()) != 1  # omit irrep factor


def gaussian_series():
    # Normalized radial 3D Gaussian against sinc by integration by parts.
    # Compare with Taylor coefficients from the Cartesian Fourier transform.
    for a in (Q(1), Q(11, 8), Q(3)):
        even_moment = Q(1)
        for k in range(17):
            coefficient = (-1)**k * even_moment / factorial(2*k+1)
            assert coefficient == (-Q(1)/(2*a))**k / factorial(k)
            if k:
                assert coefficient != (-1)**k * even_moment / factorial(2*k)
            even_moment *= (2*k+3) / a


def projected_purities():
    # Rank-one coherent register with a separate mixed bit.
    amplitude = (Q(1, 3), Q(2, 3), Q(2, 3))
    bit = (Q(4, 7), Q(3, 7))
    states = tuple(product(range(3), range(2)))

    def entry(first, second):
        i, a = first
        j, b = second
        return amplitude[i] * amplitude[j] * bit[a] if a == b else Q(0)

    purity = sum(entry(i, j)**2 for i in states for j in states)
    assert purity == sum(x*x for x in bit)
    for size in (1, 2, 3):
        for subset in combinations(range(3), size):
            keep = [i for i in states if i[0] in subset]
            mass = sum(entry(i, i) for i in keep)
            coherent = sum(entry(i, j)**2 for i in keep for j in keep) / mass**2
            mixed = sum(entry(i, j)**2 for i in keep for j in keep if i[0] == j[0]) / mass**2
            assert coherent == purity
            assert mixed == purity * sum(amplitude[i]**4 for i in subset) / mass**2
            assert (mixed < coherent) == (size > 1)
            if size < 3:
                assert mass * coherent != purity  # omit a normalization
    # Correlated selection on the bit leaves a pure, unrepresentative subensemble.
    chosen = [i for i in states if i[1] == 0]
    selected = sum(entry(i, j)**2 for i in chosen for j in chosen)
    assert selected / sum(entry(i, i) for i in chosen)**2 == 1 > purity


def code_test(t, q):
    # Trace out the complement by direct enumeration of pairs of basis words.
    n = 2*t + 1
    words = {
        a: [tuple((a + sum(c * x**j for j, c in enumerate(coeffs, 1))) % q
                  for x in range(1, n+1))
            for coeffs in product(range(q), repeat=t)]
        for a in (0, 1)
    }

    def reduction(a, b, sites):
        rest = [i for i in range(n) if i not in sites]
        return Counter((tuple(x[i] for i in sites), tuple(y[i] for i in sites))
                       for x in words[a] for y in words[b] if all(x[i] == y[i] for i in rest))

    for size in range(t+1):
        target = Counter({(v, v): q**(t-size) for v in product(range(q), repeat=size)})
        for sites in combinations(range(n), size):
            for a, b in product((0, 1), repeat=2):
                assert reduction(a, b, sites) == (target if a == b else Counter())
    over = tuple(range(t+1))
    assert reduction(0, 0, over) != reduction(1, 1, over)
    assert reduction(0, 1, over)
    for lam in (Q(0), Q(1, 2), Q(99, 100)):
        # Evaluate powers by repeated matrix multiplication on the two labels.
        matrix = [[(1 + (-1)**(i+j) * lam) / 2 for j in range(2)] for i in range(2)]
        power = [[int(i == j) for j in range(2)] for i in range(2)]
        for lag in range(1, 8):
            power = [[sum(power[i][k] * matrix[k][j] for k in range(2))
                      for j in range(2)] for i in range(2)]
            trace = sum(power[i][i] for i in range(2))
            purity = sum(x*x for row in power for x in row) / trace**2
            assert purity == (1 + lam**(2*lag)) / (1 + lam**lag)**2
            assert (purity == 1) == (lam == 0)


if __name__ == "__main__":
    for exponent in range(33):
        character_coefficients(exponent)
    gaussian_series()
    projected_purities()
    code_test(1, 5)
    code_test(2, 7)
    print("SP265 exact controls: character, Casimir, radial series, selection, code erasures")
