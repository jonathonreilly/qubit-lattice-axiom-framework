"""Checks for OC128. Exact ternary mass arithmetic and scalar log tests."""
from fractions import Fraction as F
from itertools import product
from math import log, sqrt


def kl(p, q):
    return sum(float(a)*log(float(a/b)) for a, b in zip(p, q) if a)


def entropy(p):
    return -sum(float(a)*log(float(a)) for a in p if a)


words = list(product(range(3), repeat=4))
# Hidden Bernoulli choice, independent conditional letters in two profiles
profiles = [(F(5,7), F(1,7), F(1,7)), (F(1,5), F(3,5), F(1,5))]
table = {}
for u in words:
    mass = F(0)
    for coin, p in zip((F(7,8), F(1,8)), profiles):
        a = coin
        for digit in u:
            a *= p[digit]
        mass += a
    table[u] = mass
assert sum(table.values()) == 1


def marginal(idx):
    d = {}
    for u, p in table.items():
        v = tuple(u[i] for i in idx)
        d[v] = d.get(v, F(0)) + p
    return d


def conditional(idx, at):
    old, new = marginal(idx), marginal(idx+[at])
    return {u:[new[u+(x,)]/p for x in range(3)] for u, p in old.items()}


cost = 0.
for i in range(4):
    a = [j for j in range(i) if j % 2 == i % 2]
    dense, sparse = conditional(list(range(i)), i), conditional(a, i)
    for u, p in table.items():
        cost += float(p)*kl(dense[u[:i]], sparse[tuple(u[j] for j in a)])
expected = 2*entropy(marginal([0,2]).values()) - entropy(table.values())
assert abs(expected-cost) < 1e-12 and cost > 1e-3
for j in range(1, 17):
    l = 2.**(-j-1)
    for a in range(257):
        q = a/256.
        d = kl([q, 1-q], [l, 1-l])
        assert d+1e-14 >= .25*log(1/l)*(q-l)**2
# A synchronized activity process makes naive overflow deletion fail.
J = 256
p = F(1,J*J)
assert p < F(1,1000) and J*J*p == 1
# A random vector of dyadic sizes with strongly unequal occupancies.
for h in range(12):
    b = [F((3*i+1)%7+1, 200) for i in range(32)]
    assert sum(b) <= 1
    tail = sum(8*F(1,2**(j-i))*b[j] for j in range(32) for i in range(j-h))
    assert tail <= 8*F(1,2**h)
print("Ternary excess", round(cost,10), "synchronized weighted overflow", J*J*p)
