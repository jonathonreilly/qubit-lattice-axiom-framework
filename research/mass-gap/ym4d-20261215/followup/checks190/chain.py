"""CH190. Exact checks of the cap mixing and twist scalings on finite fixtures."""
from fractions import Fraction as F
from itertools import product


def cap_check(n):
    # One crossing with two row values and a nonconstant Perron vector.
    c = [[F(9, 10), F(1, 5)], [F(1, 5), F(3, 5)]]
    psi = [F(2), F(1)]
    path = list(product(range(2), repeat=n))

    def bulk(u):
        p = F(1)
        for x, y in zip(u, u[1:]):
            p *= c[x][y]
        return p

    def with_caps(u, x, y):
        return c[x][u[0]]*bulk(u)*c[u[-1]][y]

    caps = list(product(range(2), repeat=2))
    z = {(x, y): sum(with_caps(u, x, y) for u in path) for x, y in caps}
    assert len(set(z.values())) > 1
    bad = False
    for u in path:
        target = psi[u[0]]*bulk(u)*psi[u[-1]]/5
        mixed = sum(psi[x]*psi[y]*with_caps(u, x, y) for x, y in caps)/5
        wrong = sum(psi[x]*psi[y]*with_caps(u, x, y)/z[x,y] for x, y in caps)/9
        assert mixed == target
        bad |= wrong != target
    assert bad


for n in (3, 5):
    cap_check(n)
for n in range(8, 65):
    b = [F(min(i, n-1-i), n) for i in range(n)]
    assert b[0] == b[-1] == 0
    assert sum(b) >= F(n, 6)
    assert n*sum((x-y)**2 for x, y in zip(b, b[1:])) <= 1
    for p in (F(0), F(1, 3), F(99, 100), F(1)):
        assert 1-p**n <= n*(1-p)
assert 1-F(1,2)**2 > 1-F(1,2)
print("CH190 cap and twist checks passed")
