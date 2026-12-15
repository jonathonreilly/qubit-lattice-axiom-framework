"""Cohomology and correction controls for winding7. Standard library."""
from itertools import product
from math import sqrt, exp

beta = 10000
eta = 16/10**10+(2*exp(-beta/32))**(1/6)
assert 2*24**2*sqrt(eta) < 1/3
print("geometric ratio upper bound %.8f" % (2*24**2*sqrt(eta)))

n = 12
axes = range(3)
sites = list(product(range(n), repeat=3))
def step(x, i, amount):
    y = list(x)
    y[i] = (y[i]+amount) % n
    return tuple(y)


def boundary(edges):
    ans = set()
    for x, i in edges:
        for j in axes:
            if i == j:
                continue
            a, b = sorted([i, j])
            ans ^= {(x, a, b), (step(x, j, -1), a, b)}
    return ans


def periods(flat):
    assert not boundary(flat)
    result = []
    for i in axes:
        counts = {}
        for x, k in flat:
            if i == k:
                y = x[:i]+x[i+1:]
                counts[y] = counts.get(y, 0)^1
        assert sum(counts.values()) in (0, n*n)
        result.append(sum(counts.values())//(n*n))
    return tuple(result)


def gradient(x):
    return {(x, i) for i in axes} | {(step(x, i, -1), i) for i in axes}


def twist(bits):
    return {(x, i) for x in sites for i in axes if x[i] == 0 and bits[i]}


# A dual loop wrapping in direction 2 has odd flux through a 01 torus.
# No single component is exact. Together they bound a dual strip.
a, b = 2, 8
loops = [{((k, 0, z), 0, 1) for z in range(n)} for k in (a, b)]
strip = {((k, 0, z), 1) for k in range(a+1, b+1) for z in range(n)}
assert boundary(strip) == loops[0] ^ loops[1]
assert all(sum(x[2] == 0 for x, _, _ in f) == 1 for f in loops)
# Both representatives attain n. An odd flux needs a face in each z plane.
assert len(loops[0]) == len(loops[1]) == n
print("two winding components, equal minimal weights", n, n)

edge = {((0, 0, 0), 0)}
d = boundary(edge)
assert len(d) == 4
# Split a dual square into two pairs of opposite edges.
# The four endpoints require at least two edges, so either is minimal.
r0 = {f for f in d if f[2] == 1}
assert len(r0) == len(d ^ r0) == 2
def decode(s):
    r = r0 ^ boundary(s)
    e = r ^ r0
    assert e == d or not e
    c = edge if e else set()
    return periods(s ^ c)


for bits in product((0, 1), repeat=3):
    for x in ((0, 0, 0), (11, 11, 11), (5, 6, 7)):
        s1, s2 = twist(bits), twist(bits)^gradient(x)^edge
        assert decode(s1) == decode(s2) == bits
        assert periods(s1^s2^edge) == (0, 0, 0)
        assert decode(s1^edge) == decode(s2^edge) == bits
        # An uncorrected line through the changed link does flip.
        def line(s):
            return sum(((k, 0, 0), 0) in s for k in range(n)) % 2
        assert line(s1) != line(s1^edge)
print("24 label-preserving switches with an unstable bare line passed")
