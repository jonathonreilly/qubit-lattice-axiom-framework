"""Sum a nonuniform sign chain over every configuration.

This compares conditional tables on two disjoint lists of sites.
Use an extra step past the last available even site as a control.
All expectations are exact. This is a check outside gauge theory.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod


def check(sites, bonds):
    n = len(sites)//2
    assert len(sites) == 2*n and n > 0 and sites == sorted(set(sites))
    assert 0 < sites[0] and sites[-1] < len(bonds)
    paths = list(product((-1, 1), repeat=len(bonds)+1))
    weights = [prod((1+t*x[i]*x[i+1])/2 for i, t in enumerate(bonds))/2 for x in paths]
    assert sum(weights) == 1 and min(weights) > 0

    def project(cols, values):
        keys = [tuple(x[i] for i in cols) for x in paths]
        mass, total = defaultdict(F), defaultdict(F)
        for key, p, v in zip(keys, weights, values, strict=True):
            mass[key] += p
            total[key] += p*v
        return [total[key]/mass[key] for key in keys]

    def reflect(cols, values):
        return [2*u-v for u, v in zip(project(cols, values), values, strict=True)]

    def sq(x):
        return sum(p*v*v for p, v in zip(weights, x, strict=True))

    def read(x):
        return sum(p*path[0]*v for p, path, v in zip(weights, paths, x, strict=True))

    even, odd = sites[::2], sites[1::2]
    probe = project([len(bonds)], [x[0] for x in paths])
    target = sq(probe)
    assert target == prod(bonds)**2
    w = [F()]*len(paths)
    for _ in range(n):
        w = [a+b/n for a, b in zip(w, probe, strict=True)]
        probe = reflect(odd, reflect(even, probe))
    g, h = project(even, w), project(odd, w)
    diff = [x-y for x, y in zip(g, h, strict=True)]
    assert read(g) == target and max(sq(g), sq(h), n*n*sq(diff)) <= target
    assert g == [-x for x in reversed(g)] and h == [-x for x in reversed(h)]
    assert read(project(even, probe)) != target
    print("sites", sites, "paths", len(paths), "agreement and extra-step control passed")


if __name__ == "__main__":
    for sites in ([1, 2], [1, 3, 4, 5], [1, 2, 3, 5, 6, 7, 8, 9]):
        for t in (F(1, 3), F(31, 32)):
            check(sites, [t if i % 3 else F(-3, 4) for i in range(sites[-1]+1)])
