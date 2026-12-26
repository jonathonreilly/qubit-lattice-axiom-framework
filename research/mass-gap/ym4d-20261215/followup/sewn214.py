"""Exact finite controls for SW214. This two-sign transfer is not Wilson data."""
from fractions import Fraction as F
from itertools import product
from math import prod

indices = range(4)
states = tuple(product((-1, 1), repeat=2))
psi = (3, 2, 2, 3)
z = sum(x*x for x in psi)
mu = tuple(F(x*x, z) for x in psi)
lam = 10*z
# Raw symmetric transfer. Its Perron vector is not constant.
raw = [[psi[i]*psi[j]*(10+2*s*u+t*v) for j, (u, v) in enumerate(states)]
       for i, (s, t) in enumerate(states)]
P = [[F(raw[i][j]*psi[j], lam*psi[i]) for j in indices] for i in indices]


def matrix(entry):
    return [[entry(i, j) for j in indices] for i in indices]


def times(a, b):
    return matrix(lambda i, j: sum(a[i][k]*b[k][j] for k in indices))


def word(*ms):
    a = ms[0]
    for b in ms[1:]:
        a = times(a, b)
    return a


def trace(a):
    return sum(a[i][i] for i in indices)


def adj(a):
    return matrix(lambda i, j: a[j][i]*mu[j]/mu[i])


def average(a, b):
    return matrix(lambda i, j: (a[i][j]+b[i][j])/2)


def mass(path):
    return mu[path[0]]*prod(P[i][j] for i, j in zip(path, path[1:]))


def observed(path, g):
    return tuple(states[x][g] for x in path)


def passage(g):
    # Open-law disintegration into wall likelihood and two endpoint marginals.
    readings = {}
    for path in product(indices, repeat=3):
        w = observed(path, g)
        x, y = path[0], path[-1]
        joint = readings.setdefault(w, matrix(lambda i, j: F(0)))
        joint[x][y] += mass(path)
    recombined = matrix(lambda i, j: F(0))
    ratios = {}
    for w, joint in readings.items():
        m = sum(map(sum, joint))
        left, right = list(map(sum, joint)), list(map(sum, zip(*joint)))
        for i in indices:
            for j in indices:
                v = left[i]*right[j]/m
                recombined[i][j] += v/mu[i]
                if joint[i][j]:
                    ratios[w, i, j] = v/joint[i][j]
    score = {p: ratios[observed(p, g), p[0], p[2]]
             for p in product(indices, repeat=3)}
    assert all(sum(row) == 1 for row in recombined)
    assert adj(recombined) == recombined
    assert min(score.values()) < 1 < max(score.values())
    return recombined, score


def run():
    assert all(sum(row) == 1 for row in P) and P == adj(P)
    assert all(sum(row[j]*psi[j] for j in indices) == lam*psi[i]
               for i, row in enumerate(raw))
    v, f = passage(0)
    w, g = passage(1)
    assert times(v, w) != times(w, v)
    # Full enumeration with raw transfer, no Perron weights at joins.
    den, num, erroneous = 0, F(0), 0
    for path in product(indices, repeat=8):
        cyclic = path+(path[0],)
        weight = prod(raw[i][j] for i, j in zip(cyclic, cyclic[1:]))
        den += weight
        num += weight*f[cyclic[:3]]*g[cyclic[2:5]]*g[cyclic[4:7]]*f[cyclic[6:9]]
        erroneous += weight*prod(mu[i] for i in path[::2])
    assert F(den, lam**8) == trace(word(*([P]*8)))
    assert num/lam**8 == trace(word(adj(v), adj(w), w, v))
    assert erroneous != den  # retaining endpoint probabilities twice breaks sewing
    assert min(f.values())**2*min(g.values())**2 <= num/den
    assert num/den <= max(f.values())**2*max(g.values())**2

    # Compute the positive map by recursion, then by explicit word choices.
    def step(c):
        return average(word(adj(v), c, v), word(adj(w), c, w))

    identity = matrix(lambda i, j: F(i == j))
    mixed = trace(step(step(identity)))
    by_words = sum(trace(word(adj(i), adj(j), j, i))
                   for i, j in product((v, w), repeat=2))/4
    shared = sum(trace(word(i, i, i, i)) for i in (v, w))/2
    mean = average(v, w)
    iid = trace(word(mean, mean, mean, mean))
    assert mixed == by_words and 1 < iid < mixed < shared

    # Two short observations, separated by one true step, measured directly.
    a, b, ab = {}, {}, {}
    for path in product(indices, repeat=6):
        x, y = observed(path[:3], 0), observed(path[-3:], 1)
        value = mass(path)
        a[x], b[y] = a.get(x, 0)+value, b.get(y, 0)+value
        ab[x, y] = ab.get((x, y), 0)+value
    observed_heat = sum(value**2/(a[x]*b[y]) for (x, y), value in ab.items())
    r = word(v, P, w)
    assert trace(times(adj(r), r)) <= observed_heat <= trace(times(P, P))
    print('Exact open/cyclic normalization, mixed words and short observations passed.')


if __name__ == '__main__':
    run()
