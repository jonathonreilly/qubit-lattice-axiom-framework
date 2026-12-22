"""Conditional Wilson pair integral and finite tests of FE162i's denominator."""
import math
import os
import resource
from fractions import Fraction
from itertools import combinations, product

assert os.getpriority(os.PRIO_PROCESS, 0) >= 10
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS",
            "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    assert os.environ[key] == "1"
import numpy as np


def conditional_pair():
    # The ten other staples are identity. The eleventh face has half trace x.y.
    beta, a = 4., .86
    t = np.arange(1, 121)*math.pi/121
    w = (2/121)*np.sin(t)**2
    c = np.cos(t)
    s = np.sin(t)
    weights = w*np.exp(5*beta*(c-1))
    lo = np.outer(c, c) - np.outer(s, s)
    hi = np.outer(c, c) + np.outer(s, s)
    pair = (np.outer(weights, weights)/(beta*(hi-lo))
            * (np.exp(beta*(hi-1)) - np.exp(beta*(lo-1))))
    normal = np.sum(pair)
    # Integrate out y by rotating 5e_0+x to the north pole and using Haar moments.
    z = (beta**2/4)*(26+10*c)
    term = np.ones_like(z)
    series = term.copy()
    for k in range(1, 100):
        term *= z/(k*(k+1))
        series += term
    check = weights @ series * math.exp(-6*beta)
    assert abs(1-normal/check) < 1e-12
    cut = np.clip(math.cos(a/math.sqrt(beta)), lo, hi)
    tagged = (np.outer(weights, weights)/(beta*(hi-lo))
              * (np.exp(beta*(hi-1)) - np.exp(beta*(cut-1))))
    # Unary signs depending only on radii are bounded by conditioning on the two radii.
    bound = np.sum(abs(pair - 2*tagged))/normal
    assert 0 < bound < .95
    print("pair relative error", abs(1-normal/check), "radial bias bound at identity", bound)

    caps = np.array([[0., 1.2], [.6, 1.8]])
    dist = abs(caps[0, :, None] - caps[1, None, :])
    assert np.min(abs(dist-1)) > .1
    mask = np.where(dist < 1, -1, 1)
    signs = list(product((-1, 1), repeat=2))
    best = max(abs(np.sum(mask*np.outer(x, y))) for x, y in product(signs, repeat=2))
    assert best == 2
    assert max(abs(mask[0] @ x) for x in signs) == 2
    print("switch best", best, "of 4, first row alone 2 of 2")


def faces():
    # Enumerate distinct elementary squares on a periodic four-dimensional box.
    size = 5

    def shift(p, i):
        q = list(p)
        q[i] = (q[i]+1) % size
        return tuple(q)

    links = {}
    for p in product(range(size), repeat=4):
        for i, j in combinations(range(4), 2):
            face = {(p, i), (p, j), (shift(p, j), i), (shift(p, i), j)}
            for e in face:
                links.setdefault(e, set()).add((p, i, j))
    assert all(len(s) == 6 for s in links.values())
    for p in product(range(size), repeat=4):
        for i, j in combinations(range(4), 2):
            assert links[p, i] & links[p, j] == {(p, i, j)}
            assert len(links[p, i] | links[p, j]) == 11
    print("checked faces", size**4*6, "links", len(links))


def martingale():
    # Two Ising arms meet at one visible root. Each conditional path uses fields.
    # This is a separator identity test only, outside the SU(2) specification.
    n, beta = 7, .45
    field = np.linspace(.21, -.42, n)
    field[-1] = -3.9
    paths = np.array(list(product((-1., 1.), repeat=n+1)))
    raw = np.exp(beta*np.sum(paths[:, :-1]*paths[:, 1:], axis=1) + paths[:, 1:] @ field)
    root = np.array([.43, .57])
    x, mass = np.polynomial.hermite.hermgauss(144)
    x *= math.sqrt(2)
    mass /= math.sqrt(math.pi)
    f = np.zeros((len(paths), n))
    score = np.zeros_like(f)
    for i in range(1, n+1):
        # Calculate the posterior directly from the suffix with the crossed edge removed.
        suffix = np.array(list(product((-1., 1.), repeat=n+1-i)))
        weights = np.exp(beta*np.sum(suffix[:, :-1]*suffix[:, 1:], axis=1)
                         + suffix @ field[i-1:])
        for left, right in product((-1., 1.), repeat=2):
            display = x + math.sqrt(beta)*(left+right)
            z = weights[:, None]*np.exp(math.sqrt(beta)*np.outer(suffix[:, 0], display))
            posterior = z[suffix[:, -1] > 0].sum(axis=0)/z.sum(axis=0)
            keep = (paths[:, i-1] == left) & (paths[:, i] == right)
            f[keep, i-1] = posterior @ mass
            score[keep, i-1] = posterior @ (mass*x)
    w = np.arange(1, n+1, dtype=float)**2
    w /= np.sum(w)
    ratios = []
    check = []
    truth = []
    wrong = []
    for b in (-1, 1):
        prob = raw*(paths[:, 0] == b)
        prob /= np.sum(prob)
        p = prob @ (paths[:, -1] > 0)
        assert np.max(abs(prob @ f-p)) < 1e-14
        for k in range(n-1):
            ratios.append(prob @ (np.sum(score[:, k+1:]**2, axis=1)/f[:, k]))
        pred = f @ w
        check.append((prob @ pred)**2)
        truth.append(p*p)
        wrong.append(prob @ (pred**2))
        energy = prob @ (np.sum((w*score)**2, axis=1)/pred)
        assert energy <= 48/n**2
    assert max(ratios) <= 1
    print("conditional reciprocal sums max", max(ratios))

    def tilted(values):
        return root*values/(root @ values)

    err = np.max(abs(tilted(check)-tilted(truth)))
    bad = np.max(abs(tilted(wrong)-tilted(truth)))
    assert err < 1e-12 and bad > 1e-6
    print("two-arm error", err, "one arm squared", bad)

    tiny = Fraction(1, 10**9)
    values = (tiny, 1-tiny)
    mid = sum(values)/2
    var = sum((v-mid)**2 for v in values)/2
    assert var/mid < 1
    after = sum((v-mid)**2/v for v in values)/2
    assert after > 10**8
    print("reciprocal before and after jump", float(var/mid), float(after))


if __name__ == "__main__":
    conditional_pair()
    faces()
    martingale()
    print("peak bytes", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
