"""TP65. Tiny curl determinants and deterministic quadrature, no Wilson sampling."""

from itertools import product
from math import asinh, cos, exp, log, pi, sin, sqrt
import resource

import numpy as np


def rotation(axis, angle):
    matrix = np.eye(3)
    i, j = (axis+1) % 3, (axis+2) % 3
    matrix[i, i] = matrix[j, j] = cos(angle)
    matrix[i, j], matrix[j, i] = -sin(angle), sin(angle)
    return matrix


def determinant(side, steps, twist):
    sites = list(product(range(side), repeat=3))
    root = sites[0]
    edges = [(z, i) for z in sites for i in range(3) if z[i]+1 < side]
    # Direction 0 first in the axial tree. For the other test reverse the order.
    tree = {(z, i) for z, i in edges if sum(z[i+1:] if not twist else z[:i]) == 0}
    assert len(tree) == len(sites)-1
    cols = [(z, i) for z, i in edges if (z, i) not in tree] + [(z, 3) for z in sites[1:]]
    assert len(cols) == len(edges)
    pos = {key: k for k, key in enumerate(cols)}

    def move(z, i):
        return tuple(a + int(i == k) for k, a in enumerate(z))

    def add(face, t, z, i, coefficient):
        if (z, i) in pos:
            c = 3*((t % steps)*len(cols)+pos[z, i])
            face[:, c:c+3] += coefficient

    block = 3*steps*len(cols)
    ident = np.eye(3)
    winding = ident.copy()
    rows = []
    for t in range(steps):
        o = rotation(t % 3, (t+1)*0.37) if twist else ident
        winding = winding @ o
        for z, i in edges:
            y = move(z, i)
            for j in range(i+1, 4):
                a = np.zeros((3, block))
                if j < 3 and (z, j) not in edges:
                    continue
                add(a, t, z, i, ident)
                add(a, t, y, j, ident)
                if j == 3:
                    add(a, t+1, z, i, -o)
                else:
                    add(a, t, move(z, j), i, -ident)
                add(a, t, z, j, -ident)
                rows.append(a)
    curl = np.vstack(rows)
    gram = curl.T @ curl
    direct = 2*np.log(np.diag(np.linalg.cholesky(gram))).sum()
    spectral = 0.0
    modes = 0
    for j in sites:
        count = max(0, sum(a > 0 for a in j)-1)
        if count:
            modes += count
            omega = 2*asinh(sqrt(sum(sin(pi*a/(2*side))**2 for a in j)))
            r = exp(-steps*omega)
            spectral += count*(3*steps*omega + 2*log(np.linalg.det(ident - r*winding)))
    assert modes == len(edges) - len(sites) + 1
    assert abs(direct - spectral) < 1e-8
    if twist:
        assert np.linalg.norm(winding-ident) > 0.1
    print("side", side, "steps", steps, "twist", twist, "scalar modes", modes,
          "logdet direct and spectral", round(direct, 8), round(spectral, 8))
    return direct


def coefficients(b, n=180):
    # Scaled momentum octant, midpoint quadrature with q cutoff.
    width = min(pi*b, 36)/n
    q = (np.arange(n) + 0.5)*width
    w = np.sin(q/(2*b))**2
    plane = w[:, None] + w[None, :]
    heat = doubled = 0.0
    for a in w:
        r = np.exp(-2*b*np.arcsinh(np.sqrt(plane+a)))
        heat -= np.log1p(-r).sum()
        doubled += (np.log1p(r)-np.log1p(-r)).sum()
    scale = 6*(width/pi)**3
    return heat*scale, doubled*scale


if __name__ == "__main__":
    for side, steps in ((2, 4), (2, 7), (3, 4)):
        flat = determinant(side, steps, False)
        twisted = determinant(side, steps, True)
        assert twisted > flat
    for b in (4, 16, 64, 256):
        g, h = coefficients(b)
        print("B", b, "scaled Gaussian heat and doubled pressure", round(g, 7), round(h, 7))
    print("predicted limits", round(pi*pi/15, 7), round(pi*pi/8, 7))
    assert abs(g-pi*pi/15) < 0.001 and abs(h-pi*pi/8) < 0.001
    assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss < 1_900_000_000
    print("floating controls passed without certified errors")
