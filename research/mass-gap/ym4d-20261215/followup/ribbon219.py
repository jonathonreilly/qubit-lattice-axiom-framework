"""RB219. Exact reversible comparison including the change of terminal weight."""
from fractions import Fraction as F
from itertools import product
from math import prod


def check():
    # Nonuniform invariant law. Detailed balance is needed in the telescope.
    pi = [F(2, 3), F(1, 3)]
    t = [[F(4, 5), F(1, 5)], [F(2, 5), F(3, 5)]]

    def apply(a):
        return [sum(p*v for p, v in zip(row, a)) for row in t]

    a = [F(0), F(3)]
    for _ in range(4):
        a = apply(a)
    b = apply(a)
    h = [[v*a[j]/b[i] for j, v in enumerate(row)] for i, row in enumerate(t)]
    mu = [p*x*y for p, x, y in zip(pi, a, b)]
    for i, j in product(range(2), repeat=2):
        assert mu[i]*h[i][j] == mu[j]*h[j][i]
    n = 6
    paths = list(product(range(2), repeat=n+1))

    def measure(path, cut):
        m = mu[path[0]]
        for i, (x, y) in enumerate(zip(path, path[1:])):
            m *= (h if i < cut else t)[x][y]
        return m*a[path[-1]]/b[path[cut]]

    for path in paths:
        p = pi[path[0]]*prod(t[x][y] for x, y in zip(path, path[1:]))
        assert measure(path, 0) == p*a[path[0]]*a[path[-1]]
    q = a
    for cut in reversed(range(n)):
        direct = sum(abs(measure(x, cut+1)-measure(x, cut)) for x in paths)
        bound = sum(p*abs(x-y)*z for p, x, y, z in zip(pi, a, b, q))
        assert direct == bound
        q = apply(q)
    assert sum(measure(x, n) for x in paths) != sum(mu)
    print("Six exact changes on 128 paths, endpoint correction necessary")


if __name__ == "__main__":
    check()
