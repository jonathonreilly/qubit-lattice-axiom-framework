"""CG284. Rational examples for the weighted sampling rules. Standard library."""
from fractions import Fraction as F
from itertools import permutations, product
from math import prod


def gaps(steps, chosen):
    """Forward distances including the cyclic closing distance."""
    k = len(steps)
    end = chosen[1:] + (chosen[0] + k,)
    return tuple(sum((steps + steps)[i:j]) for i, j in zip(chosen, end))


def subsets(k):
    for mask in range(1, 1 << k):
        yield tuple(j for j in range(k) if (mask >> j) & 1)


def gamma(steps, adjacent_only=False):
    k = len(steps)
    return max(
        sum(F(1, d**3) for j, d in zip(s, gaps(steps, s))
            if not adjacent_only or (j + 1) % k in s) / len(s)
        for s in subsets(k)
    )


def check_threshold():
    s = (1, 1, 2, 2)
    assert gamma(s) == F(43, 64)
    assert gamma(s, adjacent_only=True) == F(2, 3) < gamma(s)
    assert F(1, 2) < F(9, 16) < F(43, 64)
    for steps in (s, (1, 2), (3, 4, 1), (1, 3, 3), (2, 2, 2)):
        assert gamma(steps * 3) == gamma(steps)
    print("Gaps give 43/64. Keeping only original adjacencies gives 2/3.")


def check_integrals():
    # Symmetric two-point line, eigenvalues 1 and 1/2. Uniform input.
    steps = (1, 1, 2, 2)
    k = len(steps)
    n = 5
    indices = tuple(range(n))
    heat = 1 + F(1, 2) ** sum(steps)

    def weight(path, ds):
        return prod(1 + (1 if x == y else -1) * F(1, 2) ** d
                    for x, y, d in zip(path, path[1:] + path[:1], ds))

    values = {x: weight(x, steps) for x in product((0, 1), repeat=k)}
    assert sum(values.values()) / (2**k) == heat
    for chosen in subsets(k):
        for fixed in product((0, 1), repeat=len(chosen)):
            marginal = sum(y for x, y in values.items()
                           if tuple(x[i] for i in chosen) == fixed)
            assert marginal / 2**(k-len(chosen)) == weight(fixed, gaps(steps, chosen))
    paths = tuple(permutations(indices, k))
    unrestricted = tuple(product(indices, repeat=k))

    def average(cloud, words):
        return sum(values[tuple(cloud[i] for i in word)] for word in words) / len(words)

    u = v = F(0)
    for cloud in product((0, 1), repeat=n):
        u += average(cloud, paths)
        v += average(cloud, unrestricted)
    u /= 2**n
    v /= 2**n
    assert u == heat == F(65, 64)
    assert v > heat and u * len(paths) / len(unrestricted) < heat
    # Split the same n positions into groups of sizes 2,1,1,1.
    # Here the rectangular trace is a direct sum over the two possible paths.
    split = ((0, 2, 3, 4), (1, 2, 3, 4))
    group_mean = sum(average(cloud, split) for cloud in product((0, 1), repeat=n))
    assert group_mean / 2**n == heat
    print("Exact heat and expected distinct-index and split averages", heat)
    print("Expected unrestricted average", v)


def check_reversal():
    # On D^2 states independently uniform in two colors, refresh one
    # random coordinate. Eigenvalues 1, half (2(D-1) times), then 0.
    d, n, k = 2**24, 2**16, 120
    heat = 1 + 2 * (d - 1) * F(1, 2)**k
    density = 1 - F(d - 1, d)**2
    # Edge indicators are pairwise independent even with one shared
    # endpoint by constant conditional degree. Chebyshev and a union bound.
    miss = (1 - density) / (n*n*density)
    reversal = F(d, 2*n)**k
    simple = heat / reversal
    assert 1 < heat < 1 + F(1, 2**95)
    assert miss < F(1, 500)
    assert reversal == 2**840 and simple < F(1, 2**839)
    # Direct small-state verification of the spectral heat formula.
    r = 3
    points = tuple(product(range(r), repeat=2))
    p = [[F((x[0] == y[0]) + (x[1] == y[1]), 2*r) for y in points]
         for x in points]
    assert all(sum(row) == 1 for row in p)
    assert all(F(sum(a > 0 for a in row), r*r) == 1 - F(r-1, r)**2 for row in p)
    a = p
    for t in range(1, 7):
        assert sum(a[i][i] for i in range(len(p))) == 1 + 2*(r-1)*F(1, 2)**t
        a = [[sum(f*g for f, g in zip(row, col)) for col in zip(*p)] for row in a]
    print("Reversal lower 2^840. Miss probability < 1/500. Heat < 1 + 2^-95.")



def check_root_coin():
    # Exact finite truncation. At most the surviving branch can yet accept.
    for root in (F(1, 4), F(1, 2), F(3, 4), F(1, 1)):
        p = root**2
        alive = F(1)
        accept = reject = cost = F(0)
        for i in range(1, 513):
            cost += alive
            accept += alive * p
            fail = alive * (1-p)
            reject += fail / (2*i)
            alive = fail * (1-F(1, 2*i))
            assert accept + reject + alive == 1
        assert accept <= root <= accept + alive
        assert cost <= 1/root <= cost + alive/p
        assert alive < F(1, 10**14)
    print("Square-root coin and cost enclosed by exact truncation.")


if __name__ == "__main__":
    check_threshold()
    check_integrals()
    check_reversal()
    check_root_coin()
