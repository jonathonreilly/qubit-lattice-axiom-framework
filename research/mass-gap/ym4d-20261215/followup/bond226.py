"""Finite diagnostics for BT226. Requires Python 3 and NumPy. No Wilson inference."""
from math import exp, sqrt
import numpy as np


def norm(x):
    return np.linalg.norm(x, 2)


def commutator(a, b):
    return a @ b - b @ a


def tensor(factors):
    out = np.ones((1, 1))
    for a in factors:
        out = np.kron(out, a)
    return out


def close(a, b):
    np.testing.assert_allclose(a, b, atol=2e-11, rtol=2e-11)


def check_product():
    # Reversible one-bit transfer with eigenvalues 1, 1/2 and a symmetric bond mark.
    v = 5
    t = np.array([[3., 1.], [1., 3.]]) / 4.
    h = np.array([[1., -0.5], [-0.5, 0.375]])
    t_h = t * h
    b = t_h @ np.linalg.inv(t)
    x, j = (b + b.T) / 2, (b - b.T) / 2
    close(b @ t, t @ b.T)
    # Reversing the orientation is detectably wrong for the chosen mark.
    assert norm(b.T @ t - t @ b) > 0.01

    def average(operator):
        return sum(tensor([operator if i == k else np.eye(2)
                           for i in range(v)]) for k in range(v)) / v

    a, X, J = map(average, (b, x, j))
    T = tensor([t] * v)
    omega = np.full(2 ** v, 2 ** (-v / 2))
    S = np.eye(len(T)) - T
    close(T @ omega, omega)
    close(a @ T, T @ a.T)
    close(commutator(X, T), -J @ T - T @ J)
    assert norm(commutator(X, T) - J @ T - T @ J) > 0.01
    # The first-row conditional mean is known directly from one-bit transitions.
    m = t_h @ np.ones(2)
    raw = np.array([((v - k.bit_count()) * m[0] + k.bit_count() * m[1]) / v
                    for k in range(2 ** v)])
    close(a @ omega, raw * omega)
    assert norm((a - X) @ omega) ** 2 <= norm(commutator(a, a.T)) + 1e-12
    values, U = np.linalg.eigh(X)

    def function(vals):
        return (U * vals) @ U.T

    # Site factors commute across sites. Duhamel at one site yields the constant.
    C = exp(2 * norm(x)) * norm(commutator(x, j))
    for z in [-1., -0.25, 0., 0.125, 0.5, 1.]:
        left, right = function(np.exp(z * values)), function(np.exp(-z * values))
        assert norm(left @ J @ right - J) <= C * abs(z) / v + 2e-11
        assert norm(left @ T @ right) <= exp(C * z ** 2 / v) + 2e-11

    # Non-vacuum superposition. Dropping the mixed term of (4) must fail.
    u = omega * (1 + raw)
    u /= norm(u)
    F = function(np.maximum(values - 0.05, 0.))
    loss = u @ F @ S @ F @ u
    local = u @ commutator(F, commutator(F, T)) @ u / 2
    close(loss, local + u @ F @ F @ S @ u)
    assert abs(loss - local) > 1e-4


def check_cells():
    # Isolated pieces of the two source measures, with a nonzero excess term.
    i = np.arange(-80, 81)
    pi = (np.abs(i) == 11) * 0.5
    aux = 1.0 * (i == 0)
    eps = 1. / 16
    kappa = 1. / 32
    W = np.exp(-np.abs(i[:, None] - i))
    eta = W @ (pi + kappa * aux)
    good = pi >= eps * eta
    assert set(i[good]) == {-11, 11}
    assert np.all(eta <= W @ (pi * good + eps * eta + kappa * aux) + 1e-14)
    distance = np.abs(i[:, None] - i[good]).min(axis=1)
    weight = (1 + exp(-0.5)) / (1 - exp(-0.5))
    assert eps * weight < 0.5
    for n in range(20):
        tail = eta[distance > n].sum()
        assert tail <= weight / (1 - eps * weight) * (exp(-0.5 * n) + kappa)
    # Ignoring the incoming error would fail when the main mass is distant.
    assert eta[i == 0].item() > 100 * (W @ pi)[i == 0].item()


def check_signs():
    # A jump across X = +/-1 tests the Gaussian block bound directly.
    for v in (64, 256, 1024):
        # Compare in logs to avoid underflow. Block size = loss / 2.
        assert -v - np.log(2.) < -v / 4 < -np.log(2 * v)
        # At t=V/8 the polynomial-loss sign violates a unit tilt constant.
        t = v / 8
        assert 2 * t - np.log(2 * v) > t * t / v
        assert 2 * t - v - np.log(2.) < t * t / v


if __name__ == "__main__":
    check_product()
    check_cells()
    check_signs()
    print("BT226 product, cell and sign diagnostics passed")
