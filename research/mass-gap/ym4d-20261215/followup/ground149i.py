"""VG149i finite controls. No finite-dimensional test checks range failure."""

import cmath
from itertools import product
from math import cos, log, pi, sin
import os
import resource

import numpy as np


def links_and_faces(s, R, v):
    # Store only positive links. Find the staples by a scan of the spatial cube.
    ident = np.eye(2, dtype=complex)
    links = {}

    def step(a, i, sign=1):
        return tuple((x + sign*(k == i)) % s for k, x in enumerate(a))

    def add(a, i, sign, z):
        key = (a if sign == 1 else step(a, i, -1), i)
        assert key not in links
        links[key] = np.diag([z**sign, z**(-sign)])

    def edge(a, i, sign):
        key = (a if sign == 1 else step(a, i, -1), i)
        x = links.get(key, ident)
        return key, x if sign == 1 else np.linalg.inv(x)

    a = (0, 0, 0)
    b = step(a, 0)
    for sign, z in ((1, R), (-1, v)):
        add(a, 2, sign, z)
        add(b, 2, sign, 1/z)
        add(step(a, 2, sign), 0, 1, z)
    active = [(a, 0), (b, 1), (step(a, 1), 0), (a, 1)]
    assert len(links) == 6 and not set(active).intersection(links)
    paths = {key: [] for key in active}
    for site in product(range(s), repeat=3):
        for i, j in ((0, 1), (0, 2), (1, 2)):
            p = site
            face = []
            for k, sign in ((i, 1), (j, 1), (i, -1), (j, -1)):
                face.append((*edge(p, k, sign), sign))
                p = step(p, k, sign)
            hits = [j for j, (key, _, _) in enumerate(face) if key in paths]
            if len(hits) == 4:
                assert site == a
                continue
            if hits:
                j, = hits
                key, _, sign = face[j]
                rest = face[j+1:] + face[:j]
                mat = np.linalg.multi_dot([m for _, m, _ in rest])
                paths[key].append(np.linalg.inv(mat) if sign == 1 else mat)
    assert all(len(p) == 3 for p in paths.values())
    V = sum(paths[active[0]])
    assert np.allclose(V, np.diag([1+R**3+v**3, 1+R**-3+v**-3]))
    for key in active[1:]:
        assert max(np.linalg.norm(u, 2) for u in paths[key]) <= 1.001*max(R, abs(v), 1/abs(v))
        if v == 1/R:
            z = sum(paths[key])
            assert np.allclose(z, ident*np.trace(z)/2)
    return V


def annulus(R):
    # Direct support maximum over the two moduli, bounding both complex phases.
    for offset in (-0.015, 0., 0.015):
        x = -R/2*cmath.exp(1j*offset)
        root = cmath.sqrt(x*x-1)
        for theta in (0., 0.025, 0.052):
            u22 = x-root*cos(theta)
            u11 = x+root*cos(theta)
            base = (2*x + u22*R**3 + u11*R**-3).real
            assert base+abs(u22)*(.99*R)**3+abs(u11)*(2*R)**3 < 0
            for alpha in (-.02, 0., .02):
                v = .99*R*cmath.exp(1j*alpha)
                assert (base+(u22*v**3+u11*v**-3).real)/(2*R**4) < -.95
    # A narrower inner circle invalidates uniformity in the direction cap.
    x = -R/2
    root = (x*x-1)**.5
    z = root*cos(.052)
    v = -R**(-4/3)
    bad = 2*x+(x-z)*(R**3+v**3)+(x+z)*(R**-3+v**-3)
    if R >= 4096:
        assert bad > 0
    # Harmonic measure, boundary indicator of the arc [-.02,.02].
    ratio = 1.98*R*R
    ave = .02/pi*log(2)/log(ratio)
    width = sum(2*abs(sin(.02*k))/(pi*k)*(2**k-2.**-k)/(ratio**k-ratio**-k)
                for k in range(1, 10))
    assert width + 8*(2/ratio)**10 < ave/2


def reflection():
    # A seven-link open pair of Wilson squares with one shared plane link.
    # Real integration uses the order-four diagonal subgroup. Do the full
    # sum first and compare to independently contracting each half.
    unit = np.array([1, 1j, -1, -1j])
    values = [1., 1.7*cmath.exp(.2j), .91*cmath.exp(1j), 1.7]
    def weight(z):
        return np.exp(.55*(z+1/z-2)/2)
    def half(z):
        return np.array([np.mean([weight(a*b*c/u)*weight(z/a)*weight(z/b)*weight(z/c)
                                  for a, b, c in product(unit, repeat=3)]) for u in unit])
    k = np.array([half(z) for z in values])
    gram = (k*weight(unit)) @ k.conj().T / 4
    assert np.linalg.eigvalsh(gram).min() >= -1e-14
    assert np.max(abs(gram-gram.conj().T)) < 1e-14
    change = np.max(abs(gram-(k*weight(unit)) @ k.T / 4))
    print("Change without conjugation", float(change))
    assert change > 1e-4
    u, a, b, c, d, e, f = np.array(list(product(unit, repeat=7))).T
    base = weight(u)*weight(a*b*c/u)*weight(d*e*f/u)
    for i, z in enumerate(values):
        for j, w in enumerate(values):
            t = 1/complex(w).conjugate()
            direct = np.mean(base*weight(z/a)*weight(z/b)*weight(z/c)
                             *weight(t/d)*weight(t/e)*weight(t/f))
            assert abs(direct-gram[i, j]) < 2e-14


if __name__ == "__main__":
    assert __debug__ and os.getpriority(os.PRIO_PROCESS, 0) > 0
    assert os.environ["OPENBLAS_NUM_THREADS"] == os.environ["OMP_NUM_THREADS"] == "1"
    for s in (6, 8):
        for R in (4., 12.):
            for v in (1/R, R, .99*R*cmath.exp(.12j), -.5/R):
                links_and_faces(s, R, v)
    print("Spatial geometries", 16)
    for R in (64., 256., 4096., 8192.):
        annulus(R)
    print("Annulus directions", 36, "rejected inner radii", 2)
    reflection()
    print("Mirrored direct sums", 16, "rows per sum", 4**7)
    print("Peak process ru_maxrss", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
