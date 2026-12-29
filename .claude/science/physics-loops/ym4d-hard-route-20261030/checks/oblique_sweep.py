"""Exact checks for the exchange argument on an open chain.

Enumerate the full probability space. Two walls also carry a binary
variable that changes the coupling on the following bond. The update
is computed by grouping states, including those extra variables.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod


def check(t):
    sites = len(t) + 1
    assert sites == 8
    bits = (1, 4)
    weight = {}
    for signs in product((-1, 1), repeat=sites):
        for h, k in product((0, 1), repeat=2):
            z = tuple((s, h if i == bits[0] else k if i == bits[1] else 0)
                      for i, s in enumerate(signs))
            weight[z] = F(1, 8) * prod(
                (1 + r * signs[i] * signs[i+1] / (1 + z[i][1])) / 2
                for i, r in enumerate(t))
    assert sum(weight.values()) == 1 and min(weight.values()) > 0

    def cond(x, p):
        total, mass = defaultdict(F), defaultdict(F)
        for z, w in weight.items():
            total[z[p::2]] += w * x[z]
            mass[z[p::2]] += w
        means = {key: u / mass[key] for key, u in total.items()}
        return {z: means[z[p::2]] for z in weight}

    def inner(x, y):
        return sum(w * x[z] * y[z] for z, w in weight.items())

    def reflect(i, z):
        return tuple((-s, b) for s, b in z[:i+1]) + z[i+1:]

    def rho(i, z):
        return weight[reflect(i, z)] / weight[z]

    def charge(z, length):
        return sum(abs(1 / rho(i, z) - rho(i, z)) for i in range(2*length))

    def difference(i, z, x):
        return (rho(2*i+1, z)*x[reflect(2*i+1, z)]
                - rho(2*i, z)*x[reflect(2*i, z)])

    def inspect(x, y, length):
        edges = [{z: difference(i, z, x) for z in weight} for i in range(length)]
        for i, e in enumerate(edges):
            assert inner(e, x) == 0
            assert all(inner(e, b) == 0 for b in edges[:i])
        flow = {z: 2*x[z] + sum(e[z] for e in edges) for z in weight}
        assert inner(flow, y) == 0
        assert inner(flow, flow) == 4*inner(x, x) + sum(inner(e, e) for e in edges)
        # Use the closed form from the bond couplings for the multiplier.
        width = {}
        tilted = {}
        signed = lower = F()
        for z, w in weight.items():
            bonds = (r/(1+z[i][1]) for i, r in enumerate(t[:2*length]))
            width[z] = sum(4*abs(u)/(1-u*u) for u in bonds)
            assert width[z] == charge(z, length)
            a = 2/(4+width[z])
            tilted[z] = a * flow[z]
            jumps = [1/rho(i, z) - rho(i, z) for i in range(2*length)]
            for j in range(length):
                assert (flow[reflect(2*j+1, z)] - flow[reflect(2*j, z)]
                        == x[z] * (jumps[2*j] + jumps[2*j+1]))
            signed += w * (a*x[z])**2 * (4 + sum(jumps))
            lower += w * x[z]**2 * 2*a
        assert inner(tilted, y) == 0
        assert inner(tilted, tilted) == signed <= lower == inner(tilted, x)
        assert lower <= inner(x, x) - inner(y, y)
        return width

    f = {z: (1 + z[4][1])*z[4][0] - F(2, 3)*z[0][0]*z[2][0]*z[4][0]
         for z in weight}
    x = f
    costs, moments = [], []
    for j in range(9):
        moments.append(inner(f, x))
        y = cond(x, 1)
        if j < 4:
            width = inspect(x, y, min(j+3, 4))
            costs.append(sum(w * x[z]**2 * max(0, ((2*j+4)*u - j*j)/(4+u))
                             for z, w in weight.items() for u in (width[z],)))
        x = cond(y, 0)
    for j, cost in enumerate(costs):
        assert (j+4)**2 * moments[2*j+2] <= j*j * moments[2*j] + 4*cost
    bill = sum(((j+1)**4 - j**4)*moments[j] for j in range(4))
    assert bill <= 16*(81*moments[0] + 4*sum((j+4)**2*r for j, r in enumerate(costs)))
    full = [{z: difference(i, z, f) for z in weight} for i in range(4)]
    assert sum(moments) <= moments[0] + sum(inner(e, e) for e in full)/4
    print(f"{len(weight)} configurations, {len(moments)} moments, t={tuple(map(str, t))}")


if __name__ == "__main__":
    for bonds in ([F(0)]*7, [F(2, 5)]*7,
                  [F(7, 8), F(-2, 3), F(1, 7), F(-7, 8), F(3, 4), F(0), F(1, 3)]):
        check(bonds)
