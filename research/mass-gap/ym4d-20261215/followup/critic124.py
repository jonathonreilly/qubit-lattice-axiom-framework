"""CR124 finite controls. Python 3 standard library only."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import exp, expm1, fsum, isclose, log, prod, sqrt


def verify_close(a, b, tol=1e-11):
    assert isclose(a, b, rel_tol=tol, abs_tol=tol), (a, b)


def spectral_interval(matrix):
    # Positive symmetric kernel. Bound its Perron eigenvalue by row ratios.
    x = [1.0] * len(matrix)
    for _ in range(10000):
        y = [fsum(a * b for a, b in zip(row, x)) for row in matrix]
        ratios = [a / b for a, b in zip(y, x)]
        if max(ratios) - min(ratios) < 1e-12:
            return min(ratios), max(ratios)
        x = [a / max(y) for a in y]
    raise ArithmeticError("Perron bracket did not close")


def enumerate_circle():
    # Nonuniform stationary mass, two different excited levels.
    pi = [F(1, 6), F(1, 3), F(1, 2)]
    states = range(len(pi))
    c, e = F(4, 5), F(1, 3)

    def transfer(t, x, y):
        same = (x == 2) == (y == 2)
        return ((1 - c**t) * pi[y] + (c**t - e**t) * 2 * same * pi[y]
                + e**t * (x == y))

    def heat(t):
        return 1 + c**t + e**t

    step = [[transfer(1, x, y) for y in states] for x in states]
    r, h = 2, 2
    period = 2 * (r + h)
    masses, mid = defaultdict(F), defaultdict(F)
    distance = 0.0
    for path in product(states, repeat=period):
        weight = prod(step[x][y] for x, y in zip(path, path[1:] + path[:1]))
        masses[(path[0], path[h]), (path[h+r], path[2*h+r])] += weight
        mid[path[1], path[5]] += weight
        ref = (pi[path[0]] * step[path[0]][path[1]] * step[path[1]][path[2]]
               * pi[path[4]] * step[path[4]][path[5]] * step[path[5]][path[6]])
        w = transfer(4, path[1], path[5]) / pi[path[5]]
        if path[3] == path[7] == 0:  # Sum out the two gaps before taking roots.
            reduced = (ref * transfer(r, path[2], path[4]) / pi[path[4]]
                       * transfer(r, path[6], path[0]) / pi[path[0]])
            distance += (sqrt(reduced) - sqrt(ref)*float(w))**2
    total = sum(masses.values())
    assert total == heat(period)
    assert 0 < distance <= 2*(heat(2*r)-total)
    rows = [[sqrt(mid[x, y] / total) for y in states] for x in states]
    verify_close(spectral_interval(rows)[0], 1 / sqrt(total))
    slabs = list(product(states, repeat=2))
    full = [[sqrt(masses[i, j] / total) for j in slabs] for i in slabs]
    moments = [F(0)] * 6
    affinity = 0.0
    wrong = 0
    for (i, j), weight in masses.items():
        x, xx = i
        yy, y = j
        ref = pi[x] * transfer(h, x, xx) * pi[yy] * transfer(h, yy, y)
        u = transfer(r, x, y) / pi[y]
        v = transfer(r, xx, yy) / pi[yy]
        assert weight == ref * u * v
        # A single gap used twice must fail for nonzero slab width.
        wrong += int(weight != ref * u * u)
        for k, z in enumerate([1, u, v, u*u, v*v, u*v]):
            moments[k] += ref * z
        affinity += sqrt(ref * weight / total)
    assert moments == [1, 1, 1, heat(2*r), heat(2*r), total]
    assert wrong
    lo, hi = spectral_interval(full)
    assert (1 - sqrt((heat(2*r) - total) / 2)) / sqrt(total) <= affinity
    assert affinity <= hi and lo <= 1 / sqrt(total)
    # At this exact period the full slabs beat the dependence of single rows.
    assert hi < 1 / sqrt(total) - 1e-5
    print(f"circle Z={float(total):.9f} affinity={affinity:.9f} "
          f"norm={lo:.9f} row={1/sqrt(total):.9f} wrong closures={wrong}")


def reset(m, slow, prob):
    # No division by a tiny eigenvalue gap. Sum the four endpoints directly.
    S = m**11
    L = 2 * int(m * log(S))
    h = 2 * int(m**0.25)
    shift = int(sqrt(m * (h + 1))) + 1
    r = L // 2 + shift - h
    new = L + 2 * shift
    rate = S**-2 if slow else 1.0
    pi = [prob, 1 - prob]

    def step(t, i, j):
        x = rate * t / m
        return exp(-x) * (i == j) - expm1(-x) * pi[j]

    def heat(t):
        return 1 + exp(-rate * t / m)

    terms = []
    for x, xx, yy, y in product(range(2), repeat=4):
        stationary = pi[x] * step(h, x, xx) * pi[yy] * step(h, yy, y)
        thermal = (step(h, x, xx) * step(r, xx, yy) * step(h, yy, y)
                   * step(r, y, x) / heat(new))
        terms.append(sqrt(stationary * thermal))
    affinity = fsum(terms)
    defect = heat(2*r) - heat(new)
    assert defect <= (heat(L) - 1) * h / (shift - h) + 1e-14
    assert (1 - sqrt(defect / 2)) <= affinity * sqrt(heat(new)) + 1e-13
    assert affinity * sqrt(heat(new)) <= 1 + 1e-13
    return affinity


def shannon_product(N):
    # Sum the four antipodal outcomes. Work per copy, without enumerating 2^N.
    x = 1 / (2 * N)
    pi = [N**-3, 1-N**-3]
    def half(i, j):
        return sqrt(x) * (i == j) + (1 - sqrt(x))*pi[j]
    law = [[half(i, j)*half(j, i)/(1+x) for j in range(2)] for i in range(2)]
    marginal = [fsum(row) for row in law]
    verify_close(fsum(marginal), 1)
    info = N * fsum(law[i][j] * log(law[i][j]/(marginal[i]*marginal[j]))
                    for i, j in product(range(2), repeat=2))
    affinity = fsum(sqrt(law[i][j]*pi[i]*pi[j])
                    for i, j in product(range(2), repeat=2))
    from math import log1p
    verify_close(-2*N*log(affinity), N*log1p(x), 1e-8)
    assert N*log1p(x) < log(2) < info
    return info


if __name__ == "__main__":
    enumerate_circle()
    for p in (0.5, 1e-28):
        slow = reset(256, True, p)
        fast = reset(256, False, p)
        assert slow < 0.71 < 0.99 < fast
        print(f"p={p:g} slow={slow:.9f} massive={fast:.9f}")
    sequence = [shannon_product(2**k) for k in (8, 14, 20)]
    assert sequence[0] < sequence[1] < sequence[2]
    print("Shannon nats", *(f"{x:.6f}" for x in sequence))
