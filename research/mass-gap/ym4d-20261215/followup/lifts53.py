"""Rational finite controls for LT53. No simulation of Wilson fields."""
from fractions import Fraction as F
from itertools import product


def matpow(a, n):
    y = [[F(i == j) for j in range(len(a))] for i in range(len(a))]
    for _ in range(n):
        y = [[sum(t * u for t, u in zip(row, col))
              for col in zip(*a)] for row in y]
    return y


def path_prob(p, a, path):
    v = p[path[0]]
    for i, j in zip(path, path[1:]):
        v *= a[i][j]
    return v


def energy(p, a, f):
    return sum(p[i] * v * (f[i] - f[j]) ** 2 / 2
               for i, row in enumerate(a) for j, v in enumerate(row))


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


# Uniform reversible kernels. Symmetry and diagonal dominance imply PSD.
pi = [F(1, 3)] * 3
x = [[F(v, 32) for v in row] for row in
     ((30, 1, 1), (1, 22, 9), (1, 9, 22))]
A = (0, 1)
q, rho = 8, F(7, 8)
# At the second row (rho - X11) w1 = X10. At row 0 the cap binds.
w = [F(1), F(1, 6), F(0)]
s = [sum(u * v for u, v in zip(row, w)) for row in x]
assert [min(F(1), s[i] / rho) for i in A] == w[:2]
z = sum(pi[i] * w[i] * s[i] for i in A)
mu = [pi[i] * w[i] * s[i] / z for i in A]
k = [[x[i][j] for j in A] for i in A]
a = [[x[i][j] * w[j] / s[i] for j in A] for i in A]
assert sum(mu) == 1 and all(sum(row) == 1 for row in a)
assert all(mu[i] * a[i][j] == mu[j] * a[j][i] for i in A for j in A)
cyclic = F(0)
for path in product(A, repeat=q):
    v = F(1)
    for i, j in zip(path, path[1:] + path[:1]):
        v *= (w[i] / s[i]) * x[i][j]
    cyclic += v
raw = trace(matpow(k, q))
assert raw < cyclic == trace(matpow(a, q))
diagonal = sum((w[i]/s[i])**q * matpow(k,q)[i][i] for i in A)
assert cyclic < diagonal < raw / rho**q
print("weighted diagonal upper", diagonal)
for length in range(1, 6):
    for path in product(A, repeat=length + 1):
        density = path_prob(mu, a, path) / path_prob(pi, x, path)
        target = w[path[0]] * w[path[-1]] / z
        for i in path[1:-1]:
            target *= w[i] / s[i]
        assert density == target <= 1 / (z * rho**(length - 1))
        if path[0] == path[-1] == 0:
            assert density >= 1 / z
# Dropping the interior correction fails already at 0,1,0.
path = (0, 1, 0)
assert z * path_prob(mu, a, path) / path_prob(pi, x, path) == 1 / rho
print("retained and weighted trace", raw, cyclic)
print("stationary weights and interior correction", *mu, 1 / rho)

y = [[F(v, 256) for v in row] for row in
     ((191, 64, 1), (64, 128, 64), (1, 64, 191))]
# On {0,2} the deleted row 1 has equal first-hit probabilities.
ends = (0, 2)
kept = [[y[i][j] for j in ends] for i in ends]
ret = [[y[i][j] + y[i][1] * y[1][j] / (1 - y[1][1])
        for j in ends] for i in ends]
harmonic = energy(pi, y, [1, 0, -1])
inside = energy(pi[:2], kept, [1, -1])
assert harmonic == energy(pi[:2], ret, [1, -1]) == 33 * inside
assert matpow(y, 2)[0][2] > matpow(kept, 2)[0][1]
# Test the killed density against pi, not its transition mass.
d = matpow(kept, 2)
rare = sum(F(1, 4) for i in A for j in A if d[i][j] / pi[j] < F(1, 8))
reused = sum(F(1, 2) for i in A if d[i][i] / pi[i] < F(1, 8))
assert rare == F(1, 2) and reused == 0
print("direct and harmonic energies", inside, harmonic)
print("small retained entries on independent and reused core rows", rare, reused)
