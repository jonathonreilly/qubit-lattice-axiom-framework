"""LC291 finite diagnostics. Run python3 labels291.py with NumPy."""
from itertools import product
from math import exp, sqrt, tanh, log, atanh, pi
import numpy as np


def maximum(matrix):
    return np.linalg.eigvalsh((matrix + matrix.T) / 2)[-1]


def normalized(joint):
    return joint / np.sqrt(joint.sum(axis=0)[None, :] * joint.sum(axis=1)[:, None])


def finite_chain():
    # Two close pairs of directions, two separated clusters and a rare atom.
    eps, beta = 0.4, 4.0
    angles = np.array([0., .015, pi, pi + .015, pi / 2])
    links = np.array([np.cos(angles), np.sin(angles)]).T
    dots = links @ links.T
    b = np.array([1., .7, .8, 1.05, 1.e-15])
    states = list(product(range(len(b)), repeat=2))
    labels = {x: i for i, x in enumerate(states)}
    n = len(states)
    table = np.array([b[x] * b[y] * exp(.2 * dots[x, y]) for x, y in states])
    gram = np.array([[dots[i, k] + dots[j, l] for i, j in states]
                     for k, l in states])
    pair = np.outer(table, table) * np.exp(beta * gram)
    pair /= pair.sum()
    P = normalized(pair)
    eye = np.eye(n)
    A, B, bad = eye, eye, eye
    for move in range(2):
        joint = np.zeros((n, n))
        for i, x in enumerate(states):
            for j, y in enumerate(states):
                left = y[:move] + x[move:]
                right = y[:move+1] + x[move+1:]
                joint[labels[right], labels[left]] += pair[j, i]
        C = normalized(joint)
        U, wrong = np.zeros_like(C), np.zeros_like(C)
        for w in range(5):
            idx = [i for i, x in enumerate(states) if x[1-move] == w]
            ix = np.ix_(idx, idx)
            cell = joint[ix]
            mu = cell.sum(axis=0) / cell.sum()
            assert mu[-1] < eps**2 * exp(-4*beta) / 8
            laws = cell / cell.sum(axis=0)[None, :]
            for i in (0, 2):
                diff = laws[:, i] - laws[:, i+1]
                J = diff @ (np.log(laws[:, i]) - np.log(laws[:, i+1]))
                assert -1.e-14 <= J <= eps**2 / 4
            obs = np.array([[1., 1., 0., 0., 0.], [0., 0., 1., 1., 0.]])
            obs[:, -1] = (obs @ mu) / (1-mu[-1])
            Q = normalized(obs * mu[None, :])
            U[ix] = Q.T @ Q
            wrong[ix] = np.outer(np.sqrt(mu), np.sqrt(mu))
        residual = C @ (eye-U) @ C.T - eps**2*(eye-C @ C.T)
        assert maximum(residual) < 2.e-12
        assert maximum((eye-U) - (1+eps)**2 * (eye-C.T @ C)) < 2.e-12
        assert maximum(C @ (eye-wrong) @ C.T - eps**2*(eye-C @ C.T)) > .3
        A, B, bad = C @ A, C @ U @ B, C @ wrong @ bad
    assert np.max(np.abs(A-P)) < 3.e-14
    const = np.sqrt(pair.sum(axis=0))
    assert max(np.linalg.norm(mat @ const - const) for mat in (B, B.T)) < 2.e-13
    lo = (sqrt(1+eps**2)-eps)**2
    hi = (sqrt(1+2*eps**2)+eps)**2
    assert maximum(lo*(eye-bad.T @ bad)-(eye-A.T @ A)) > .1
    for k in (1, 2, 7, 53, 301):
        X, Y = np.linalg.matrix_power(A, k), np.linalg.matrix_power(B, k)
        loss, proxy = eye-X.T @ X, eye-Y.T @ Y
        block = np.block([[eps*proxy, X.T-Y.T], [X-Y, eps*(eye-X @ X.T)]])
        assert maximum(-block) < 1.e-11
        assert maximum(lo*proxy-loss) < 1.e-11
        assert maximum(loss-hi*proxy) < 1.e-11
    print("Nonproduct traversal, conditional random erasure and norm comparisons passed")


def scalar_controls():
    for t in np.geomspace(1.e-5, 1.e5, 111):
        # Integral on [0,1]^2, evaluated from the fourth-degree primitive.
        if t <= 1:
            phi = 1 - .75*t + t*t/3 - t**3/16
        else:
            phi = (25/12 + log(t))/(4*t)
        theta = t/(1+t)
        assert theta/4 <= 1-phi <= 7*theta/4
    for m in (100, 10000, 1000000):
        beta = (11/(3*pi*pi))*log(m)
        for E in (1, 1/m):
            r = exp(-E/m)
            t = atanh(r)/(6*beta)
            assert 0 < t < 1 and abs(tanh(6*beta*t)-r) < 1.e-12
            loss = 1-r**(2*m)
            assert abs(loss - (1-exp(-2*E))) < 2.e-9
        for j in (1, 3, 17):
            z = m/(m+1)
            x = exp(-1/m)
            full = m*(1-x)/(1+m*(1-x))
            trunc = sum((1-z)*z**k*(1-x**k) for k in range(j))+z**j*(1-x**j)
            assert abs(full-trunc-full*(z*x)**j) < 1.e-12
    print("Quartic, geometric-tail and gapped/collapsing sign controls passed")


if __name__ == "__main__":
    finite_chain()
    scalar_controls()
