"""Finite diagnostics for BP232. No asymptotic Wilson inference."""
import itertools
import math

import numpy as np


def profile(u, v, w):
    return u*v/(w*u+(1-w)*v)


def optimize(u, v):
    # Convexity of reciprocal-affine terms. Include identical channels.
    a, b = 0., 1.
    for _ in range(58):
        w = (a+b)/2
        deriv = np.sum(u*v*(v-u)/(w*u+(1-w)*v)**2)
        if deriv < 0:
            a = w
        else:
            b = w
    return w, profile(u, v, w).sum()


def direct(p, law):
    """Joint output table when the second fill is independent given the pin."""
    mu = law @ p
    joint = p.T @ np.diag(law) @ p
    centered = (joint-np.outer(mu, mu))/np.sqrt(np.outer(mu, mu))
    return np.linalg.eigvalsh(centered)[-1]


def binary():
    p = np.array([[68, 9, 23], [7, 20, 73], [17, 48, 35], [28, 30, 42]])/100
    good = p[:3]
    delta = 1.
    common = np.array([0.40, 0.21, 0.39])
    b = np.sum(p*p/common, axis=1).max()
    for i, j in itertools.combinations(range(len(good)), 2):
        u, v = p[i], p[j]
        w, gap = optimize(u, v)
        delta = min(delta, gap)
        for r in [w, 0.07, 0.5, 0.86]:
            h = profile(u, v, r)
            d = direct(np.vstack([u, v]), np.array([r, 1-r]))
            assert abs(d + h.sum() - 1) < 2e-12
            assert np.sum(h*h/common) <= 2*b
            assert h.sum() >= gap - 2e-12
    # Evaluate the posterior exception probability at every output atom.
    for n in itertools.product((1, 2, 7), repeat=len(p)):
        law = np.array(n)/sum(n)
        alpha = np.max(law[-1]*p[-1]/(law@p))
        assert direct(p, law) <= 1-(1-alpha)*delta+1e-12
    print("smallest binary overlap", delta)


def rejection():
    # A small unconditional rejection probability cannot replace the conditional one.
    eta = 1.e-8
    law = np.array([0.999, 0.001])
    p = np.array([[1-eta, eta], [eta, 1-eta]])
    alpha = np.max(law[1]*p[1]/(law@p))
    d = direct(p, law)
    # The first pin alone is allowed. Its overlap with itself is one.
    assert law[1] < d < alpha
    print("unconditional rejection, return, conditional rejection", law[1], d, alpha)


def opposite_words():
    for j in (2, 4, 8):
        x = j**(-0.25)
        corner = np.array([1.])
        for _ in range(j):
            corner = np.kron(corner, [(1-x)/2, (1+x)/2])
        opposite = corner[::-1]
        affinity = np.sum(np.sqrt(corner*opposite))
        assert abs(affinity-(1-x*x)**(j/2)) < 1e-12
        half = profile(corner, opposite, .5).sum()
        assert half <= affinity
        print("dimension, ordinary norm, adversarial lower", j, x*x, 1-half)


def patch():
    for side in (4, 7, 13, 30):
        # First-direction marked links on second-direction plaquettes.
        # Two selected links in one elementary face would have adjacent bases.
        bases = set(itertools.product(range(0, side, 4), repeat=3))
        assert 64*len(bases) >= side**3
        for point in bases:
            for axis in range(3):
                nbr = list(point)
                nbr[axis] += 1
                assert tuple(nbr) not in bases
        # Every wall plaquette belongs to four distinct ambient unit four-cells.
        assert 3*side**2*(side+1) <= 6*side**3


if __name__ == "__main__":
    binary()
    rejection()
    opposite_words()
    patch()
