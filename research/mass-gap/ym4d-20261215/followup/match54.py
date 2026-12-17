"""Exact finite self-tests of MA54, outside any scaling limit. Standard library."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product

D = range(4)
pairs = list(combinations(D, 2))
period = 5
vertices = tuple(product(range(period), repeat=4))


def shift(x, k, amount=1):
    return tuple((a + amount*(j == k)) % period for j, a in enumerate(x))


def crossing(counter, p, q, tag, *links):
    # Read endpoint heights geometrically modulo 5. A crossing straddles
    # levels -1 and 1. On length-2 supports these levels have a unique lift.
    levels = {(y[p]-y[q]) % period
              for x, i in links for y in (x, shift(x, i))}
    if {1, period-1} <= levels:
        counter[tag, tuple(sorted(links))] += 1


def geometric(p, q):
    result = Counter()
    for x in vertices:
        for i, j in pairs:
            crossing(result, p, q, "W", (x, i), (shift(x, i), j),
                     (shift(x, j), i), (x, j))
            crossing(result, p, q, "e", (x, i), (x, j))
            crossing(result, p, q, "e", (shift(x, i, -1), i),
                     (shift(x, j, -1), j))
            for k in D:
                if k not in (i, j):
                    crossing(result, p, q, "d", (shift(x, i), k), (shift(x, j), k))
    return result


def factored(p, q, include_neighbors=True):
    result = Counter()

    def add(tag, *links):
        result[tag, tuple(sorted(links))] += 1

    for x in vertices:
        if x[p] != x[q]:
            continue
        a, b = (x, p), (shift(x, p), q)
        c, f = (x, q), (shift(x, q), p)
        add("W", a, b, c, f)
        add("e", a, c)
        add("e", b, f)
        for k in D:
            if k in (p, q):
                continue
            add("d", (shift(x, p), k), (shift(x, q), k))
            if include_neighbors:
                add("d", b, (shift(x, k), q))
                add("d", f, (shift(x, k), p))
    return result


for p, q in pairs:
    raw = geometric(p, q)
    assert raw == factored(p, q)
    deficient = raw - factored(p, q, False)
    assert deficient and all(t == "d" for t, _ in deficient)
print("Six swaps, cross terms per plane", sum(raw.values()),
      "lost without bridge neighbors", sum(deficient.values()))


# Two bridge sites with a single interaction. Alphabet +/- identity in SU(2).
# exp(beta)=2, exp(epsilon)=2, exp(d)=33/32. Compute with exact rational entries.
spins = (-1, 1)
states = list(product(spins, repeat=4))
n = len(states)
I = range(n)


def crossing_value(x, y, r):
    a, b, u, v = x
    c, f, g, h = y
    return F(2)**(a*b*c*f+a*c+b*f+u*v*g*h+u*g+v*h) * r**(b*g+f*u)


def matrix(entry):
    return [[entry(i, j) for j in I] for i in I]


def times(a, b):
    columns = list(zip(*b))
    return [[sum(x*y for x, y in zip(row, col)) for col in columns] for row in a]


def plus(a, b, scale=1):
    return matrix(lambda i, j: a[i][j]+scale*b[i][j])


def inverse_spd(a):
    assert a == list(map(list, zip(*a)))
    rows = [a[i]+[F(i == j) for j in I] for i in I]
    for k in I:
        assert rows[k][k] > 0
        rows[k] = [x/rows[k][k] for x in rows[k]]
        for i in I:
            if k != i:
                rows[i] = [x-rows[i][k]*y for x, y in zip(rows[i], rows[k])]
    return [row[n:] for row in rows]


L0 = matrix(lambda i, j: crossing_value(states[i], states[j], F(1)))
L = matrix(lambda i, j: crossing_value(states[i], states[j], F(33, 32)))
B = matrix(lambda i, j: F(states[i][1] if i == j else 0))
R = inverse_spd(L0)
exact = times(times(L, B), inverse_spd(L))
J = times(times(L0, B), R)
# Use the one-edge deformation 1 + z*(exp(d h)-1). Compare geometric series
# from the disjoint site inverse with direct finite inversion of full L.
V = times(plus(L, L0, -1), R)
Jterm = plus(times(V, J), times(J, V), -1)


def residual(a):
    diff = plus(times(a, L), times(L, B), -1)
    return max(abs(diff[i][j])/L[i][j] for i in I for j in I)


costs = [residual(J)]
for _ in range(3):
    J = plus(J, Jterm)
    costs.append(residual(J))
    Jterm = times(Jterm, matrix(lambda i, j: -V[i][j]))
assert residual(exact) == 0
assert all(a > b > 0 for a, b in zip(costs, costs[1:]))
print("Two-site relative residuals at orders 0 to 3", *costs)


# Repair shared mismatches simultaneously across one outer crossing.
# Old labels u,v, retained labels x,y. The arbitrary signs emulate
# previous multipliers. Neglecting the changed outer factor should fail.
def old_terms(u, v, x, y):
    return F(2)**(u-v) * (1+u*x+v*y) * (u-2*x) * (v+y+1)


def outer(u, v):
    return F(3, 2)**(u*v)


direct = sum(old_terms(u, v, x, y)*outer(u, v)
             for u, v, x, y in product(spins, repeat=4))


def repaired(charge):
    def ratio(u, v, x, y):
        return outer(u, v)/outer(x, y) if charge else 1
    return sum(outer(x, y)*sum(old_terms(u, v, x, y)*ratio(u, v, x, y)
                               for u, v in product(spins, repeat=2))
               for x, y in product(spins, repeat=2))


assert repaired(True) == direct != repaired(False)
print("Shared repair, direct and uncharged", direct, repaired(False))


# Laplace transform of E exp(-E) dE is (1+t)^-2. A fixed atom with
# single-step amplitude 1/2 competes with a small copy of this law.
def ratio(w, tiny):
    def squared(s):
        return F(1, 4)**s + tiny/F(1+2*s)**2
    return squared(w+1)/squared(w)


tiny = F(1, 2)**24
assert ratio(0, tiny) < F(1, 3) < F(99, 100) < ratio(250, tiny)
assert ratio(250, 0) == F(1, 4)
print("Squared retention at wait 250, per million, pure and mixed",
      int(10**6*ratio(250, 0)), int(10**6*ratio(250, tiny)))
