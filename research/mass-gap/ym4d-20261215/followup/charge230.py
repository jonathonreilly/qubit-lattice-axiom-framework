"""Finite checks for CT230. Run with Python 3 and NumPy."""
from fractions import Fraction as F
from itertools import product
import numpy as np


def norm(a):
    return np.linalg.norm(a, 2)


def conditional(states, prob, i):
    p = np.zeros((len(states), len(states)))
    for a, x in enumerate(states):
        for b, y in enumerate(states):
            if x[1-i] == y[1-i]:
                p[a, b] = (prob[a]*prob[b])**0.5 / sum(
                    prob[t] for t, u in enumerate(states) if u[1-i] == x[1-i])
    return p


for k in range(1, 20):
    for n in range(61):
        w = 1-2*max(0, 1-F(n, 2*k))+max(0, 1-F(n, k))
        assert w == min(1, max(0, F(n-k, k)))

for n in range(2, 90):
    for theta in np.linspace(0, np.pi, 101):
        tr = np.mean(np.exp(1j*(n-1-2*np.arange(n))*theta))
        assert abs(tr) <= 1-2*(1-abs(np.cos(theta)))/3 + 2e-14

# Noncommuting conditional projections in one interacting sign plane.
states = list(product([-1, 1], repeat=2))
prob = np.array([(4+x*y+x)/16 for x, y in states])
p, q = (conditional(states, prob, i) for i in range(2))
assert norm(p@q-q@p) > 0.1
ev, u = np.linalg.eigh(2*np.eye(4)-p-q)
s = (u*np.exp(-ev)) @ u.T
r = np.diag([x for x, _ in states])
rho = norm(p@r@p)
assert rho < 0.9
assert 1-norm(s@r@s)**2 >= (1-rho*rho)/(4+1.5*(1-rho*rho))-1e-13
assert abs(norm(s@r)-1) < 1e-12  # a single weight fails
assert abs(norm(s@r@r@s)-1) < 1e-12  # coincident copies cancel

# An adjoint pair has a fixed metric tensor at every rotation.
g = np.array([[0., -1., 0.], [1., 0., 0.], [0., 0., 1.]])
assert np.array_equal(np.kron(g, g)@np.eye(3).ravel(), np.eye(3).ravel())
print("CT230: weights, characters, interacting plane and controls passed")
