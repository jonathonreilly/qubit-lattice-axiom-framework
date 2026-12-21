"""Finite self-checks for BR136. No Wilson sampling or asymptotic inference."""
from itertools import product
from math import exp, log, pi, sqrt
import numpy as np


def same(x, y):
    assert np.allclose(x, y, atol=2e-12, rtol=2e-12), (x, y)


def midpoint_and_parity():
    # Nonconstant Perron vector so the actual trace divisor matters.
    v = np.arange(1., 3.)
    top = np.outer(v, v) / (v @ v)
    r = .63 * np.eye(2) + .37 * top
    n = 8
    powers = [np.linalg.matrix_power(r, k) for k in range(n + 1)]
    z = np.trace(powers[n])
    joint = np.zeros((16, 16))
    endpoints = np.zeros((2, 2, 2))
    for w in product(range(2), repeat=n):
        wt = np.prod([r[w[j - 1], w[j]] for j in range(n)])
        i, j = [sum(w[h + 2*k] << k for k in range(4)) for h in (0, 1)]
        joint[i, j] += wt
        endpoints[w[-2], w[2], w[0]] += wt
    same(joint.sum(), z)
    joint /= z
    endpoints /= z
    pe, po = joint.sum(axis=1), joint.sum(axis=0)
    g = np.arange(2.) - endpoints[:, :, 1].sum()
    k = powers[2]
    bridge = ((endpoints @ g)**2 / endpoints.sum(axis=2)).sum()
    hs = ((k @ np.diag(g) @ k)**2).sum()
    same(hs, z * bridge)
    assert abs(hs - bridge) > 1e-5
    s = z - 1
    assert hs <= 2 * sqrt(s) + s + s*s
    # A full parity sweep and all diagonal correlations.
    transition = (joint / pe[:, None]) @ (joint.T / po[:, None])
    same(pe @ transition, pe)
    f = g[np.arange(16) % 2]
    cov = [(pe * f) @ np.linalg.matrix_power(transition, t) @ f
           for t in range(13)]
    same(cov[1], ((joint.T @ f)**2 / po).sum())
    assert all(cov[j] > cov[j + 1] >= 0 for j in range(12))
    assert abs(cov[1] - cov[0]) > 1e-3  # Copying a midpoint draw.
    for t in range(1, 12):
        u = (pe * f) @ np.linalg.matrix_power(transition, (t+1)//2) @ np.sign(f)
        assert cov[t] >= u*u - 1e-12
    print("midpoint, parity", bridge, cov[1])


def denominators():
    # Atoms are (W, O, three-bit word). The two histories have different laws.
    joint = np.arange(1., 33.).reshape(2, 2, 8)
    joint[0, 1, :4] *= .001
    joint[1, 0, 6:] *= 9
    joint /= joint.sum()
    wo = joint.sum(axis=2)
    q = wo[:, :, None] / 8 * np.ones((1, 1, 8))
    total = wrong = good = bad = square = 0.
    mlast = joint.sum(axis=1) / q.sum(axis=1)
    for j in range(3):
        for w, o, pre in product(range(2), range(2), range(2**j)):
            size = 8 >> j
            i = pre * size
            window = slice(i, i + size)
            past = joint[w, o, window].sum()
            mixed = joint[w, :, window].sum()
            lp = past / q[w, o, window].sum()
            mp = mixed / q[w, :, window].sum()
            for bit in (0, 1):
                a = i + bit * (size//2)
                child = slice(a, a + size//2)
                sub = joint[w, o, child].sum()
                marginal = joint[w, :, child].sum()
                ref = q[w, o, child].sum()
                ln = sub / ref
                mn = marginal / q[w, :, child].sum()
                f, h = sub/past, marginal/mixed
                direct = past * (f-h)**2 / h
                transformed = ref*lp*mp/mn*((ln-lp)/lp - (mn-mp)/mp)**2
                same(direct, transformed)
                total += direct
                wrong += ref * lp/mn*((ln-lp)/lp - (mn-mp)/mp)**2
                increment = ref*((ln-lp)**2 + (mn-mp)**2)
                square += increment
                if all(.5 <= x <= 2 for x in (lp, mp, mn)):
                    assert transformed <= 64 * increment + 1e-14
                    good += direct
                else:
                    bad += direct
    same(square, (((joint/q - 1)**2 + (mlast[:, None, :] - 1)**2)*q).sum())
    assert good > 0 and bad > 0 and abs(wrong-total) > 1e-4
    print("prefix denominators", total, wrong, good, bad)


def angular_features():
    # A finite quadrature check of the feature construction. Integrate with
    # 2 sin^2(theta)/pi, not uniform angle. No asymptotic fit uses these values.
    theta = (np.arange(64) + .5) * (pi / 64)
    base = 2 * np.sin(theta)**2 / 64
    energy = 13 * (1 - np.cos(theta))
    p = np.exp(-np.outer(energy, [1., 1.5])) * base[:, None]
    p /= p.sum(axis=0)
    h = np.sqrt(p)
    graph = np.array([[.74, .26], [.26, .74]])
    t = h @ graph @ h.T
    gram = h.T @ h
    same(np.diag(gram), np.ones(2))
    assert 0 < gram[0, 1] < 1
    actual = np.trace(np.linalg.matrix_power(t, 8))
    same(actual, np.trace(np.linalg.matrix_power(gram @ graph, 8)))
    diagonal = np.trace(np.linalg.matrix_power(graph, 8))
    assert diagonal < actual
    assert np.linalg.eigvalsh(t)[-1] > 1
    print("angular features, incident-label weights", gram[0, 1], diagonal/actual)


def controls():
    # Verify binary formulas from direct transfer powers, including the
    # multiplicity and a hidden slow label.
    for n in (8, 32, 128):
        a = exp(-3*log(n)/n)
        p = np.array([[1+a, 1-a], [1-a, 1+a]]) / 2
        q = np.linalg.matrix_power(p, n//2)**2
        corr = (q[0, 0] - q[0, 1]) / q[0].sum()
        same(corr, 2*a**(n//2)/(1+a**n))
        same(q.sum(), 1 + n**-3)
        assert n**3 * log(q.sum()) > .99
        hidden = exp(-1/n**2)
        assert 2*hidden**(n//2)/(1+hidden**n) > .99
    assert (1 - sqrt(1-exp(-pi))) / 6 > 1/550
    print("binary and zero-deleted oscillator controls")


def tree_geometry():
    # Scaled-down geometry for combinatorics only. All root paths and
    # closings are checked directly on the corresponding cubical complex.
    s, b = 16, 2
    corners = list(product((4, 8), repeat=3))
    points = list(product(range(s), repeat=3))
    origin = (0, 0, 0)

    def shift(x, d, h):
        w = list(x)
        w[d] = (w[d]+h) % s
        return tuple(w)

    def inside(x, c):
        return all(0 <= u-v <= b for u, v in zip(x, c))

    parent, tree = {}, set()
    for x in points[1:]:
        d = next(d for d in range(3) if x[d])
        for c in corners:
            if x[0] == c[0] and inside(x, c) and x != c:
                d = 1 if x[1] > c[1] else 2
        p = shift(x, d, -1)
        assert p < x
        parent[x] = p
        tree.add((p, d))
    assert len(tree) == s**3-1
    for c in corners:
        x = c
        while x[0]:
            assert parent[x] == shift(x, 0, -1)
            x = parent[x]

    def close(initial, faces):
        # Propagate a supplied triple. This is independent of the stated
        # pivot order. A missing wrap cannot be created by this rule.
        present = set(initial)
        rest = list(faces)
        while True:
            start = len(present)
            left = []
            for face in rest:
                missing = face - present
                if len(missing) == 1:
                    present.update(missing)
                elif missing:
                    left.append(face)
            if len(present) == start:
                return present
            rest = left

    faces = [{(x, i), (x, j), (shift(x, i, 1), j), (shift(x, j, 1), i)}
             for x in points for i, j in ((0, 1), (0, 2), (1, 2))]
    current = set(tree)
    for c in corners:
        local = [f for f in faces
                 if all(inside(x, c) and inside(shift(x, d, 1), c)
                        for x, d in f)]
        updated = close(current, local)
        assert len(updated-current) == b*b*(2*b+3)
        current = updated
    seeds = [(shift(origin, d, -1), d) for d in range(3)]
    assert len(close(current.union(seeds), faces)) == 3*s**3
    assert len(close(current.union(seeds[:2]), faces)) < 3*s**3
    print("spanning tree, initial closings", len(tree), len(current-tree))


if __name__ == "__main__":
    midpoint_and_parity()
    denominators()
    angular_features()
    controls()
    tree_geometry()
