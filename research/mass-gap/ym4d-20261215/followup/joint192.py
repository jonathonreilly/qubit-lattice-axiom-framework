"""Finite tests for JM192, using the local lattice operations of AH192."""
import numpy as np
from staples192 import near, product, inv, smear, unit


def derivative(depths, perturbation):
    size = (10, 11, 3)
    m = max(depths)
    entries = np.sin(.381*np.arange(9*np.prod(size))).reshape((3,)+size+(3,))
    u0 = near(perturbation*entries)
    alpha = .14

    def observe(tangents):
        u = u0.copy()
        for k, v in zip((1, 3), tangents):
            idx = (0, 5, 5+k, 1)
            u[idx] = product(u[idx], near(v))
        vals = []
        for j in range(m+1):
            if j in depths:
                p = np.array([1., 0., 0., 0.])
                for q in u[0, :, 5, 1]:
                    p = product(p, q)
                vals.append(p)
            if j < m:
                u = smear(u, alpha)
        return np.stack([vals[0], vals[-1]])

    p = observe(np.zeros((2, 3)))
    jac = []
    h = 1e-5
    for v in np.eye(6).reshape(6, 2, 3):
        w = (observe(h*v) - observe(-h*v))/(2*h)
        jac.append(product(inv(p), w)[..., 1:].ravel())
    a = np.array(jac).T
    sv = np.linalg.svd(a, compute_uv=False)
    if depths == (1, 3):
        assert np.linalg.norm(a[:3, 3:]) < 1e-12
        if perturbation == 0:
            assert np.max(abs(a[:3, :3]-alpha*np.eye(3))) < 1e-9
            assert np.max(abs(a[3:, 3:]-alpha**3*np.eye(3))) < 1e-9
        assert sv[-1] > 1e-4
    else:
        assert sv[-1] < 1e-12
    print("depths", depths, "input scale", perturbation, "least singular", round(sv[-1], 7))


def balls():
    # Compare direct angular integration to the character antiderivative.
    z, w = np.polynomial.legendre.leggauss(80)
    for h in [.05, .25]:
        t = (1+z)*h/2
        prob = w*np.sin(t)**2
        prob /= prob.sum()
        cs = []
        for d in range(2, 65):
            val = prob @ (np.sin(d*t)/(d*np.sin(t)))
            exact = ((np.sin((d-1)*h)/(d-1) - np.sin((d+1)*h)/(d+1))
                     / (d*(h-np.sin(2*h)/2)))
            assert abs(exact-val) < 1e-11
            cs.append(abs(val))
        assert max(cs) < 1-.1*h*h
        print("radius", h, "tested loss/area", round((1-max(cs))/h**2, 6))
    # The independent product and a diagonal reuse have different first correlations.
    x = unit(np.array([2., 1., 2., -3.]))
    assert np.linalg.norm(product(x, inv(x)) - np.array([1., 0., 0., 0.])) < 1e-12


if __name__ == "__main__":
    derivative((1, 3), 0.)
    derivative((1, 3), .007)
    derivative((3, 3), .007)
    balls()
