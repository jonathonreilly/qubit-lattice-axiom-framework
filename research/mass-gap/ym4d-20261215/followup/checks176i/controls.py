"""Finite identity checks only. No check of Wilson scaling or of the mass gap."""

import itertools
from math import cos, exp, factorial, pi, sqrt

import numpy as np
from numpy.polynomial import Polynomial
from numpy.polynomial.hermite import hermgauss


def cyclic_coefficient():
    # Z/8 closure on the first factor. An interacting two-state second factor.
    states = list(itertools.product(range(8), (-1, 1)))
    theta, sign = np.array(states).T
    angle = theta * (pi / 4)
    a = np.cos(angle)
    d = 1 + 0.23 * sign
    x = angle[:, None] - angle
    equal = (sign[:, None] == sign)
    h = d[:, None] * d * np.exp(1.2 * (np.cos(x) + sign[:, None] * sign - 2))
    p = equal / 8
    q = p * (1 + 2 * np.cos(x) + 2 * np.cos(2 * x))
    seam = p @ h
    assert np.max(abs(q @ q - q)) < 1e-13
    da, db = a - a[:, None], sign - sign[:, None]

    def coefficient(project):
        terms = {(0, 0): seam}
        for step in range(3):
            nxt = {}
            for (i, j), old in terms.items():
                for r in range(3 - i if step < 2 else 1):
                    for s in range(3 - j if step else 1):
                        local = h * da**r * db**s / (factorial(r) * factorial(s))
                        idx = (i + r, j + s)
                        term = old @ project @ local @ project
                        nxt[idx] = nxt.get(idx, 0) + term
            terms = nxt
        return np.trace(terms[2, 2]) / np.trace(terms[0, 0])

    z = target = 0.0
    for i, j, k, l in itertools.product(range(len(a)), repeat=4):
        weight = h[i, j] * h[j, k] * h[k, l] * seam[l, i]
        z += weight
        target += weight * ((a[k] - a[i]) * (sign[l] - sign[j]))**2 / 4
    ref = target / z
    err = abs(coefficient(q) - ref)
    bad = abs(coefficient(p) - ref)
    assert err < 2e-12 and bad > 1e-4
    print("JP circle error and invariant-only error", err, bad)


def crossing():
    # Differentiate the two feature vectors directly and compare with contractions.
    beta = 2.1
    nodes = np.linspace(-1, 1, 9)
    f = Polynomial([0.3, 1, -0.7])
    h = np.exp(beta * np.outer(nodes, nodes))
    for degree in (2, 3):
        qs = [(f - f(x))**degree for x in nodes]
        b = np.zeros_like(h)
        for r in range(2 * degree + 1):
            m = np.stack([q.deriv(r)(nodes) for q in qs])
            b += m * m.T * (beta**(-r) / factorial(r))
        features = np.zeros((len(nodes), 55))
        for i, (x, q) in enumerate(zip(nodes, qs)):
            for n in range(features.shape[1]):
                features[i, n] = sqrt(beta**n / factorial(n)) * sum(
                    c * factorial(n) / factorial(n - r) * x**(n-r) / beta**r
                    for r, c in enumerate(q.coef) if r <= n)
        err = np.max(abs(features @ features.T - b * h))
        assert err < 1e-9
        print("JP feature error", degree, err)
    # Reusing one physical support need not preserve positivity with one copy of H.
    distance = nodes[:, None] - nodes
    one = 1 / beta - distance**2
    lo = np.linalg.eigvalsh(h * one**2)[0]
    assert lo < -1e-4
    print("JP reused-support negative eigenvalue", lo)


def fan():
    # Use exact one-band path marginals. Compare the canonical base connector.
    cost = 0.0
    for d in (1, 2, 4, 8):
        loads = {}
        for y, z, u, v, c in itertools.product(
                range(d), range(d), range(2*d), range(2*d), range(d)):
            edges = [(0, x, y, z) for x in range(c)]
            edges += [(1, c, b, z) for b in range(min(y, u), max(y, u))]
            edges += [(2, c, u, b) for b in range(min(z, v), max(z, v))]
            edges += [(0, x, u, v) for x in range(c, d)]
            assert len(edges) == len(set(edges)) and len(edges) <= 5 * d
            for e in edges:
                loads[e] = loads.get(e, 0) + 1
        mass = 4 * d**5
        assert max(loads.values()) / mass <= 1 / d**2
        part = sum((x / mass)**2 for x in loads.values())
        assert d * part < 5
        cost += part
    size = 2 * d
    bad = sum((i / size)**2 for i in range(1, size))
    assert cost < bad
    print("PR four dyadic bands and straight first connector", cost, bad)


def radial():
    # The S^3 class integral uses Gauss-Chebyshev quadrature of the second kind.
    beta = 8.0
    n = 256
    theta = pi * np.arange(1, n + 1) / (n + 1)
    x = np.cos(theta)
    wt = (2 / (n+1)) * np.sin(theta)**2
    ratios = []
    for degree in (1, 3, 5, 7, 9):
        chi = np.sin((degree + 1) * theta) / np.sin(theta)
        assert abs(wt @ chi**2 - 1) < 1e-12
        prob = wt * np.exp(beta * x) * chi
        lam = prob @ x / prob.sum()
        terms = [(beta/2)**(degree+2*j)/(factorial(j)*factorial(degree+j+1))
                 for j in range(48)]
        ref = sum((degree+2*j)*a for j, a in enumerate(terms)) / sum(terms) / beta
        assert abs(lam - ref) < 2e-10
        e = lam - (wt * np.exp(beta * x)) @ x / (wt @ np.exp(beta * x))
        k = degree * (degree + 2) / beta
        ratios.append((2 * e * k - 3 * e**2) / k)
    assert min(np.diff(ratios)) > 0
    print("CT flat-kernel adverse contact ratios", [round(x, 6) for x in ratios])

    # Duplicated one-step arm in an explicit two-component exponential mixture.
    beta = 1.3
    r = np.tanh(beta * x)
    pins = wt * np.cosh(beta * x)**2
    pins /= pins.sum()
    jhalf = pins @ (beta**2 * (1-x*x) * (1-r*r))
    same = -3 * beta * x * r + 2 * beta**2 * (1-x*x)
    ordinary = -3 * beta * x * r + beta**2 * (1-x*x) * (1+r*r)
    assert abs(pins @ ordinary) < 1e-12 and abs(pins @ same - jhalf) < 1e-12
    print("IN ordinary and duplicated means", pins @ ordinary, pins @ same)


def common_display():
    # Condition explicitly on the sum. Integrate the independent difference noise.
    nodes, weights = hermgauss(96)
    weights = weights / sqrt(pi)
    vals = np.array([-1.1, 0.2, 1.4])
    law = np.array([0.55, 0.15, 0.30])
    truth = np.array([0.1, 0.65, 0.88])
    m = law @ vals
    t = 0.24
    slope = 0.61

    def posterior(h, prior):
        p = prior * np.exp(-0.5*(h[:, None] - sqrt(t)*(vals - m))**2)
        return (p @ vals) / p.sum(axis=1)

    err = bad = 0.0
    for label in (truth, 1-truth):
        for obs in (-1.2, -0.1, 0.9):
            total = actual = check = uncorrected = 0.0
            for i, a in enumerate(vals):
                for j, c in enumerate(vals):
                    w = law[i]*label[i]*law[j]*exp(
                        -0.5*(obs-sqrt(t/2)*(a+c-2*m))**2)
                    diff = sqrt(t/2)*(a-c) + sqrt(2)*nodes
                    ha, hc = (obs+diff)/sqrt(2), (obs-diff)/sqrt(2)
                    pa, pc = posterior(ha, law), posterior(hc, law)
                    step = posterior(ha, law*label) - pa
                    rem = pa - pc - sqrt(t)*slope*(ha-hc)
                    total += w
                    actual += w*(a-c)
                    check += w*(weights @ (step + rem))
                    uncorrected += w*(weights @ step)
            target = actual*(1-t*slope)
            err = max(err, abs(target-check)/total)
            bad = max(bad, abs(target-uncorrected)/total)
    assert err < 1e-10 and bad > 1e-3
    print("OS projected error and omitted remainder error", err, bad)


def band_tail():
    # Direct 3D angular/radial integral for a point bump at unit time.
    mu, weight = np.polynomial.legendre.leggauss(40)
    r, dr = np.polynomial.legendre.leggauss(128)
    r, dr = 32 * (r+1), 32 * dr
    value = sum(w * (1-z*z) for z, w in zip(mu, weight)) * (
        dr @ (np.exp(-r)*r**3)) * 2*pi / (2*(2*pi)**3)
    assert abs(value - 1/pi**2) < 1e-12
    print("BP radial coefficient", value)


if __name__ == "__main__":
    cyclic_coefficient()
    crossing()
    fan()
    radial()
    common_display()
    band_tail()
