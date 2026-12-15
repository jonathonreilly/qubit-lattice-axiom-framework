"""Finite diagnostics of a resampling profile and the reflection implementation."""
from fractions import Fraction as Q

import numpy as np
from scipy.fft import dct

assert Q(1) - Q(3, 4) + Q(1, 3) - Q(1, 16) == Q(25, 48)
assert 4 * (1 - 1 + Q(3, 5) - Q(1, 7)) == Q(64, 35)


def phi(y):
    y = np.maximum(y, 0)
    z = np.maximum(y, 1)
    x = np.minimum(y, 1)
    return np.where(y <= 1, 1 - .75*x + x*x/3 - x**3/16, (25/48 + np.log(z)/4)/z)


def coefficients(n):
    size = 65536
    theta = np.pi*(np.arange(size)+.5)/size
    a = dct(phi(n*n*np.sin(theta/2)**2), type=2)/size
    a[0] *= .5
    return a


def projection(joint, axis):
    # Isometric coordinates, multiplying by sqrt(law) before projection.
    p = joint**.5
    z = p / np.sqrt(joint.sum(axis=axis, keepdims=True))
    group = np.indices(p.shape)[1-axis].ravel()
    return np.outer(z.ravel(), z.ravel()) * (group[:, None] == group)


def frob(x, y):
    return np.sum(x*y)


def test_joint(n, joint, y):
    a, b = projection(joint, 1), projection(joint, 0)
    ident = np.eye(a.shape[0])
    w = (2*a-ident) @ (2*b-ident)
    k = a @ b @ a
    assert np.allclose(w.T @ w, ident)
    assert np.allclose((a @ w) @ a, 2*k-a)
    vals, vecs = np.linalg.eigh(k)
    assert np.all(vals >= -1e-12) and np.all(vals <= 1+1e-12)
    # Arbitrary row vectors, with a nontrivial, noncommuting label.
    u = (np.sqrt(joint[..., None])*y[:, None, :]).reshape(len(k), -1)
    assert abs(frob(u, u)-1) < 1e-11 and np.allclose(a @ u, u)
    mu = joint.sum(axis=1)
    lab = np.arange(len(y)) % 2
    block = (lab[:, None] == lab)*mu[None, :]
    avg = block @ y / block.sum(axis=1)[:, None]
    f = u - (np.sqrt(joint[..., None])*avg[:, None, :]).reshape(u.shape)
    v = frob(f, f)
    e = frob(u, u-k@u)
    assert np.isclose(e, np.linalg.norm(u-b@u)**2)
    mult = phi(n*n*(1-vals))
    exact = frob(vecs.T@f, mult[:, None]*(vecs.T@u))
    assert v-exact <= n*np.sqrt(.75*v*e)+1e-10
    coeffs = coefficients(n)
    assert np.abs(coeffs).sum() <= 7
    assert np.abs(coeffs) @ np.arange(len(coeffs)) <= 9*n
    eps = .0004/n
    d = 16*n
    wt = u.copy()
    noisy = u.copy()
    series = 0.
    pert = 0.
    for j in range(d+1):
        series += coeffs[j]*frob(f, wt)
        pert += coeffs[j]*frob(f, noisy)
        wt = w @ wt
        noisy = (1-eps)*(w @ noisy)
    err = 2.5*(n/d)**2
    assert abs(exact-series) <= np.sqrt(v)*err+1e-9
    assert abs(pert-series) <= np.sqrt(v)*9*n*eps+1e-9
    assert 2*v <= 4*max(pert, 0)+2*(n*np.sqrt(.75*e)+err+9*n*eps)**2+1e-9
    # An independent resolution check on an entire interval, up to quadrature.
    theta = np.linspace(0, np.pi, 1001)
    approx = np.polynomial.chebyshev.chebval(np.cos(theta), coeffs[:d+1])
    assert np.max(np.abs(approx-phi(n*n*np.sin(theta/2)**2))) <= err
    return abs(exact-series)


ys = np.logspace(-8, 6, 400)
for b in [1.1, 2., 5., 9.]:
    assert np.all(1-phi(ys) <= .75*ys+1e-14)
    assert np.all(phi(ys) >= phi(b*ys)-1e-14)
    assert np.all(phi(ys)-phi(b*ys) <= (1-1/b)*phi(ys)+1e-14)
rng = np.random.default_rng(62381)
errors = []
for n in [1, 3, 10, 32, 67]:
    joint = rng.random((5, 4))
    y = rng.random((5, 3))
    errors.append(test_joint(n, joint/joint.sum(), y/np.linalg.norm(y, axis=1)[:, None]))
print("Conditional reflections, mixed labels and perturbation bounds passed.")
print("Largest finite return error below 0.0001:", max(errors) < .0001)
assert max(errors) < .0001

# Exact sign-chain conditional check by aggregating over two neighbors.
for m in [2, 5, 20, 100]:
    rho = np.exp(-1/m)
    step = np.array([[1+rho, 1-rho], [1-rho, 1+rho]])/2
    weight = np.linalg.matrix_power(step, 2*m-2)
    joint = np.array([[step[j,i]*step[i,k]*weight[k,j]
                       for j in range(2) for k in range(2)] for i in range(2)])
    joint /= joint.sum()
    a, b = projection(joint, 1), projection(joint, 0)
    sign = (joint**.5 * np.array([[-1.], [1.]])).ravel()
    gap = (1-rho**2)*(1-rho**(2*m))/((1+rho**2)*(1+rho**(2*m)))
    assert np.allclose(a @ b @ a @ sign, (1-gap)*sign)
for m in (10**4, 10**8, 10**12):
    gap = np.tanh(1.)*np.tanh(1/m)
    slow, matched, late = [float(phi(m**(2*a)*gap)) for a in (.25, .50, .75)]
    print(f"m={m}: early {slow:.6f}, square-root {matched:.6f}, late {late:.6f}")
assert slow > .99999 and late < .0001
