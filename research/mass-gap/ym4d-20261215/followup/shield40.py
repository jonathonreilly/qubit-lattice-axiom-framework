"""SH40 finite diagnostics. No Wilson sampling or limiting assertion."""
import itertools as it
from fractions import Fraction as Q
import numpy as np


def qmul(a, b):
    return np.r_[a[0]*b[0] - a[1:] @ b[1:],
                 a[0]*b[1:] + b[0]*a[1:] + np.cross(a[1:], b[1:])]


def inv(a):
    return np.r_[a[0], -a[1:]]


def array_jacobian(f, x, step):
    return np.stack([(f(x + step*d) - f(x - step*d))/(2*step)
                     for d in np.eye(x.size)], axis=1)


# Compare the whole orbit + divergence Jacobian to the anchored determinant.
edges = [(0, 1), (0, 2), (1, 3), (2, 3)]
inc = np.zeros((4, 4))
for j, (a, b) in enumerate(edges):
    inc[j, a], inc[j, b] = -1, 1
red = inc[:, 1:]


def links(x):
    a = x.reshape(-1, 3)
    return np.c_[np.sqrt(1 - np.sum(a*a, axis=1)), a]


def loop(u):
    return qmul(qmul(u[0], u[2]), inv(qmul(u[1], u[3])))


def chart(x):
    u = links(x)
    return np.r_[loop(u)[1:], (red.T @ u[:, 1:]).ravel()]


def orbit(u, reversed_sign=False):
    cols = []
    for d in np.eye(9):
        v = np.vstack([np.zeros(4), np.c_[np.zeros(3), d.reshape(3, 3)]])
        jac = np.array([(qmul(v[a], z) + (1 if reversed_sign else -1)
                        * qmul(z, v[b]))[1:] for z, (a, b) in zip(u, edges)])
        cols.append((red.T @ jac).ravel())
    return np.array(cols).T


x = np.sin(np.arange(12)*1.71 + 0.3)*0.175
u = links(x)
actual = abs(np.linalg.det(array_jacobian(chart, x, 1.e-5)))
factor = loop(u)[0] / np.prod(u[:, 0])
predicted = abs(np.linalg.det(orbit(u)))*factor
wrong = abs(np.linalg.det(orbit(u, True)))*factor
assert abs(actual/predicted-1) < 1.e-7
assert abs(actual/wrong-1) > .01
assert abs(actual - factor/abs(np.linalg.det(orbit(u)))) > 1.
print("rooted square Jacobian", round(actual, 5), "wrong sign", round(wrong, 5))

# Check the first-order gauge projection by a finite transformed orbit.
z = np.cos(np.arange(12)*1.14)*.2
t = np.c_[np.zeros(4), z.reshape(4, 3)]
w = np.array([qmul(a, b)[1:] for a, b in zip(t, u)])
xi = np.linalg.solve(orbit(u), -(red.T @ w).ravel())
eps = 1.e-5


def gauged(step):
    g = np.vstack([np.array([1., 0, 0, 0]), links(step*xi)])
    delta = links(step*z)
    return np.array([qmul(qmul(g[a], qmul(d, h)), inv(g[b]))
                     for d, h, (a, b) in zip(delta, u, edges)])


dg = (gauged(eps) - gauged(-eps))/(2*eps)
assert np.max(abs(red.T @ dg[:, 1:])) < 1.e-8
assert np.max(abs(red.T @ w)) > .05
print("divergence fixed under insertion; raw change", round(np.linalg.norm(red.T @ w), 5))

# Build open 4D cochains. Check the endpoint energies and harmonic projection.
n = 3
V = list(it.product(range(n), repeat=4))
def shift(v, i, h=1):
    a = list(v)
    a[i] += h
    return tuple(a)


E = [(v, i) for v in V for i in range(4) if v[i] != n-1]
P = [(v, i, j) for v in V for i, j in it.combinations(range(4), 2)
     if v[i] != n-1 and v[j] != n-1]
d = np.zeros((len(E), len(V)))
curl = np.zeros((len(P), len(E)))
for l, (v, i) in enumerate(E):
    d[l, V.index(v)] = -1
    d[l, V.index(shift(v, i))] = 1
for l, (v, i, j) in enumerate(P):
    curl[l, E.index((v, i))] = 1
    curl[l, E.index((shift(v, i), j))] = 1
    curl[l, E.index((shift(v, j), i))] = -1
    curl[l, E.index((v, j))] = -1
lap = d @ d.T + curl.T @ curl
component = np.zeros_like(lap)
for l, (v, i) in enumerate(E):
    for j, a in it.product(range(4), [-1, 1]):
        other = (shift(v, j, a), i)
        if other in E:
            component[l, E.index(other)] -= 1
            component[l, l] += 1
        elif j == i:
            component[l, l] += 1
assert np.array_equal(lap, component)
assert np.linalg.matrix_rank(curl.T @ curl) < len(E)
v = np.sin(np.arange(len(E))*2.12)
J = np.array([i for i, (z, k) in enumerate(E) if max(z) <= 1])
h = v.copy()
h[J] -= np.linalg.solve(lap[np.ix_(J, J)], (lap @ h)[J])
assert np.linalg.norm((lap @ h)[J]) < 1.e-11
assert abs(h @ lap @ (v-h)) < 1.e-10
assert np.linalg.norm((curl.T @ curl @ h)[J]) > .01
print("cube", len(V), len(E), len(P), "interior projection", len(J))

# Exponents in hundredths, with implicit logarithms. Compare deliberate losses.
lam, seam, cell, u, short = Q(3, 2), Q(88, 100), Q(96, 100), Q(745, 1000), Q(3, 10)
margins = [2+cell-lam-2*u, cell+seam+u-2*lam, 2+seam-2*lam,
           2-lam-2*short, 2+short+2-3*lam, 2-30*Q(8, 100)]
assert max(margins) < 0
assert 2+1-lam-2*u > 0  # unfrozen whole gauge
assert 2+seam+short-2*lam > 0  # losing insertion decay
assert 2-20*Q(8, 100) > 0  # too few stages for this bound
assert 3-2*lam == 0  # determinant term needs separate control
print("power margins", " ".join(map(str, margins)), "determinant borderline")

# Exact TV with a hidden invariant vs a symmetric reversible two-state channel.
for prob in [Q(0), Q(1, 8)]:
    t = [[1-prob, prob], [prob, 1-prob]]
    for _ in range(4):
        t = [[sum(t[i][l]*t[l][j] for l in range(2)) for j in range(2)]
             for i in range(2)]
    tv = sum(abs(t[i][j]/2-Q(1, 4)) for i in range(2) for j in range(2))/2
    assert tv == (1-2*prob)**16/2
    print("16-step flip", str(prob), "TV", str(tv))
