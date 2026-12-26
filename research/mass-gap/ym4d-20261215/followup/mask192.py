"""MT192. Exact cyclic tag cancellation and a finite S^3 cubature check."""
from collections import defaultdict
from itertools import product
from math import exp, cos, sin, pi, prod, fsum, log, sqrt, asinh

import numpy as np


def info(table):
    # Keys are the pin and two observed rows. Weights need not be normalized.
    a, b, c = (defaultdict(int) for _ in range(3))
    for (i, j, k), w in table.items():
        a[i] += w
        b[i, j] += w
        c[i, k] += w
    return fsum(w*log(w*a[i]/(b[i, j]*c[i, k]))
                for (i, j, k), w in table.items())/sum(table.values())


def label_test():
    # One common shift by a residue digit at each vertex of a 4-cycle.
    # Edges 4+2*cos(theta) have conditional degree two at every vertex.
    weight = (6, 5, 3, 2, 3, 5)
    states = list(product(range(6), repeat=4))
    def density(s):
        return prod(weight[s[i]-s[i-1]] for i in range(4))
    full = defaultdict(int)
    for s in states:
        full[s[:3]] += density(s)
    exact = info(full)
    digits = list(product((0, 2, 4), repeat=4))
    totals, costs, masked = [], [], defaultdict(int)
    # Symmetry under relabeling digits reduces 6^4 rotations to 2^4.
    for tag in product(range(2), repeat=4):
        tab = defaultdict(int)
        for k in digits:
            w = density(tuple(x+y for x, y in zip(tag, k)))
            tab[k[:3]] += w
            masked[k[:3]] += w
        totals.append(sum(tab.values()))
        costs.append(info(tab))
    assert sum(totals) == sum(full.values()) and len(set(totals)) == 1
    assert abs(fsum(costs)/16-exact) < 1e-14 and exact > .01
    # A fixed angle at every site need not give the right value.
    assert abs(costs[0]-exact) > 1e-5
    # Also, a single shared private masking digit discloses all differences.
    # CMI of labels given pin label and all tags is then zero.
    assert all((s[2]-s[1]) % 6 == ((s[2]-k)-(s[1]-k)) % 6
               for k in (0, 2, 4) for s in states)
    print("exact cycle info", exact, "average", fsum(costs)/16,
          "fixed", costs[0], "shared mask", 0)


def cubature():
    # Uniform |z_1|^2 in Hopf coordinates, two equispaced phases.
    degree = 12
    n = degree+1
    x, w = np.polynomial.legendre.leggauss(1+degree//4)
    points, weights = [], []
    for z, p in zip((x+1)/2, w/2):
        for i, j in product(range(n), repeat=2):
            a, b = 2*pi*i/n, 2*pi*j/n
            points.append([sqrt(z)*cos(a), sqrt(z)*sin(a),
                           sqrt(1-z)*cos(b), sqrt(1-z)*sin(b)])
            weights.append(p/n**2)
    v, weights = np.array(points), np.array(weights)
    d = np.array([1., 3., -5., 2.])
    for vec in [d/np.linalg.norm(d), np.array([1., 0., 0., 0.])]:
        l = v @ vec
        z = 1.
        for k in range(1, degree+1):
            if k % 2 == 0:
                z *= (k-1)/(k+2)
            assert abs(weights @ (l**k)-(z if not k % 2 else 0)) < 1e-13
        # Exponential integral from the exact even moments on the sphere.
        for b in (1., 3., 7.):
            term = norm = 1.
            for k in range(1, 60):
                term *= b*b/(4*k*(k+1))
                norm += term
            loss = abs(weights @ np.exp(b*l)/norm-1)
            bound = 4*exp(sqrt(b*b+degree**2)-degree*asinh(degree/b))/norm
            assert loss < bound+1e-14
    print("S^3 degree", degree, "nodes", len(v), "final error", loss)


if __name__ == "__main__":
    label_test()
    cubature()
