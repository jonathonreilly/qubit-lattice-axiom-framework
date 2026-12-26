"""Exact checks of the neutral path algebra in FINISH row 1902.

Enumerate the signed paths at each digit. Compare their composite row trace
with the straight term and (4) in library/gap-weak-ladder-astra62.md. Rational
values of the Laurent variables test the identity before momentum integration.
The hand proof supplies all signs on the physical torus and the bulk bound.
For a replay, acquire the lab numeric lock from the checkout root and run
this script under the lane's ym4d-weak-charged/guard.py with Python 3.
"""

from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations, product
from math import factorial, prod


AXES = range(4)
IDENTITY = [[F(i == j) for j in AXES] for i in AXES]


def segment(z, length):
    return sum(z**j for j in range(length))


def window(z, length):
    radius = length // 2
    return prod(segment(a, length) / (length * a**radius) for a in z)


def times(left, right):
    return [[sum(left[i][j] * right[j][k] for j in AXES)
             for k in AXES] for i in AXES]


@lru_cache(maxsize=16)
def ternary(z):
    """Return the ordinary rows and the actual offset-weighted path pieces."""
    ordinary_leg = [F(0) for _ in AXES]
    weighted_leg = [[F(0) for _ in AXES] for _ in AXES]
    ordinary_offset = F(0)
    weighted_offset = [F(0) for _ in AXES]
    for offset in product((-1, 0, 1), repeat=4):
        used = [i for i in AXES if offset[i]]
        weight = F(1, 81 * factorial(len(used)))
        centre = [F(t * t) - F(2, 3) for t in offset]
        for order in permutations(used):
            phase = F(1)
            for i in order:
                if offset[i] > 0:
                    signed = phase
                    phase *= z[i]
                else:
                    phase /= z[i]
                    signed = -phase
                ordinary_leg[i] += weight * signed
                for nu in AXES:
                    weighted_leg[nu][i] += weight * signed * centre[nu]
            ordinary_offset += weight * phase
            for nu in AXES:
                weighted_offset[nu] += weight * phase * centre[nu]

    rows = [[(1 - z[mu]**3) * ordinary_leg[i]
             + (i == mu) * segment(z[mu], 3) * ordinary_offset
             for i in AXES] for mu in AXES]
    return rows, weighted_leg, weighted_offset


def check_digit(z, n, h):
    size = 3 * n * h
    middle = tuple(a**n for a in z)
    outer = tuple(a**(3 * n) for a in z)
    g = [a**size - 1 for a in z]
    g_star = [a**-size - 1 for a in z]
    diagonal = (3, 5, 7, 11)
    total = sum(g[i] * g_star[i] / diagonal[i] for i in AXES)
    v = [g[i] * g_star[i] / (diagonal[i] * total) for i in AXES]
    w_matrix = [[F(i == j, diagonal[i])
                 - g[i] * g_star[j] / (diagonal[i] * diagonal[j] * total)
                 for j in AXES] for i in AXES]
    lift = [[window(z, size) * segment(1 / z[i], size) * w_matrix[i][j]
             for j in AXES] for i in AXES]

    # Keep both endpoint transports in the ordinary intermediate blocks.
    pre = IDENTITY if n == 1 else ternary(z)[0]
    post = IDENTITY if h == 1 else ternary(outer)[0]
    pullback = times(times(pre, lift), post)
    _, leg, offset = ternary(middle)
    direct = F(0)
    for mu, nu in permutations(AXES, 2):
        direct += (1 - middle[mu]**3) * sum(
            leg[nu][i] * pullback[i][mu] for i in AXES)
        direct += offset[nu] * segment(middle[mu], 3) * pullback[mu][mu]

    x = [(a - 1) * (1 / a - 1) for a in middle]
    w = [1 - a / 3 for a in x]
    straight = F(0)
    internal = F(0)
    for mu, nu in permutations(AXES, 2):
        other_windows = prod(w[j]**2 for j in AXES if j != nu)
        norm = segment(z[mu], size) * segment(1 / z[mu], size)
        straight += ((1 - v[mu]) / diagonal[mu] * norm * other_windows
                     * w[nu] * (w[nu] - 1) / 3)
        a, b = (x[j] for j in AXES if j not in (mu, nu))
        order_integral = 1 - (a + b) / 6 + a * b / 27
        inner_norm = segment(z[nu], n) * segment(1 / z[nu], n)
        internal -= (total / 9 * prod(w) * v[mu] * v[nu]
                     * inner_norm * order_integral)

    squared_windows = window(z, n)**2 * window(outer, h)**2
    assert direct == squared_windows * (straight + internal), (n, h)
    print(f"N={size}, n={n}, h={h}: enumerated and reduced traces agree")


def main():
    # Formal adjunction takes each Laurent variable to its reciprocal.
    # Unequal variables exercise the component-dependent inner segment norm.
    for z in ((F(2), F(3, 2), F(4, 3), F(5, 4)),
              (F(-1), F(2), F(-3, 2), F(1))):
        for n, h in ((1, 1), (1, 3), (3, 1)):
            check_digit(z, n, h)

    heat_factor = F(3, 2)**2 * F(19, 12)
    entry_loss = F(2, 9) * (F(3, 32) + heat_factor / 27)
    digit_loss = F(2, 9) * (F(1, 8) + heat_factor / 27)
    tau = F(20, 81**2)
    low, high = tau - F(82, 81) * digit_loss, tau + entry_loss
    assert (low, high) == (F(-5748, 104976), F(5585, 104976))
    assert -F(1, 18) < low <= high < F(1, 18)
    print(f"neutral bracket: [{low}, {high}]")


if __name__ == "__main__":
    main()
