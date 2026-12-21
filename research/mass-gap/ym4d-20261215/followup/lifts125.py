"""Finite diagnostics for TL125. Standard library only. No Wilson estimates."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import exp, floor, isclose, log, log1p, pi, sqrt


def entropy(counts):
    n = sum(counts.values())
    return sum((k / n) * log(n / k) for k in counts.values())


def marginal(law, indices):
    out = Counter()
    for x, k in law.items():
        out[tuple(x[i] for i in indices)] += k
    return out


def exchange():
    # A common fair sign and independent fair signs at each coordinate level.
    # Each pair of distinct bits is independent. A rectangle satisfies a parity.
    sites = tuple(product(range(3), repeat=3))
    law = Counter()
    for b in product((-1, 1), repeat=10):
        law[tuple(b[0] * b[1+y] * b[4+z] * b[7+t] for y, z, t in sites)] += 1
    for i in range(len(sites)):
        for j in range(i):
            assert len(set(marginal(law, (j, i)).values())) == 1
            assert len(marginal(law, (j, i))) == 4

    one, p, u = (0,), (0, 1, 2), (0, 2)
    states = [(u, u, one), (u, u, p), (one, u, p), (p, u, p),
              (p, one, p), (p, p, p), (p, p, one)]

    def table(state):
        return marginal(law, tuple(sites.index(x) for x in product(*state)))

    def h(state):
        return entropy(table(state)) / len(tuple(product(*state)))

    costs = []
    for old, new in zip(states, states[1:]):
        axis, = (i for i in range(3) if old[i] != new[i])
        if new[axis] == one:
            assert h(old) <= h(new) + 1e-12
            continue
        n = len(tuple(product(*old)))
        first = entropy(table(old))
        mi = []
        for j in (1, 2):
            prev = list(old)
            prev[axis] = p[:j]
            more = list(old)
            more[axis] = p[:j + 1]
            mi.append(first + entropy(table(prev)) - entropy(table(more)))
        actual = h(old) - h(new)
        assert isclose(actual, sum(mi) / (n * len(p)))
        costs.append(max(mi) / n)
        assert 0 < actual <= costs[-1]
    gap = h(states[0]) - h(states[-1])
    assert 0 < gap <= sum(costs)  # Pairwise information alone would give zero.
    assert isclose(gap, (3/4 - 5/9) * log(2))
    tab = table(states[-1])
    total = sum(tab.values())
    n = len(next(iter(tab)))
    mean_sq = Q(0)
    for i in range(n):
        mass, bias = Counter(), Counter()
        for x, k in tab.items():
            mass[x[:i]] += k
            bias[x[:i]] += x[i] * k
        mean_sq += sum(Q(bias[t] ** 2, k * total * n) for t, k in mass.items())
    deficit = log(2) - h(states[-1])
    assert float(mean_sq) / 2 <= deficit <= float(mean_sq)
    assert mean_sq == Q(4, 9)
    return gap


def projection():
    # Centered normalized rare indicator. Conditional second moment computed
    # without square roots, once visible and once independent of the past.
    a = Q(1, 2**25)
    joint = {(i, j): (a if i else 1-a) * Q(1, 2)
             for i, j in product((0, 1), repeat=2)}

    def weight(coord):
        out = Q(0)
        for label in (0, 1):
            mass = sum(w for z, w in joint.items() if z[coord] == label)
            col = sum(w * (z[0]-a) for z, w in joint.items() if z[coord] == label)
            out += col**2 / mass
        return out / (a*(1-a))

    assert (weight(0), weight(1)) == (1, 0)
    for j in (1, 7, 21):
        r = Q(9, 10)
        assert weight(0) * r**(2*j) > 0 == weight(1) * r**(2*j)


def prices():
    stop = 1 - Q(1, 22)
    side = 1 + Q(1, 11)
    assert 3 - side == Q(21, 11)
    assert 2 + 2*Q(1, 3) - 2*stop == Q(25, 33) < side
    assert 1 < 1+Q(1, 22) < side < 2
    assert 3 - side - 2*stop == 0
    for m in (2**6, 2**12, 2**24):
        S = m**11
        L = log(S)
        U = S / sqrt(m * L**2)
        p = L / 2
        massive = rare = mid = power = 0.0
        while p < U:
            f = (p / U)**2
            power += f
            massive += f * S**3 * log1p(exp(-2*p))
            rare += f * S**(1+1/22) * log1p(exp(-2*p/S**2))
            mid += f * S**2 * log1p(exp(-2*p/S**(1/3)))
            p *= 2
        assert 0.25 <= power <= 4/3 + 1e-12
        assert massive < 2 * m * S * L**4 / S
        assert rare < 2 * S**(1+1/22)
        assert mid < 3 * S**(25/33) * L**2
        # Cube with the actual 2 pi momentum spacing, excluding the origin.
        r = floor(S / (12*L))
        assert r > 1 and L * sqrt(3) * 2*pi * r / S < 1
        assert (2*r+1)**3-1 >= (S/(12*L))**3


if __name__ == "__main__":
    print("TL125 entropy change in nats", round(exchange(), 10))
    projection()
    prices()
    print("Common projections, dyadic costs, massive and massless controls pass")
