"""Elementary controls for BN260. No Wilson estimates are inferred from these tests."""
from itertools import product
from math import exp, log, sqrt

# Stay in natural units to check the factor 2 in (3).
prior = [0.28, 0.24, 0.47, 0.01]
channel = [
    [25, 30, 18, 12, 14, 1],
    [3, 5, 16, 4, 71, 1],
    [11, 2, 2, 69, 15, 1],
    [2, 2, 2, 1, 1, 92],
]
channel = [[p / sum(row) for p in row] for row in channel]
X = range(len(channel[0]))
Y = range(len(prior))
joint = [[prior[y] * channel[y][x] for x in X] for y in Y]
pi = [sum(row[x] for row in joint) for x in X]
# Actual reflection double. Do not use the increment formula to calculate the norm.
gram = [[sum(joint[y][x] * channel[y][z] for y in Y) for z in X] for x in X]
assert max(abs(p - sum(r)) for p, r in zip(pi, gram)) < 1e-12


def information(parts):
    total = 0.0
    for block in parts:
        p = sum(pi[x] for x in block)
        for y in Y:
            a = sum(joint[y][x] for x in block)
            total += a * log(a / (p * prior[y]))
    return total


def distance2(f, parts):
    residual = list(f)
    for block in parts:
        mean = sum(pi[x] * f[x] for x in block) / sum(pi[x] for x in block)
        for x in block:
            residual[x] -= mean
    return sum(gram[x][z] * residual[x] * residual[z] for x in X for z in X)


def refine(parts, bit):
    return [a for b in parts for t in (0, 1) if (a := [x for x in b if bit[x] == t])]


eta = 0.09
parts = [list(X)]
budget = information([[x] for x in X])
steps = 0
while True:
    best, chosen = -1, None
    for bit in product((0, 1), repeat=len(pi)):
        new = refine(parts, bit)
        r = distance2(bit, parts)
        assert 2 * r <= information(new) - information(parts) + 1e-12
        if r > best:
            best, chosen = r, new
    if best <= eta**2:
        break
    steps += 1
    parts = chosen
assert 1 < steps <= budget / (2 * eta**2)
assert 1 < len(parts) < len(pi)
assert len(parts) <= 2**steps
err = max(distance2(f, parts) for f in product((-1, 1), repeat=len(pi)))
assert err <= 4 * eta**2 + 1e-12
assert max(distance2(f, [list(X)]) for f in product((-1, 1), repeat=len(pi))) > 4 * eta**2
print("binary tests", steps, "atoms", len(parts), "worst sign error", round(sqrt(err), 7))

# The coefficient 2 is limiting for weakly correlated symmetric bits.
a = 0.001
mi = (0.5 + a) * log(1 + 2 * a) + (0.5 - a) * log(1 - 2 * a)
assert 2 * a**2 < mi < 2.00001 * a**2

# Per-box cost after the large-side limit in (2).
for D in (1, 1.01, 1.5, 2.2, 8, 1000):
    b = 1 - (1 - 1 / D)**4
    for n in (2, 7, 50):
        total = 16 * (D*n)**3
        for i in range(3):
            total += n**i * (16 * D**4 * b * n**(3-i) + 8 * n * D**3 * n**(2-i))
        assert abs(total / n**3 - (40 * D**3 + 48 * D**4 * b)) < 1e-10 * D**3
        assert total <= 232 * (n*D)**3

# Spectral interpolation at earlier buffers. An unchanged error would fail.
masses = (0.12, 0.31, 0.45)
energies = (0.3, 2, 7)
norm = lambda t: sqrt(sum(a * exp(-2*t*e) for a, e in zip(masses, energies)))
assert norm(1) < norm(0.25) <= norm(1)**0.25

# Rare positive-energy mode, vanishing information and divergent smoothed L4.
for m in (10, 100, 1000):
    p = 1 / m**2
    q = 1 - p
    mu = (q, p)
    x = exp(-1)
    T = [[x*(i == j) + (1-x)*mu[j] for j in (0, 1)] for i in (0, 1)]
    f = [-p / sqrt(p*q), q / sqrt(p*q)]
    v = [sum(t * z for t, z in zip(r, f)) for r in T]
    assert abs(sum(mu[i]*v[i]**2 for i in (0, 1)) - x*x) < 1e-12
    assert sum(mu[i]*v[i]**4 for i in (0, 1)) > 0.9 * x**4 / p
    assert sum(T[i][i] for i in (0, 1)) < 2
    if m == 1000:
        assert -sum(a*log(a) for a in mu) < 2e-5
print("entropy, interpolation and rare-state controls passed")

# For an independent chain at energy 1/i the ratio cancels any earlier wait.
for i in (1, 10, 100, 1000):
    for w in (0, 1, 10, 300):
        assert abs(exp(-(w+1)/i)/exp(-w/i) - exp(-1/i)) < 1e-12
assert exp(-1/1000) > 0.999 and exp(-1) < 0.37 and exp(-0.) == 1
print("gapped, gapless and frozen controls passed")
