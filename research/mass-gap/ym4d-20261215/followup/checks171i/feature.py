"""Independent finite checks of the cubic feature and the one-color variation."""
import math
import numpy as np
from numpy.polynomial import Polynomial

rng = np.random.default_rng(171)
points = np.linspace(-1, 1, 11)
f = Polynomial([0.3, -0.9, 0.4, 0.22])
beta = 1.7
q = [(f - f(z))**3 for z in points]
# Differentiate monomial coordinates directly, keeping each polynomial frozen.
features = np.zeros((len(points), 54))
for i, x in enumerate(points):
    for j in range(features.shape[1]):
        factor = math.sqrt(beta**j / math.factorial(j))
        features[i, j] = factor * sum(c * math.perm(j, k) * x**(j-k) / beta**k
                                     for k, c in enumerate(q[i].coef) if k <= j)
exact = features @ features.T / np.exp(beta * np.outer(points, points))
leibniz = np.zeros_like(exact)
for k in range(q[0].degree()+1):
    rows = np.array([poly.deriv(k)(points) for poly in q])
    leibniz += rows * rows.T / (beta**k * math.factorial(k))
wrong = leibniz + 2 * (f(points)[:, None] - f(points))**6
residual = np.max(abs(exact - leibniz) / (1 + abs(exact)))
print(f"feature error {residual:.3g}, flipped sign {np.max(abs(exact-wrong)):.4g}")
assert residual < 3e-12 and np.max(abs(exact-wrong)) > 1

# Direct fourth moments of two skewed iid copies with a nonzero mean.
v = rng.normal(size=(200, 8))
v[0] = np.tile([-1, 1], 4)
p = rng.exponential(size=v.shape)
p[0] = 1
p /= p.sum(1, keepdims=True)
ratios = np.sum((v[:, :, None] - v[:, None, :])**4 * p[:, :, None] *
                p[:, None, :], axis=(1, 2)) / np.sum(v**4 * p, axis=1)
assert ratios[0] == 8 and np.max(ratios) <= 8
print("reflection maximum", np.max(ratios))


def product(a, b):
    return np.r_[a[0]*b[0] - a[1:]@b[1:],
                 a[0]*b[1:] + b[0]*a[1:] + np.cross(a[1:], b[1:])]


def exp_axis(a):
    angle = np.linalg.norm(a)
    return np.r_[np.cos(angle), a * np.sinc(angle/np.pi)]


# Move the first axis only, followed by a common taper on both parallel links.
def real_face(r, t):
    pair = product(exp_axis(-r * w), exp_axis((r+t) * v0))
    return product(pair, face)[0]


errs = []
inverted = []
for _ in range(80):
    v0 = rng.uniform(-1, 1, 3)
    w = v0 + rng.normal(size=3) / 20
    face = exp_axis(rng.normal(size=3))
    h = 1e-4
    mixed = sum(i*j*real_face(i*h, j*h) for i in (-1, 1)
                for j in (-1, 1)) / (4*h*h)
    u = np.r_[0., v0]
    delta = np.r_[0., v0-w]
    analytic = product(product(delta, u), face)[0]
    errs.append(abs(mixed - analytic))
    inverted.append(abs(mixed - product(product(u, delta), face)[0]))
    assert abs(analytic) <= np.linalg.norm(delta)*np.linalg.norm(u) + 1e-13
print(f"mixed error {max(errs):.3g}, reversed order {max(inverted):.3g}")
assert max(errs) < 2e-7 and max(inverted) > 0.02
