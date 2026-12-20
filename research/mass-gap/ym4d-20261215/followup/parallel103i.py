"""Finite checks of PS103i. Exact margins, periodic dual projection, synthetic transfers."""

import itertools as it
import math
import os
import resource
import sys
from fractions import Fraction as F

import numpy as np


def constants():
    unit = F(1, 10**9)

    def lower(x):
        y = math.isqrt(int(x/unit**2))*unit
        assert y*y <= x < (y+unit)**2
        return y

    a = lower(F(27, 64))
    t = 3*(1-lower(F(3, 5)))
    w = 9*(2*(lower(F(5, 3))+unit)-lower(F(7, 3))-1)-(t-3*unit)**2
    # Series for 2 atanh(1/3), tail bounded by a geometric series.
    log2 = sum(F(2, (2*k+1)*3**(2*k+1)) for k in range(10))+F(9, 4*21*3**21)
    assert log2 < F(693148, 10**6)
    limits = [F(k, 1000) for k in (43, 97, 263)]
    scores = []
    for d, b in enumerate((t, t*t+w/16, log2**3), 1):
        upper = b*(b-a**d)/a**(2*d)
        assert upper < limits[d-1]
        scores.append(math.ceil(upper*10**6))
    assert 2*(limits[0]*F(3, 2)+4*limits[1]) == F(905, 1000)
    assert 5*(2*limits[0]+limits[1]) < F(19, 20)
    assert 3*(limits[0]+limits[1])+limits[2] < F(19, 20)
    print("Rational upper bounds in millionths", *scores)


def projection(s):
    # Dual divergence on oriented plaquettes. Subtract the three harmonic modes.
    v = s**3
    sites = list(it.product(range(s), repeat=3))
    ids = {x: i for i, x in enumerate(sites)}

    def shift(i, axis):
        x = list(sites[i])
        x[axis] = (x[axis]+1) % s
        return ids[tuple(x)]

    div = np.zeros((v, 3*v))
    edges, vertices, pairs = [], [], []
    for k, z in it.product(range(3), range(v)):
        p = k*v+z
        i, j = (k+1) % 3, (k+2) % 3
        div[z, p] = -1
        div[z, k*v+shift(z, k)] = 1
        a, b = shift(z, i), shift(z, j)
        edges.append({(z, i), (z, j), (a, j), (b, i)})
        vertices.append({z, a, b, shift(a, j)})
        pairs.append([p, k*v+shift(z, k)])
    div = div[:-1]
    proj = np.eye(3*v)-div.T@np.linalg.solve(div@div.T, div)
    for k in range(3):
        proj[k*v:(k+1)*v, k*v:(k+1)*v] -= 1/v
    assert np.max(abs(proj@proj-proj)) < 1e-10
    assert abs(np.trace(proj)-2*(v-1)) < 1e-10
    assert all(vertices[i].isdisjoint(vertices[j]) for i, j in pairs)
    near = [{j for j, e in enumerate(edges) if j != i and e & f}
            for i, f in enumerate(edges)]
    assert all(len(n) == 12 for n in near)
    disjoint = [q for q in range(3*v) if vertices[0].isdisjoint(vertices[q])]
    common = max(len(near[0] & near[q]) for q in disjoint)
    smallest = proj[0, 0]-max(abs(proj[0, disjoint]))
    assert common <= 4 and smallest > .5-1e-11
    print("Dual projection side, disjoint partners, max common neighbors, min eigenvalue",
          s, len(disjoint), common, "%.7f" % smallest)

    def white(indices):
        gram = proj[np.ix_(indices, indices)]
        return np.linalg.inv(np.linalg.cholesky(gram))

    ratios = []
    for selected in ([0], pairs[0]):
        for choices, lam in (([[x] for pair in pairs for x in pair], proj[0, 0]),
                             (pairs, .5)):
            left = white(selected)@proj[selected, :]
            total = 0.
            for h in choices:
                cross = left[:, h]@white(h).T
                total += np.linalg.norm(cross, 2)**2
            ratios.append(total*lam/(2*len(selected)))
    assert max(ratios) <= 1+1e-10
    print("Canonical correlation sums divided by bounds", *("%.7f" % x for x in ratios))
    return proj[np.ix_([0, 1, 2], [0, 1, 2])]


def determinant(block):
    # Four steps on three stacked squares. Compare full and deleted rows.
    def det(a):
        # Compare Cholesky product with eigenvalues on these positive matrices.
        vals = np.linalg.eigvalsh(a)
        assert min(vals) > 1-1e-11
        d = np.prod(np.diag(np.linalg.cholesky(a)))**2
        assert abs(d/np.prod(vals)-1) < 1e-10
        return d

    b = 4
    c = np.kron(np.linalg.cholesky(block), np.eye(3))
    cases = 0
    for sizes in it.product(range(1, 4), repeat=b):
        rows = []
        for t, count in enumerate(sizes):
            for p in range(count):
                r = np.roll(np.eye(3), t+p, axis=0)
                mat = np.zeros((3, 9*b))
                u = (t+1) % b
                mat[:, 9*t:9*(t+1)] = c[3*p:3*p+3]
                mat[:, 9*u:9*(u+1)] = -r@c[3*p:3*p+3]
                rows.append(mat)
        a = np.vstack(rows)/2
        base = np.eye(len(a))
        full = base+a@a.T
        den = det(full)
        assert den <= (4/3)**len(a)*(1+1e-11)
        for t in range(b):
            x = a[:, 9*t:9*(t+1)]
            ratio = math.sqrt(den/det(full-x@x.T))
            assert 1-1e-12 <= ratio <= math.exp(np.sum(x*x)/2)*(1+1e-11)
            cases += 1
    print("Tilted marginal determinant checks", cases)


def inversion(weights):
    # Two bits per row, one feature kernel per bit. Exact trace ratios.
    def evaluate(word):
        m = np.eye(4, dtype=object)
        for h in word:
            a = [[w*(1 if (x ^ y) & h & 1 else 5)*(2 if (x ^ y) & h & 2 else 5)
                  for y in range(4)] for x, w in enumerate(weights)]
            m = m@np.asarray(a, dtype=object)
        return F(np.trace(m)**2, np.trace(m@m))

    words = list(it.product(range(4), repeat=4))
    values = [evaluate(w) for w in words]
    assert all(r == 1 for w, r in zip(words, values) if 0 in w)
    # Independent path: invert the complete Boolean table one wall at a time.
    inv = values.copy()
    for bit in range(8):
        mask = 1 << bit
        for i in range(256):
            if i & mask:
                inv[i] /= inv[i-mask]
    direct = math.prod(r**((-1)**sum(x != 3 for x in w))
                       for w, r in zip(words, values) if 0 not in w)
    assert inv[-1] == direct and values[-1] != 1
    return direct


if __name__ == "__main__":
    assert os.getpriority(os.PRIO_PROCESS, 0) >= 10
    assert os.environ["OPENBLAS_NUM_THREADS"] == os.environ["OMP_NUM_THREADS"] == "1"
    constants()
    determinant(projection(6))
    assert inversion([1, 1, 1, 1]) == 1
    assert inversion([4, 1, 1, 4]) != 1
    print("Full masks nonzero, signed pair cancels only for the independent control")
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert rss*(1 if sys.platform == "darwin" else 1024) < 1_500_000_000
