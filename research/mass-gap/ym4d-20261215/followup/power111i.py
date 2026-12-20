"""Finite checks of IN111i and PW111i. Toy plane and Gaussian tests only."""

from fractions import Fraction
from itertools import combinations, product
from math import comb, pi
import os

import numpy as np
from scipy.special import ive, roots_genlaguerre

from check111i import close, memory


def boundary(length):
    pts = list(product(range(length), repeat=3))
    e = [(x, i) for x in pts for i in range(3) if x[i] < length-1]
    f = [(x, i, j) for x in pts for i, j in combinations(range(3), 2)
         if max(x[i], x[j]) < length-1]
    unit = np.eye(3, dtype=int)
    d = np.zeros((len(f), len(e)))
    for k, (x, i, j) in enumerate(f):
        loop = [(x, i), (tuple(x+unit[i]), j), (tuple(x+unit[j]), i), (x, j)]
        d[k, [e.index(a) for a in loop]] = [1, 1, -1, -1]
    inner = [k for k, (x, i) in enumerate(e)
             if all(0 < x[j] < length-1 for j in range(3) if j != i)]
    free = [k for k in inner if e[k][1] != 0 or e[k][0][0] == length-2]
    c = d[:, inner]
    k = d[:, free]
    assert c.shape[1]-k.shape[1] == (length-2)**3
    def projection(a, expected):
        left, values, _ = np.linalg.svd(a, full_matrices=False)
        assert values[expected-1] > 1e-2 and values[expected] < 1e-10
        return left[:, :expected] @ left[:, :expected].T

    p = projection(d, len(e)-len(pts)+1)
    close(p @ d, d)
    p0 = projection(c, len(free))
    rooted = k @ np.linalg.solve(k.T @ k, k.T)
    close(p0, rooted)
    close((p-p0) @ (p-p0), p-p0)
    # Compare an arbitrary deterministic boundary with the constrained normal equations.
    a = np.sin(1.23*np.arange(len(e)))
    f0 = d @ a
    a[inner] = 0
    predicted = (p-p0) @ f0
    independently = d @ a - k @ np.linalg.lstsq(k, d @ a, rcond=None)[0]
    close(predicted, independently)
    close(k.T @ predicted, 0)
    x = ((length-1)//2,)*3
    center = f.index((x, 0, 1))
    deficit = p[center, center] - p0[center, center]
    assert 0 < deficit < 1
    close(np.linalg.norm((p-p0)[center])**2, deficit)
    # The surface term cannot be omitted.
    assert np.linalg.norm(predicted) > 1
    return deficit


def plane():
    # Circle kernel with nonconstant frozen directions and positive return.
    x = 2*pi*(np.arange(13)+0.1)/13
    delta = np.subtract.outer(x, x)
    beta = 2.4
    b = (1+0.4*np.cos(x))/np.sqrt(beta)
    ret = np.exp(np.cos(delta)-1)
    gram = np.exp(beta*(np.cos(delta)-1))
    # Derivative jets of exp(log K), differentiated in the angle difference.
    jets = [gram]
    for j in range(18):
        jets.append(sum(comb(j, a)*jets[j-a]*beta*np.cos(delta+(a+1)*pi/2)
                        for a in range(j+1)))
    orders = np.arange(1, 80)
    for k in (1, 3, 5, 7, 9):
        mixed = (-1)**k * jets[2*k] * np.outer(b**k, b**k)
        direct = (mixed*ret).sum()
        fourier = 2*sum(ive(j, beta)*(float(j)**(2*k)) *
                        np.real((v := (b**k)*np.exp(1j*j*x)).conj() @ ret @ v)
                        for j in orders)
        assert direct > 0
        close(direct/fourier, 1, 3e-9)
        s = beta*b[:, None]*np.sin(delta)
        t = -s.T
        assert np.sum(gram*ret*(-s*t)**k) < 0
    print("Plane derivative jets vs Fourier, odd orders 1..9 and singleton sign passed")


def normalized():
    # Diagonalize each tilted radial pair, then compare all subproducts
    # with full tridiagonal precision, including the correlations through both ends.
    nodes, weights = roots_genlaguerre(60, 0.5)
    weights /= weights.sum()
    r = np.sqrt(2*nodes)
    sigmas = [0.4, 0.7, 0.54, 0.82, 0.7, 0.6]
    n = len(sigmas)
    steps = []
    for sig in sigmas:
        v = sig**2*np.outer(r, r)
        steps.append(np.exp(-sig**2*np.add.outer(nodes, nodes))*np.sinh(v)/v)
    l = [np.ones_like(r)]
    for t in steps:
        l.append((l[-1]*weights) @ t)
    right = [np.ones_like(r)]
    for t in steps[::-1]:
        right.append(t @ (right[-1]*weights))
    right.reverse()
    z = l[-1] @ weights
    u = []
    for j, t in enumerate(steps):
        joint = np.outer(l[j]*weights, right[j+1]*weights)*t/z
        mu, nu = joint.sum(axis=1), joint.sum(axis=0)
        u.append(joint/np.outer(np.sqrt(mu), np.sqrt(nu)))
        close(u[-1], t*np.sqrt(np.outer(weights*l[j]/right[j],
                                        weights*right[j+1]/l[j+1])))
    d = np.diff(np.eye(n+1), axis=0)
    q = np.eye(n+1)+d.T @ np.diag(np.square(sigmas)) @ d
    cov = np.linalg.inv(q)
    close(z, np.prod(np.linalg.eigvalsh(q))**(-1.5))
    for i in range(n):
        transfer = np.eye(len(r))
        for j in range(i+1, n+1):
            transfer = transfer @ u[j-1]
            sv = np.linalg.svd(transfer, compute_uv=False)
            rho = cov[i, j]/np.sqrt(cov[i, i]*cov[j, j])
            close(sv[:3], [1, rho**2, rho**4])
            assert np.linalg.norm(transfer)**2 <= q[i, i]**3
    assert np.linalg.norm(steps[0]*np.sqrt(np.outer(weights, weights)), 2) < 0.9
    print("All 21 radial subproducts vs inverse precision and determinant passed")


def powers():
    a = Fraction(1, 1000)
    b = Fraction(1, 32)
    eps = Fraction(1, 45)
    step = Fraction(1, 200)
    u = 3*a
    assert 27*b/2+3*u/2-Fraction(1, 2) < -Fraction(1, 16)
    assert 5*a/2+3*u/2-b < -eps
    assert 4*u+21*b/2+3*u/2-Fraction(1, 2) < -eps
    assert 4*a+3*step < eps
    assert step-3*a == Fraction(1, 500) > a
    print("Chart, mean, temporal chord, relative product and endpoint exponents passed")


if __name__ == "__main__":
    assert __debug__ and os.getpriority(os.PRIO_PROCESS, 0) >= 10
    for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                 "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
        assert os.environ[name] == "1"
    deficits = [boundary(length) for length in (4, 6, 8)]
    assert all(x > y for x, y in zip(deficits, deficits[1:]))
    print("Central face variance deficits, sides 4/6/8", *(f"{x:.8f}" for x in deficits))
    memory()
    for test in (plane, normalized, powers):
        test()
        memory()
    print("Finite diagnostics, peak RSS below 1.5 GB. No Wilson sampling.")
