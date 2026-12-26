"""Diagnostics for HC197. NumPy with python3 -B -W error."""
import math
from itertools import combinations, product
import numpy as np


def alternating_trace():
    # A rare nearly frozen label, with a mark asymmetric in the two endpoints.
    mu = np.array([0.99, 0.01])
    rho = 1.0 - 2e-5
    r = rho * np.eye(2) + (1-rho) * np.ones((2, 1)) * mu
    a = np.array([0., 1.0 / math.sqrt(mu[1])])
    path = mu[:, None] * r
    q = np.sum(path * a[:, None] * a)
    f = np.array([[-0.4, 0.2], [-0.9, 1.]])
    k, t = 8, 0.17
    mark = r * np.exp(t * f)
    adjoint = r * np.exp(t * f.T)
    sym = np.sqrt(mu[:, None] / mu[None, :])
    singular = np.linalg.norm(sym * mark, ord=2)
    weight = path * a[:, None] * a / q
    jensen = math.log(q) + t * np.sum(weight * f)
    trace = np.trace(np.linalg.matrix_power(mark @ adjoint, k // 2))
    heat = np.trace(np.linalg.matrix_power(r, k))
    assert jensen <= math.log(singular) + 1e-14
    assert k * math.log(singular) <= math.log(trace) + 1e-14
    assert k * jensen > math.log(trace / heat)  # dropping heat gives a false upper
    assert abs(np.sum(weight * f) - np.sum(path * a[:, None]**2 * f)) <= 1-q + math.sqrt(2*(1-q))
    # A nondegenerate example detects a mistaken adjoint.
    r = .2 * np.eye(2) + .8 * np.ones((2, 1)) * mu
    mark = r * np.exp(t * f)
    adjoint = r * np.exp(t * f.T)
    left = np.linalg.norm(sym * mark, ord=2)**k
    assert np.trace(np.linalg.matrix_power(mark, k)) < left
    assert left <= np.trace(np.linalg.matrix_power(mark @ adjoint, k//2)) + 1e-14


def projection():
    # One charged color at a commuting background. Only time momentum is present.
    d, u = 16, 16 * 512
    p = np.array([0., 0., 0., 2*math.pi/u])
    ordinary = np.exp(1j*p)-1
    shifted = np.exp(1j*(p + np.array([2.4/d, 0., 0., 0.])))-1
    slice_basis = np.eye(4)[:, :3]

    def wedge(z):
        eye = np.eye(4)
        return np.array([z[i] * eye[j] - z[j] * eye[i] for i,j in combinations(range(4), 2)])

    w = wedge(shifted) @ slice_basis
    singular = np.linalg.svd(w, compute_uv=False)
    assert max(singular) / min(singular) > 100
    # Raw normalization by the unshifted frequency loses the aspect factor.
    assert np.linalg.norm(w / np.linalg.norm(ordinary), ord=2) > 100
    eig, basis = np.linalg.eigh(w.conj().T @ w)
    normalized = w @ (basis / np.sqrt(eig)) @ basis.conj().T
    cov = normalized @ normalized.conj().T
    # Compare against direct projection onto all shifted two-form curls.
    full = wedge(shifted)
    projector = full @ full.conj().T / (shifted.conj() @ shifted)
    np.testing.assert_allclose(cov, projector, rtol=1e-10, atol=1e-11)
    np.testing.assert_allclose(normalized.conj().T @ normalized, np.eye(3), atol=1e-12)
    bare = wedge(ordinary)
    p0 = bare @ bare.conj().T / np.linalg.norm(ordinary)**2
    assert np.linalg.norm(projector - p0, ord=2) > .99
    # A change of projector can be large even with the exact normalization.


def compression():
    # A fully invisible slow switch and an independent refreshed, gapped signal.
    # Complete compression for a visible mark agrees with its limiting mean.
    s = np.array([[1.-1e-6, 1e-6], [1e-6, 1.-1e-6]])
    r = np.kron(s, np.ones((2, 2))/2)
    ev, vec = np.linalg.eigh(r)
    v = vec[:, ev >= 1 - 1e-4]
    assert v.shape[1] == 2
    visible = np.diag([1.,-1.,1.,-1.])
    hidden = np.diag([1.,1.,-1.,-1.])
    np.testing.assert_allclose(v.T @ visible @ v, np.zeros((2, 2)), atol=1e-14)
    assert np.linalg.norm(v.T @ hidden @ v, ord=2) > .999



def folding():
    # One spatial axis, hence a factor 2 rather than 8, with an unused strip.
    # Ising time-slab width two, mark on the middle row inside the open half cell.
    d, s, beta, t = 6, 8, .42, .001

    def pressure_and_norm(width, coefficient):
        rows = np.array(list(product([-1., 1.], repeat=width)))
        half = .5 * (rows * np.roll(rows, 1, axis=1)).sum(axis=1)
        transfer = np.exp(beta * (half[:, None] + rows @ rows.T + half))
        top = np.linalg.eigvalsh(transfer)[-1]
        transfer /= top
        mark = np.exp(-coefficient * rows[:, 1] * rows[:, 2])
        kernel = (transfer * mark) @ transfer
        return math.log(top) / width, math.log(np.linalg.eigvalsh(kernel)[-1])

    pd, xd = pressure_and_norm(d, t)
    ps, xs = pressure_and_norm(s, t/2)
    cost = 2 * d * (pd-ps) * s / (d * (s//d))
    assert 0 < 2 * xs - xd < cost   # the pressure cannot be dropped


if __name__ == '__main__':
    alternating_trace()
    projection()
    compression()
    folding()
    print('alternating trace, shifted projection, slow compression and spatial folding passed')
