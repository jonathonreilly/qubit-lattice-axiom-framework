"""Finite checks for entropy133.md. Python standard library, assertions on."""
from itertools import permutations, product
from math import acosh, cos, cosh, e, exp, fsum, log, log1p, pi, sin, sinh, sqrt


def entropy(probabilities):
    return fsum(-p * log(p) for p in probabilities if p > 0)


def close(x, y, tol=1e-11):
    assert abs(x - y) <= tol * max(1.0, abs(x), abs(y)), (x, y)


def spectral_and_masks():
    # The considered diagonal transfer has a coherent purification. Its physical
    # marginals, even after splitting a link, are diagonal in this basis.
    labels = list(product(range(5), repeat=3))
    energy = [(2*a + 3*b + 5*c + (a-b)**2 + (b-c)**2)/24 for a, b, c in labels]

    def heat(k):
        return log(fsum(exp(-k * x) for x in energy))

    total = 0
    strict = 0
    for n in (4, 6, 12, 14):
        g = heat(n)
        weights = [exp(-n * x - g) for x in energy]
        rows = []
        for row in labels:
            data = []
            for x in row:
                low, high = (x, 0) if x < 3 else (3, x - 2)
                data.extend((low // 2, low % 2, high))
            rows.append(data)
        cache = {}

        def marginal(keep):
            key = tuple(sorted(keep))
            if key not in cache:
                pmf = {}
                for row, p in zip(rows, weights):
                    outcome = tuple(row[k] for k in key)
                    pmf[outcome] = pmf.get(outcome, 0.0) + p
                cache[key] = entropy(pmf.values())
            return cache[key]

        def price(current, prior):
            rest = set(range(9)) - current - prior
            return (marginal(prior | current) - marginal(prior)
                    + marginal(rest | current) - marginal(rest))

        sn = entropy(weights)
        assert g <= 2 * g - heat(2 * n) <= sn + 1e-12
        assert sn <= (n/2) * heat(n-2) - (n/2 - 1) * g + 1e-12
        assert sn <= (n/2) * heat(n-2) + 1e-12
        for order in permutations(range(3)):
            prior = set()
            full, kept, budget = 0., 0., 0.
            for edge in order:
                i = 3 * edge
                current = {i, i + 1, i + 2}
                whole = price(current, prior)
                first = price({i}, prior)
                second = price({i + 1}, prior | {i})
                loss = price({i + 2}, prior | {i, i + 1})
                assert min(whole, first, second, loss) >= -1e-11
                assert max(first, second) <= 2 * log(2) + 1e-11
                close(whole, first + second + loss)
                tail = 2 * marginal({i + 2})
                assert loss <= tail + 1e-11
                strict += loss > 1e-8
                full += whole
                kept += first + second
                budget += tail
                prior |= current
                total += 1
            close(full, 2 * sn)
            assert sn - budget / 2 - 1e-11 <= kept / 2 <= sn + 1e-11
    assert strict > 0
    # TW132 section 4. The single signed Renyi price is negative.
    small = (0.25,) * 4
    large = (0.5,) + (0.125,) * 4
    close(entropy(large), entropy(small))
    ratio = fsum(p*p for p in large) / fsum(p*p for p in small)
    close(ratio, 1.25)
    assert (1 - ratio**2) / (1 + ratio**2) < 0
    print("Masks", total, "strict tail losses", strict, "signed purity ratio", ratio)


def sphere():
    # Zonal amplitudes on S^3. U_j(cos theta) is the normalized zonal harmonic.
    size = 96
    angles = [pi * k / (size + 1) for k in range(1, size + 1)]
    weights = [2.0 * sin(t)**2 / (size + 1) for t in angles]
    tested = 0
    for beta in (0.5, 1.5, 3.0):
        radii = (3 * beta, -2 * beta, beta)
        f = [fsum(exp(b * cos(t)) for b in radii) for t in angles]
        df = [fsum(b * exp(b * cos(t)) for b in radii) for t in angles]
        norm = fsum(w * u * u for w, u in zip(weights, f))
        energy = fsum(w * sin(t)**2 * u * u
                      for w, t, u in zip(weights, angles, df)) / norm
        assert energy <= 4.5 * beta
        powers = []
        for j in range(48):
            coefficient = fsum(w * u * sin((j + 1) * t) / sin(t)
                               for w, t, u in zip(weights, angles, f))
            powers.append(coefficient**2 / norm)
        close(fsum(powers), 1)
        close(fsum(j * (j + 2) * p for j, p in enumerate(powers)), energy)
        for k in range(1, 44):
            bound = exp(6 * beta + 2 * k * log(3 * e * beta / k))
            if 1e-18 < bound < 1:
                assert fsum(powers[k:]) <= bound
                tested += 1
    assert tested > 0
    print("Spherical energy checks", 3, "nontrivial Taylor upper checks", tested)


def controls():
    def binary(time):
        a = log1p(exp(-time))
        return a, a + time / (1 + exp(time))

    for t in (8, 16, 32):
        a, s = binary(t)
        assert 0.99 < a * exp(t) < 1.01
        assert 0.99 < s * exp(t) / (1 + t) < 1.01

    def massless(t):
        answer = [0., 0.]
        for i in range(512):
            r = (i + 0.5) / 512
            for j, value in enumerate(binary(t * r)):
                answer[j] += 3 * r * r * value / 512
        return answer

    ratios = [a / b for a, b in zip(massless(32), massless(64))]
    assert all(abs(x - 8) < 0.01 for x in ratios)
    print("Binary massless ratios", *(round(x, 6) for x in ratios))

    # Diagnostic only. Midpoint integration on a bounded rescaled octant.
    mass = 0.8

    def scaled(n):
        count = 20
        step = 8.0 / count * sqrt(sinh(mass) / n)
        terms = [1 - cos((j + 0.5) * step) for j in range(count)]

        def value(triple):
            energy = acosh(cosh(mass) + sum(triple))
            return -log1p(-exp(-n * energy)) * exp(n * mass)

        return fsum(map(value, product(terms, repeat=3))) * (step / pi)**3

    ratios = []
    for n in (64, 256):
        factor = (pi * n / sinh(mass))**1.5
        ratios.append(scaled(2 * n) / scaled(n)**2 / factor)
    assert abs(ratios[1] - 1) < abs(ratios[0] - 1) < 0.2
    print("Massive scalar doubling divided by predicted asymptotic",
          *(round(x, 6) for x in ratios))


if __name__ == "__main__":
    assert __debug__
    spectral_and_masks()
    sphere()
    controls()
