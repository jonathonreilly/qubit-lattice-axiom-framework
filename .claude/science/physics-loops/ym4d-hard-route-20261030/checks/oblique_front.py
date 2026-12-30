"""Two-sided estimation and finite propagation on a small Markov chain.

Site 0 stands for the source layer. At each site the first sign
transforms by reflection and the second sign sets the next coupling.
All sums below use the original path probabilities.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod


def check(bias):
    def bond(x, y):
        s, a = x
        t, c = y
        return (1 + bias*a*c)*(1 + (2+a)*s*t/F(4))/4

    states = tuple(product((-1, 1), repeat=2))
    mass = {z: prod(bond(x, y) for x, y in zip(z, z[1:]))/4
            for z in product(states, repeat=5)}
    assert min(mass.values()) > 0 and sum(mass.values()) == 1

    def project(g, sites):
        norm, sums = defaultdict(F), defaultdict(F)
        key = {z: tuple(z[i] for i in sites) for z in mass}
        for z, p in mass.items():
            norm[key[z]] += p
            sums[key[z]] += p*g[z]
        return {z: sums[key[z]]/norm[key[z]] for z in mass}

    def error(g, h):
        return sum(p*g[z]*(1-h[z])**2 for z, p in mass.items())

    start = {z: (2+z[0][1])**2 for z in mass}
    moved = project(project(start, (1, 3)), (0, 2, 4))
    for r in (1, 2):
        for s in range(r+1, 5):
            joint = defaultdict(F)
            for z, p in mass.items():
                joint[z[r], z[s]] += p
            q = {}
            for z in mass:
                u, a = z[r]
                x, y = joint[(u, a), z[s]], joint[(-u, a), z[s]]
                q[z] = (x-y)/(x+y)
            still = error(start, q)
            after = error(moved, q)
            assert (after == still) == (r == 2)
            h = {z: z[0][0]*z[4][0] - z[r][0]*z[s][0]/F(3) for z in mass}
            extra = sum(p*start[z]*(q[z]-h[z])**2 for z, p in mass.items())
            assert extra > 0 and error(start, h) == still + extra
            print(bias, r, s, still, after, extra)


if __name__ == "__main__":
    for coupling in (F(1, 2), F(-2, 3)):
        check(coupling)
