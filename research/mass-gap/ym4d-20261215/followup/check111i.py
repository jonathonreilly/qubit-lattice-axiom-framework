"""Finite algebra checks for CT111i, ST111i, VS111i, with negative controls."""

from itertools import combinations, product
from math import asinh, exp, log, pi, sin, sqrt
import os
import resource
import sys

import numpy as np
from scipy.special import ive, roots_genlaguerre


def memory():
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert rss * (1 if sys.platform == "darwin" else 1024) < 1_500_000_000


def close(a, b, tol=1e-10):
    err = np.max(np.abs(np.asarray(a) - np.asarray(b)))
    assert err < tol, err


def logdet_spd(matrix):
    factor = np.linalg.cholesky(matrix)
    close(factor @ factor.T, matrix)
    return 2*np.log(factor.diagonal()).sum()


def cube(length):
    vertices = list(product(range(length), repeat=3))
    directions = np.eye(3, dtype=int)

    def step(x, i):
        return tuple(directions[i] + x)

    edges = [(x, i) for x in vertices for i in range(3) if x[i] < length-1]
    faces = [(x, i, j) for x in vertices for i, j in combinations(range(3), 2)
             if max(x[i], x[j]) < length-1]
    incidence = np.zeros((len(edges), len(vertices)))
    curl = np.zeros((len(faces), len(edges)))
    for a, (x, i) in enumerate(edges):
        incidence[a, [vertices.index(x), vertices.index(step(x, i))]] = [-1, 1]
    for b, (x, i, j) in enumerate(faces):
        boundary = [(x, i), (step(x, i), j), (step(x, j), i), (x, j)]
        curl[b, [edges.index(e) for e in boundary]] = [1, 1, -1, -1]
    close(curl @ incidence, 0)
    singular = np.linalg.svd(curl, compute_uv=False)
    active = singular[singular > 1e-9]
    assert len(active) == len(edges)-len(vertices)+1
    close(active[-1], 2*sqrt(2)*sin(pi/(2*length)))
    if length > 4:
        return
    # Tree coordinates converted to a basis of integral circulations.
    tree = [edges.index((tuple(np.subtract(x, directions[i])), i))
            for x in vertices[1:] for i in [max(j for j in range(3) if x[j])]]
    chords = sorted(set(range(len(edges)))-set(tree))
    d = incidence[:, 1:]
    close(np.triu(d[tree]), np.eye(len(tree)))
    cycles = np.eye(len(edges))[chords]
    cycles[:, tree] = -np.linalg.solve(d[tree].T, d[chords].T).T
    close(cycles @ d, 0)
    gram = cycles @ cycles.T
    a = np.cos(0.73*np.arange(len(edges)*3)).reshape(-1, 3)
    z = cycles @ a
    cost = np.sum(z * np.linalg.solve(gram, z))
    cost2 = np.linalg.norm(a - d @ np.linalg.lstsq(d, a, rcond=None)[0])**2
    close(cost, cost2)
    close(logdet_spd(gram), logdet_spd(d.T @ d))
    assert np.linalg.norm(z)**2 > cost + 1e-2
    if length == 2:
        close(exp(logdet_spd(gram)), 384)


def square():
    # Integrate one square by SU(2) characters, independently of tree linearization.
    # The measure on the scaled incoming radii here is the limiting Gaussian one.
    points, mass = roots_genlaguerre(48, 0.5)
    mass /= mass.sum()
    r = np.sqrt(4*points/3)
    weights = np.sqrt(np.outer(mass, mass))
    v = np.outer(r, r)/4
    kernel = np.exp(-np.add.outer(r*r, r*r)/8) * np.sinh(v)/v
    eigen = np.linalg.eigvalsh(weights*kernel)[::-1]
    w = sqrt(1+4/6)
    q = (w-1)/(w+1)
    close(eigen[:4], (2/(w+1))**3*q**(2*np.arange(4)))
    assert abs(eigen[1]/eigen[0]-q) > 0.08
    errors = []
    for beta in (64, 256, 1024, 4096, 16384):
        theta = r/sqrt(beta)
        indices = np.arange(1, 20*int(sqrt(beta))+1)
        b = 2*ive(1, beta)/beta
        c = ive(indices, beta)/ive(1, beta)
        features = np.sin(np.outer(theta, indices))/np.sin(theta[:, None])
        truncated = 8*b * ((features*c**4) @ features.T)
        errors.append(np.linalg.norm(weights*(truncated-kernel)))
    assert all(y < 0.3*x for x, y in zip(errors, errors[1:]))
    print("Square projected ratio %.9f, unprojected %.9f" % (q*q, q))
    print("Character errors, beta=64 through 16384 by factors of four",
          *(f"{x:.7g}" for x in errors))
    assert errors[-1] < 1e-4


def product_check():
    # Time-dependent two-dimensional quadratic forms with no common eigenbasis.
    steps = []
    for j in range(11):
        t = 0.46*j
        rot = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])
        steps.append(rot @ np.diag([0.1, (1.3+0.7*np.cos(j))**2]) @ rot.T)
    assert np.linalg.norm(steps[0] @ steps[1] - steps[1] @ steps[0]) > 0.5
    size = len(steps)
    eye = np.eye(2)
    q = np.eye(2*(size+1))
    for j, w in enumerate(steps):
        incid = np.zeros((2, len(q)))
        incid[:, 2*j:2*j+4] = np.hstack([-eye, eye])
        q += incid.T @ w @ incid
    # Propagate the left message by two-dimensional elimination.
    h = k = mixed = steps[0]
    logdet = 0.0
    for w in steps[1:]:
        pivot = eye+k+w
        logdet += logdet_spd(pivot)
        h = h - mixed @ np.linalg.solve(pivot, mixed.T)
        mixed = mixed @ np.linalg.solve(pivot, w)
        k = w - w @ np.linalg.solve(pivot, w)
    ends = np.block([[eye+h, -mixed], [-mixed.T, eye+k]])
    ids = [0, 1, -2, -1]
    close(np.linalg.inv(ends), np.linalg.inv(q)[np.ix_(ids, ids)])
    close(logdet + logdet_spd(ends), logdet_spd(q))
    prec = q[2:-2, 2:-2]
    radii = np.array([np.arccosh(1+0.5/np.linalg.norm(w, 2)) for w in steps])
    eps = 1/(size+1)
    shift = np.exp(-np.r_[0, np.cumsum(radii[1:-1]*(1-eps))]).repeat(2)
    conj = (shift[:, None]*prec)/shift[None, :]
    assert np.linalg.eigvalsh((conj+conj.T)/2)[0] >= eps
    corner = np.linalg.inv(prec)[:2, -2:]
    close(steps[0] @ corner @ steps[-1], mixed)
    assert np.linalg.norm(corner, 2) <= (shift[-1]/shift[0])/eps
    # Uniform ring. Haar average of a colour twist vs the singlet trace.
    # Integrate by midpoint angles with density (1-cos angle)/pi.
    sig = 1.5
    r = (sqrt(1+4*sig**2)-1)/(sqrt(1+4*sig**2)+1)
    heats = []
    for n in (4, 8):
        nquad = 96
        tr = 0
        for j in range(nquad):
            a = (j+0.5)*pi/nquad
            o = np.array([[np.cos(a), np.sin(a), 0], [-np.sin(a), np.cos(a), 0], [0, 0, 1]])
            d = np.eye(3*n) - np.roll(np.eye(3*n), 3, axis=1)
            d[-3:, :3] = -o
            tr += (1-np.cos(a))/exp(0.5*logdet_spd(np.eye(3*n)+sig**2*d.T @ d))/nquad
        ground = (1-r)**3
        close(tr/ground**n, 1/(1-r**(2*n)))
        heats.append(tr)
    close(2*log(heats[0])-log(heats[1]), log((1+r**8)/(1-r**8)))
    print("Noncommuting elimination, inverse bound and Haar-twisted ring passed")


def blocks():
    # Exhaustive one-axis decisions with periodic wrap and both shavings.
    step = 3
    side = 59
    for origin in (0, side-1, 19):
        def interval(j):
            return {(origin+i+j*step) % side for i in range(2*step+1)}

        old = interval(0)
        for a in range(side):
            for b in range(2*step+1):
                target = {(a+i) % side for i in range(b+1)}
                direct = [j for j in (0, 1, -1) if target <= interval(j)]
                direct = direct[:1]
                expanded = [0] if target <= old else []
                for j in (-1, 1):
                    event = int(target <= interval(j))-int(target <= (interval(j) & old))
                    if event:
                        expanded.append(j)
                assert expanded == direct
    p = 2
    radius = p-1
    duration, step = 16*p, 20*p
    length = 2*step+1
    rate = 4*asinh(sqrt(2)*sin(pi/(2*length)))
    assert 3*log(3) < 3.49 < duration*rate
    assert duration*rate/2 < 3*log(3)
    # Cover walks changing directions, including sites near both allowed ends.
    for shift in (1, 3, 20, 31, 32, 33, 65, 101, 5000):
        path = np.zeros((12309, 3), dtype=int)
        for j in range(1, len(path)):
            path[j] = path[j-1]
            path[j, (j//shift) % 3] += (-1)**(j//(shift*3))
        endpoints = path + radius*(np.arange(path.size).reshape(path.shape) % 2)
        q = endpoints[:duration].min(axis=0)
        moves = 0
        for j in range(duration, len(path), duration):
            chunk = endpoints[j:j+duration]
            inc = (chunk.max(axis=0) > q+2*step).astype(int)-(chunk.min(axis=0) < q)
            q += inc*step
            moves += abs(inc).sum()
            assert np.all(chunk >= q) and np.all(chunk <= q+2*step)
        assert moves <= (len(path)+duration-1)//duration+4
    print("Block shavings, walks and wrap passed, T*rho >= %.6f at p=2 vs log(27) %.6f"
          % (duration*rate, log(27)))


if __name__ == "__main__":
    assert __debug__ and os.getpriority(os.PRIO_PROCESS, 0) >= 10
    for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
        assert os.environ[key] == "1"
    for side_length in (2, 3, 4, 5, 6):
        cube(side_length)
        memory()
    print("Open cube coexact spectra 2..6 and rooted vs cycle integration 2..4 passed")
    for test in (square, product_check, blocks):
        test()
        memory()
    print("Finite algebra and quadrature only. Peak RSS below 1.5 GB.")
