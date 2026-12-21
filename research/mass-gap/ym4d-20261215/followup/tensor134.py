"""BT134 exact finite identities. Run with assertions enabled. No Wilson data."""
from fractions import Fraction as F
from itertools import product
from math import prod

if not __debug__:
    raise RuntimeError("enable assertions")

# Noncommuting conditional expectations on three fair bits.
L = 3
N = 1 << L
states = range(N)
n, delay = 4, 4
t = n + delay // 2


def prefix(x, length):
    return x >> (L - length)


def sign(x, i):
    return (-1) ** (prefix(x, i) % 2)


def condexp(labels):
    return [[F(int(a == b), labels.count(a)) for b in labels] for a in labels]


def mul(a, b):
    cols = list(zip(*b))
    return [[sum(x * y for x, y in zip(row, col)) for col in cols] for row in a]


def trace(a):
    return sum(a[i][i] for i in states)


def norm2(a):
    return sum(x * x for row in a for x in row)


def sub(a, b):
    return [[a[x][y] - b[x][y] for y in states] for x in states]


def scale(a, c):
    return [[c * x for x in row] for row in a]


Q = [condexp([prefix(x, i) for x in states]) for i in range(L + 1)]
D = [None] + [sub(Q[i], Q[i - 1]) for i in range(1, L + 1)]
f = condexp([0, 1, 0, 1, 2, 0, 1, 2])
g = condexp([1, 1, 0, 0, 1, 0, 0, 1])
assert mul(f, g) != mul(g, f)
p = [[(Q[0][x][y] + Q[L][x][y] + Q[1][x][y] + 2*f[x][y] + 3*g[x][y]) / 8
      for y in states] for x in states]
assert all(sum(row) == 1 and min(row) > 0 for row in p)
powers = [Q[L]]
for _ in range(2 * t):
    powers.append(mul(powers[-1], p))


def table(lag, a, b, signed=False):
    out = [[F(0) for _ in range(1 << b)] for _ in range(1 << a)]
    for x, y in product(states, repeat=2):
        value = powers[lag][x][y] / N
        if signed:
            value *= sign(x, a + 1) * sign(y, b + 1)
        out[prefix(x, a)][prefix(y, b)] += value
    return out


def collision(a, b):
    return (1 << (a + b)) * norm2(table(t, a, b))


def delayed(q):
    half = powers[n // 2]
    a = mul(mul(half, q), half)
    h = powers[delay // 4]
    return mul(mul(h, scale(a, 1 / trace(a))), h)


z, c, d = [], [], [None]
for i in range(L + 1):
    pair = table(n, i, i)
    z.append((1 << i) * sum(row[k] for k, row in enumerate(pair)))
    c.append(collision(i, i))
    assert z[i] == trace(mul(Q[i], powers[n]))
    assert c[i] == norm2(mul(mul(Q[i], powers[t]), Q[i]))
    if i:
        d.append(z[i] / z[i - 1] - 1)
        assert 0 < d[i] <= 1 and 1 <= c[i] / c[i - 1] <= 4
        signed = table(n, i - 1, i - 1, True)
        assert d[i] == (1 << (i - 1)) * sum(row[k] for k, row in enumerate(signed)) / z[i - 1]

assert z[0] == c[0] == 1
assert prod(1 + v for v in d[1:]) == trace(powers[n])
assert c[L] == trace(powers[2 * t])
assert c[L] != z[L] ** 2
assert c[L] != trace(powers[2 * n])  # omitting the delay
later = earlier = offdiag = one_copy = F(0)
for i, j in product(range(1, L + 1), repeat=2):
    a, b = i - 1, j - 1
    block = norm2(mul(mul(D[i], powers[t]), D[j]))
    marks = table(t, a, b, True)
    pair = table(t, a, b)
    tilted = sum(v*v*(w/v)**2 for ps, ms in zip(pair, marks)
                 for v, w in zip(ps, ms)) / norm2(pair)
    assert block == collision(a, b) * tilted
    assert block == z[a] * d[i] * z[b] * d[j] * trace(mul(delayed(D[i]), delayed(D[j])))
    if i == j:
        assert tilted == d[i]**2 * norm2(delayed(D[i])) / norm2(delayed(Q[a]))
    else:
        offdiag += block
    later += block / c[max(a, b)]
    earlier += block / c[min(a, b)]
    one_copy += collision(a, b) / c[max(a, b)]

telescoped = sum(c[i] / c[i - 1] - 1 for i in range(1, L + 1))
assert later == telescoped and offdiag > 0
assert earlier != telescoped and one_copy != telescoped

# Enumerate two independent sign masks and contrast a reused mask.
m = table(t, 2, 2, True)
masks = list(product((-1, 1), repeat=4))


def value(u, v):
    return sum(u[i] * m[i][j] * v[j] for i, j in product(range(4), repeat=2))


sq = [value(u, v)**2 for u, v in product(masks, repeat=2)]
assert sum(sq) / len(sq) == norm2(m)
assert sum(x*x for x in sq) / len(sq) <= 9 * norm2(m)**2
assert sum(value(u, u)**2 for u in masks) / len(masks) != norm2(m)

# Conditional interval coding with a non-dyadic second split.
count = 32


def pieces(p, bit, index):
    lo, hi = ((F(0), p), (p, F(1)))[bit]
    part = max(F(0), min(hi, F(index+1, count)) - max(lo, F(index, count)))
    return part / (hi - lo), 0 < part < F(1, count)


joint = {}
lost = {}
for x, y in product(range(2), repeat=2):
    p1, p2 = F(2, 5), [F(1, 3), F(5, 7)][x]
    raw = (p1 if x == 0 else 1-p1) * (p2 if y == 0 else 1-p2)
    lost[x, y] = F(0)
    for a, b in product(range(count), repeat=2):
        u, bad1 = pieces(p1, x, a)
        v, bad2 = pieces(p2, y, b)
        joint[a, b] = joint.get((a, b), F(0)) + raw*u*v
        if bad1 or bad2:
            lost[x, y] += u*v
assert set(joint.values()) == {F(1, count**2)}
assert 0 < min(lost.values()) <= max(lost.values()) <= 4 / (count * F(2, 7))

# Hidden-bit normalization control, evaluated by exact multiplicities.
b = F(1, 16)
mult = 2**20 - 1
dlast = (1-b)**n / (1 + mult*b**n)
diag = (1-b)**(2*t) / (1 + mult*b**(2*t))
assert diag > 16*dlast**2
print("BT134 exact powers, tilted signs, delayed overlaps, masks and fair intervals agree.")
print("Omitted delay, earlier denominator, copied responses and shared signs detected.")

