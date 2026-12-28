"""DE249. Finite exact selection and projection tests. No estimate on the gap."""
from fractions import Fraction as F
from itertools import product
from math import prod, exp, tanh, pi


def check(n):
    words = list(product((0, 1), repeat=n))
    prior = {0: F(1, 3), 1: F(2, 3)}
    # Use both unequal weights and a spatially varying orientation.
    p = lambda z, i, x: F(3 if x == (z ^ (i % 2)) else 1, 4)
    a = lambda z, i: F(1, 2 + (z + i) % 3)
    masses, records, allpins = {}, {}, {}
    for z, x, m in product(prior, words, words):
        prob = prior[z] * prod(a(z, i)/2 if drop else p(z, i, x[i])-a(z, i)/2
                               for i, drop in enumerate(m))
        y = tuple(None if drop else x[i] for i, drop in enumerate(m))
        masses[z, x] = masses.get((z, x), 0) + prob
        for data, key in [(records, y), (allpins, (y, z))]:
            d = data.setdefault(key, {})
            d[x] = d.get(x, 0) + prob
    assert sum(masses.values()) == 1
    for (z, x), mass in masses.items():
        assert mass == prior[z] * prod(p(z, i, xi) for i, xi in enumerate(x))
    for data in (records, allpins):
        for d in data.values():
            assert len(set(d.values())) == 1
            if len(d) > 1:
                assert sum(v*(-1)**sum(x) for x, v in d.items()) == 0
    def loss(group, f):
        return sum(sum(w*f[x]**2 for x, w in d.items()) -
                   sum(w*f[x] for x, w in d.items())**2/sum(d.values())
                   for d in group.values() if sum(d.values()))
    pins = {z: {x: masses[z, x] for x in words} for z in prior}
    for j in range(13):
        f = {x: F((i*j+7)**3 % 61-20) for i, x in enumerate(words)}
        assert loss(records, f) == loss(allpins, f) <= loss(pins, f)
    for z, d in pins.items():
        lhs = abs(sum(w*(-1)**sum(x) for x, w in d.items()))
        assert lhs <= prior[z] * prod(1-a(z, i) for i in range(n))


for size in range(1, 6):
    check(size)
# Compare conditioning on the exact mask with independent thinning.
plus, minus, common = F(3, 4), F(1, 4), F(1, 4)
assert (plus-common)/(plus+minus-2*common) == 1 != plus/(plus+minus)
for m in (32, 1024, 8192):
    g = 2*pi/m
    assert m*tanh(g/m) <= g
    assert m*tanh((1+g)/m) > .99
    assert exp(-g) > exp(-1-g)
print("DE249 exact masks, pin comparison, parity, selection failure and rates passed")
