"""SP141. Exact overlap split, crossed threshold, and incidence obstruction."""
from fractions import Fraction as F
from itertools import product, combinations


def trp(a):
    return list(zip(*a))


def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in trp(b)] for row in a]


def cube_trace(a):
    c = mm(mm(a, a), a)
    return sum(c[i][i] for i in range(len(c)))


c = [[F(v, 10) for v in row] for row in [(1, 2, 0), (2, 0, 1)]]
l = [[F(v, 10) for v in row] for row in [(2, 1), (1, 2)]]
a, b = mm(c, trp(c)), mm(l, trp(l))
assert a != b
h = mm(mm(trp(c), b), c)
y = mm(trp(l), c)
assert mm(trp(y), y) == h
raw = {}
colored = {key: F(0) for key in product(range(3), repeat=3)}
for i, j, k, m, n, o in product(range(2), repeat=6):
    w = a[i][j]*b[j][k]*a[k][m]*b[m][n]*a[n][o]*b[o][i]
    raw[i, j, k, m, n, o] = w
    for x, z, t in colored:
        colored[x, z, t] += (w * c[i][x]*c[j][x]/a[i][j]
                             * c[k][z]*c[m][z]/a[k][m]
                             * c[n][t]*c[o][t]/a[n][o])
assert sum(raw.values()) == sum(colored.values()) == cube_trace(h)
assert cube_trace(h) == cube_trace(mm(y, trp(y))) < 1
for i, j, k in colored:
    assert colored[i, j, k] == h[i][j]*h[j][k]*h[k][i]
for i, j in product(range(2), repeat=2):
    assert raw[(i,)*6] == a[i][i]**6
    assert raw[i, i, j, j, j, j] == a[i][i]*a[j][j]**3*b[i][j]**2
    assert raw[i, j, j, j, j, i] == a[i][i]*a[j][j]**3*a[i][j]**2
assert raw[0, 0, 1, 1, 1, 1] != raw[0, 1, 1, 1, 1, 0]
# The powers in the tolerance proof and the orientation comparison.
assert 2**4 * 5 < 3**4
for x in [F(1, 2), F(1, 3), F(1, 7)]:
    t = x**16
    assert (t**6+4*t)/(x**12) <= 5*x**4
    assert (x**4)**3 == x**12
r, eps = F(1, 318), F(1, 10**7)
eb = (1-eps)**(-6)
assert (1+r)*(1+r*r)*eb**2 * (1+((1+r)*eb-1)**3)**6 < 1+F(1, 316)
print("SP141  exact conditional split, six-label Gram readout, tolerance and 1/318 margin")


def matchings(x):
    if not x:
        yield ()
        return
    for i in range(1, len(x)):
        for rest in matchings(x[1:i]+x[i+1:]):
            yield ((x[0], x[i]),) + rest


edges = list(combinations(range(6), 2))
matches = list(matchings(list(range(6))))
states = [(e, m) for m in matches for e in m]
assert (len(edges), len(matches), len(states)) == (15, 15, 45)
a = {i: [j for j in states if i[0] == j[0]] for i in states}
b = {i: [j for j in states if i[1] == j[1]] for i in states}
d = {i: {k: j for j in a[i] for k in b[j]} for i in states}
assert all(len(a[i]) == len(b[i]) == 3 and len(d[i]) == 9 for i in states)
assert min(sum(j in d[k] for k in d[i]) for i in states for j in states) == 1
values = {}
for i in states:
    for j, m in d[i].items():
        values[i, j] = 3*((i == m)+(m == j)) - (i == j)
assert min(values.values()) == 0 and max(values.values()) == 5
assert F(sum(values.values()), len(values)) == F(17, 9)
count = 0
for i in states:
    for j in d[i]:
        for k in d[j]:
            if i not in d[k]:
                continue
            walk = (i, d[i][j], j, d[j][k], k, d[k][i])
            turns = [(walk[l] == walk[l-1]) for l in range(6)]
            assert sum(turns) >= 2
            assert sum(turns) > 2 or not any(turns[l-1] and turns[l] for l in range(6))
            assert values[i, j]+values[j, k]+values[k, i] >= 6
            count += 1
assert F(1, 45)/(1+2/F(45, 81)) == F(1, 207)
assert 24*F(6, 207**2) > F(1, 316)
print("SP141  incidence walks", count, "stationary 17/9 vs cyclic >=2; loss >=6/207^2")
