"""BR65. Exact finite bridge and same-pin controls, no Wilson extrapolation."""

from fractions import Fraction
from itertools import product
import resource

states = range(3)
kernel = ((5, 2, 1), (2, 6, 2), (1, 2, 4))
value = (-3, 2, 4)
length = 8
powers = [[[int(i == j) for j in states] for i in states]]
for _ in range(length):
    powers.append([[sum(powers[-1][i][k] * kernel[k][j] for k in states)
                    for j in states] for i in states])


def mean(x, z, steps):
    return Fraction(sum(kernel[x][y] * value[y] * powers[steps-1][y][z]
                        for y in states), powers[steps][x][z])


def main():
    stats = {}
    # Pin at 0 and 8, short segment 3,4,5,6.
    for path in product(states, repeat=length):
        weight = 1
        for i, x in enumerate(path):
            weight *= kernel[path[i-1]][x]
        z = path[0]
        plus = [mean(path[i], z, length-i) for i in range(3, 6)]
        minus = [mean(path[i], z, i) for i in range(4, 7)]
        fwd = sum(value[path[i+1]] - plus[i-3] for i in range(3, 6))
        rev = sum(value[path[i-1]] - minus[i-4] for i in range(4, 7))
        drift = sum(plus[i] - minus[i-1] for i in (1, 2))
        change = value[path[6]] - value[path[3]]
        assert 2*change == fwd - rev + change - minus[2] + plus[0] + drift
        for i in range(3, 7):
            x = path[i]
            intermediate = mean(x, path[(i+2) % length], 2) - mean(x, path[i-2], 2)
            entry = stats.setdefault((i, z, x), [0, 0, 0, 0])
            for j, term in enumerate((1, value[path[i+1]], value[path[i-1]], intermediate)):
                entry[j] += weight * term

    for (i, z, x), (w, a, c, projection) in stats.items():
        assert w == powers[i][z][x]*powers[length-i][x][z]
        assert a == w*mean(x, z, length-i) and c == w*mean(x, z, i)
        assert a - c == projection
        assert i != 4 or a == c
    assert any(a != c for w, a, c, projection in stats.values())
    print("exact paths", 3**length, "conditional checks", len(stats))
    print("largest drift at one row", max(Fraction(abs(a-c), w)
          for w, a, c, projection in stats.values()))
    print("both predictions, projection and signed telescope passed")
    assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss < 1_900_000_000


if __name__ == "__main__":
    main()
