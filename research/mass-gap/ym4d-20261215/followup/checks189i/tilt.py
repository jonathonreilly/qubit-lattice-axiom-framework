"""Finite controls for the two different steps of FT189i."""
import numpy as np


def circle_flow(angle, strength):
    # Solve x' = strength * sin(x) and its volume change exactly.
    c, s = np.cosh(strength), np.sinh(strength)
    denom = c - s * np.cos(angle)
    points = (c * np.cos(angle) - s + 1j * np.sin(angle)) / denom
    return points, 1 / denom


# Probability trapezoidal quadrature on a pair of angular coordinates.
q = 20
angles = np.indices((q, q)).reshape(2, -1).T * (2 * np.pi / q)
fields = np.array([[0.13, 0.26], [0.21, -0.17], [0.25, 0.12], [-0.2, 0.28]])


def step(x, y):
    def potential(a):
        return (a[:, 0] * a[:, 1].conj()).real

    action = 0.76 * (x @ y.conj().T).real
    action += 0.17 * (potential(x)[:, None] + potential(y)[None, :])
    return np.exp(action) / len(x)


base = np.exp(1j * angles)
T = step(base, base)
reference = np.trace(np.linalg.matrix_power(T, len(fields)))
changed = np.eye(len(T))
omitted = changed.copy()
for t, left in enumerate(fields):
    right = fields[(t + 1) % len(fields)]
    x, dx = circle_flow(angles, left)
    y, dy = circle_flow(angles, -right)
    if t + 1 == len(fields):
        y = y[:, ::-1]  # permute after the closing row flow
    kernel = step(x, y)
    changed = changed @ (kernel * np.sqrt(np.outer(dx.prod(axis=1), dy.prod(axis=1))))
    omitted = omitted @ kernel
ratio = np.trace(changed) / reference
wrong = np.trace(omitted) / reference
assert 0 < ratio < 0.999 and abs(ratio - wrong) > 1e-3
print("twisted row integral, Jacobians omitted", ratio, wrong)

# Compare raw Fourier and two time exponents on a 2D massive Gaussian torus.
n = 64
j = n // 2
mass = 0.043
ell, k, m = 4, 1, 3
target = n // 16
phase = 2 * np.pi * target / n


def grid(t, x):
    return np.exp(2j * np.pi * t), np.exp(2j * np.pi * x)


i, h = np.indices((n, n))
u, v = grid(i / n, h / n)
a, b = np.indices((j, 2 * n))
s, w = grid(a / j + b / (2 * n), b / (2 * n))
assert np.max(abs((s / w)**j - 1)) < 1e-12
assert np.max(abs((s * w)**n - 1)) < 1e-12


def precision(t, x):
    return mass**2 + 4 - 2 * t.real - 2 * x.real


def Q(t, x):
    return ((1 + t**ell) * (1 - x**ell) / 2)**k


def avg(z):
    return sum(z**r for r in range(m)) / m


def filt(t, x):
    return Q(t, x) * avg(t) * avg(x * np.exp(-1j * phase))


def mark(t, x):
    return t**(n // 4) * (t - t.conj()) * filt(t, x)


def pair(x, y, inverse):
    return np.mean(x.conj() * y / inverse).real


log_price = 0.5 * (np.log(precision(u, v)).sum() - np.log(precision(s, w)).sum())
ordinary = pair(mark(u.conj(), v), mark(u, v), precision(u, v))
d1 = pair(mark(w, s), mark(s, w), precision(s, w))
d2 = pair(mark(w.conj(), s), mark(s.conj(), w), precision(s, w))
bound = np.exp(log_price) * np.sqrt(d1 * d2)
assert d1 > 0 and d2 > 0 and 0 < ordinary <= bound + 1e-13
assert log_price >= -1e-12
modes = v[0]
omega = np.arccosh(1 + mass**2 / 2 + 1 - modes.real)
weights = 4 * np.sinh(omega) * np.exp(-j * omega) / (1 - np.exp(-n * omega)) / n
predicted = sum(np.sum(weights * abs(filt(np.exp(sign * omega), modes))**2) / 2
                for sign in [-1, 1])
assert abs(predicted - ordinary) < 1e-14
assert predicted >= (2**k) * weights[target] / 2
assert np.max(abs(Q(s, w) * Q(w, s))) < 1 + 1e-12
bad = np.max(abs(Q(s, w) * Q(s, w)))
assert bad > 2
print("log price, ordinary, reflected upper", log_price, ordinary, bound)
print("two-exponent error, unswapped multiplier", abs(predicted - ordinary), bad)
