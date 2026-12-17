"""OA40. Run with OPENBLAS_NUM_THREADS=1. Finite diagnostics only."""
from fractions import Fraction as Q
from itertools import product
import numpy as np


def cross_right(b):
    x, y, z = b
    return np.asarray([[0., z, -y], [-z, 0., x], [y, -x, 0.]])


# Open cube, 4D, one corner fixed. K is unanchored and kills constants.
n = 3
sites = list(product(range(n), repeat=4))
edges = [(i, sites.index(tuple(np.array(x) + u)))
         for i, x in enumerate(sites) for u in np.eye(4, dtype=int)
         if max(x + u) < n]
N, m = len(sites), len(edges)
d = np.zeros((m, N))
for i, (a, b) in enumerate(edges):
    d[i, a] = -1.
    d[i, b] = 1.
K = np.kron(np.linalg.solve(d.T @ d + 1/N, d.T), np.eye(3))
D = np.kron(d, np.eye(3))
I = np.eye(3)
const = np.tile(I, (N, 1))
lam = 2.
A = .11*np.sin(.37 + np.arange(3*m).reshape(m, 3)*2.11)
J = edges.index((sites.index((1, 1, 1, 1)), sites.index((2, 1, 1, 1))))
F = edges.index((0, sites.index((1, 0, 0, 0))))


def xyz(i):
    return slice(3*i, 3*i+3)


def tangent(field):
    t = np.zeros_like(D)
    for i, (a, b) in enumerate(edges):
        u = field[i]/lam
        c = np.sqrt(1-u @ u)
        t[xyz(i), xyz(a)] = c*I + cross_right(u)
        t[xyz(i), xyz(b)] = -c*I + cross_right(u)
    return t


T = tangent(A)
anchored = D[:, 3:].T @ T[:, 3:]
direct = np.vstack((np.zeros((3, 3*m)), np.linalg.solve(anchored, D[:, 3:].T)))
B = K @ (T+D)
pair = np.linalg.solve(np.eye(3*N)-B, np.hstack((-K, const)))
Z, L = pair[:, :-3], pair[:, -3:]
rooted = Z - L @ np.linalg.solve(L[:3], Z[:3])
wrong = Z - const @ Z[:3]
assert np.max(abs(rooted-direct)) < 1.e-11
assert np.max(abs((D.T @ T) @ rooted - D.T)) < 1.e-11
wrongerr = np.max(abs((D.T @ T) @ wrong - D.T))
assert wrongerr > 1.e-3
print("root correction 4D", N, m, "constant-subtraction residual", round(wrongerr, 6))


def derivative(i, v):
    # Derivative of T_A on a single link, all three colors.
    a, b = edges[i]
    dc = -(A[i] @ v)/lam**2/np.sqrt(1-A[i] @ A[i]/lam**2)
    dt = np.zeros((3, 3*N))
    dt[:, xyz(a)] = dc*I + cross_right(v/lam)
    dt[:, xyz(b)] = -dc*I + cross_right(v/lam)
    return dt


v = np.asarray([.5, -.3, .8])
w = np.asarray([.4, -.5, .6])
P = derivative(J, v) @ rooted[:, xyz(F)]
R = derivative(F, w) @ rooted[:, xyz(J)]
trace = np.trace(P @ R)


def potential(h, k):
    field = A.copy()
    field[J] += h*v
    field[F] += k*w
    return -np.linalg.slogdet(D[:, 3:].T @ tangent(field)[:, 3:])[1]


def mixed(step):
    return sum(i*j*potential(step*i, step*j) for i, j in product([-1, 1], repeat=2))/(4*step**2)


fd = (4*mixed(.01)-mixed(.02))/3
assert abs(trace-fd) < 1.e-8
assert abs(trace) > 1.e-6
assert abs(trace-np.trace(P @ P.T)) > 1.e-3
assert np.linalg.norm(P) > 2*np.linalg.norm(R)
print("mixed Hessian", round(trace, 8), "opposite block norms",
      round(np.linalg.norm(P), 6), round(np.linalg.norm(R), 6))

# Each pair (x,k) denotes M^x / lambda^k. Equality at 4/3 needs k>0.
u, s, b, a = Q(2, 3), Q(1, 3), Q(6, 5), Q(4, 3)
costs = {
    "inverse": [(b+Q(1, 10), 1), (2, 2), (1-12*Q(1, 10), 0)],
    "chart": [(u+Q(1, 2)-Q(118, 100), 0), (b+Q(8, 100), 1)],
    "deterministic": [(u, 1), (3*u, 2), (2*u, Q(3, 2)), (Q(1, 2)+u, 1),
                      (2-u, 1), (2+u, 2)],
    "rotations": [(1, 1), (2-u, 1), (2*s+u, 1)],
    "short": [(2*s-3*u/2, 0), (4*s, 1), (1+s, 1), (2-2*s, 1)],
    "quadratic": [(s+u, 1), (2+s-2*u, 1), (2+s, 2), (2+u, 2),
                  (1+s+u, 2), (s+1, 2), (2+s+2*u, 3), (2+2*s, 2)]
}
for terms in costs.values():
    assert all(k >= 0 and (x-k*a < 0 or (x == k*a and k > 0)) for x, k in terms)
print("powers at 4/3", *(f"{name}={max(x-k*a for x, k in terms)}"
                            for name, terms in costs.items()))
losses = [3-2*a, 1+2*(1-u)-a, 2+s+2-3*a]
assert min(losses) > 0
print("wrong full trace, single freeze, uniform second feedback", *losses)
