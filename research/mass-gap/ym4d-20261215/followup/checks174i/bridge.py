"""Exact finite tests of reversal in PA174i and the two distant tests in BD174i."""
from fractions import Fraction as Q
from itertools import product

states = range(3)
conductance = ((13, 2, 1), (2, 9, 3), (1, 3, 7))
sizes = list(map(sum, conductance))
pi = [Q(v, sum(sizes)) for v in sizes]
p = [[Q(v, s) for v in row] for row, s in zip(conductance, sizes)]
mark = ((0, 4, -1), (-4, 0, 2), (1, -2, 0))
reading = (Q(-1), Q(2, 3), Q(1, 5))
test = ((0, 1, 1), (0, 0, 1), (0, 0, 0))


def predict(f):
    return [sum(a * b for a, b in zip(row, f)) for row in p]


def steps(f, n):
    for _ in range(n):
        f = predict(f)
    return f


def paths(n):
    for seq in product(states, repeat=n + 1):
        w = pi[seq[0]]
        for x, y in zip(seq, seq[1:]):
            w *= p[x][y]
        yield seq, w


def norm(f):
    return sum(a * x**2 for a, x in zip(pi, f))


def increment(f, h):
    return 2 * (norm(f) - sum(a * x * y for a, x, y in zip(pi, f, steps(f, h))))


drift = [sum(a * v for a, v in zip(row, m)) for row, m in zip(p, mark)]
count = 0
for seq, _ in paths(5):
    edges = list(zip(seq, seq[1:]))
    total = sum(mark[x][y] for x, y in edges)
    forward = sum(mark[x][y] - drift[x] for x, y in edges)
    backward = sum(mark[x][y] + drift[y] for x, y in edges)
    assert forward + backward == 2 * total + drift[seq[-1]] - drift[seq[0]]
    count += 1
print("martingale endpoint comparisons", count)

projection = [sum(a * t for a, t in zip(row, tr)) for row, tr in zip(p, test)]
misses = []
count = 0
for gap, h in ((1, 1), (1, 2), (2, 1), (1, 3)):
    g = steps(projection, gap)
    fg = [a * b for a, b in zip(g, reading)]
    mirrored, wrong = Q(0), Q(0)
    for seq, w in paths(2 * gap + h + 2):
        x, y = seq[gap + 1], seq[gap + h + 1]
        cost = w * (reading[x] - reading[y])**2 * test[seq[-2]][seq[-1]]
        mirrored += test[seq[1]][seq[0]] * cost
        wrong += test[seq[0]][seq[1]] * cost
    paired = sum(w * g[s[0]] * g[s[-1]] * (reading[s[0]] - reading[s[-1]])**2
                 for s, w in paths(h))
    assert mirrored == paired
    misses.append(abs(wrong - paired))
    assert norm(g) <= norm(projection)
    assert paired <= 2 * (increment(fg, h) + increment(g, h))
    assert increment(fg, h) <= h * increment(fg, 1)
    assert increment(g, h) <= h * increment(g, 1)
    one = sum(pi[x] * p[x][y] * g[x] * g[y] * (reading[x] - reading[y])**2
              for x, y in product(states, repeat=2))
    assert increment(fg, 1) <= 2 * (one + increment(g, 1))
    count += 6
assert min(misses) > 0
print("distant and Dirichlet comparisons", count,
      "minimum error without reflection", float(min(misses)))
