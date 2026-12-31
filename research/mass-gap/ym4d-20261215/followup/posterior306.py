"""HP306. Exact finite diagnostics, no Wilson asymptotics. Run with Python 3."""
from fractions import Fraction as F
from itertools import product

# Recover the conditional Hilbert-Schmidt square in two normalizations.
def hs(joint):
    a = list(map(sum, joint))
    b = list(map(sum, zip(*joint)))
    assert sum(a) == 1 and min(a + b) > 0
    square = sum((p-r*c)**2/(r*c) for row, r in zip(joint, a)
                 for p, c in zip(row, b))
    increments = sum(c * sum((p/c-r)**2/r for p, r in zip(col, a))
                     for col, c in zip(zip(*joint), b))
    assert square == increments
    return square

for n in (2, 7, 27):
    for h in (F(1, 3), F(999, 1000), F(1)):
        assert hs([[F(1, n*n)]*n for _ in range(n)]) == 0
        for j in range(n):
            table = []
            for x in range(n):
                p = (1-h)/n + h*(x == j)
                table.append([(1-p)/n, p/n])
            assert hs(table) == h*h
        l1 = sum(2*abs((1-h)/n+h*(j == 0)-F(1, n))/n for j in range(n))
        assert l1 == 4*h*(n-1)/n**2

# Rare labels, opposing conditional likelihood jumps and a 3-level reveal.
prior = [F(1, 10**9), F(2, 7)]
prior.append(1-sum(prior))
ys = list(product((0, 1), repeat=3))
weights = [[10**14 if i == k else 1+(7*i+3*k)%13 for i in range(8)]
           for k in (0, 5, 7)]
joint = [[p*F(w, sum(row)) for w in row] for row, p in zip(weights, prior)]
mu = list(map(sum, zip(*joint)))
g = [[min(F(2), max(F(1, 2), u/(v*r))) for u, v in zip(row, mu)]
     for row, r in zip(joint, prior)]
def prefix(t):
    return [i for i, y in enumerate(ys) if y[:len(t)] == t]
def mass(t):
    return sum(mu[i] for i in prefix(t))
def cond(t):
    return [sum(mu[i]*row[i] for i in prefix(t))/mass(t) for row in g]
def increment(t):
    z = cond(t)
    return sum(mass(t+(j,))/mass(t) * sum(r*(x-y)**2 for r, x, y in
                zip(prior, z, cond(t+(j,)))) for j in range(2))
def charge(t):
    return hs([[sum(row[i] for i in prefix(t+(j,)))/mass(t)
                for j in range(2)] for row in joint])
assert max(charge(y[:j])-4*increment(y[:j]) for y in ys for j in range(3)) > 0
for p in (1, 2, 4):
    lhs = sum(v*sum(increment(y[:j]) for j in range(3))**p for y,v in zip(ys,mu))
    rhs = sum(v*sum(r*(x-1)**2 for r,x in zip(prior,cond(y)))**p for y,v in zip(ys,mu))
    assert 0 < lhs <= p**p * rhs
print("HP306: reciprocal normalization, selector, rare jumps and predictable moments agree")
