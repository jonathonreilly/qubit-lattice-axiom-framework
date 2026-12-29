"""Small exact enumeration and rate checks for CO260, outside Wilson."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import exp, log

# Use sqrt(2) times the observable in the note to keep it integral.
f = (2, 1, -1, -2, -1, 1)
assert sum(f) == 0 and sum(x*x for x in f) == 12


def prediction(r, a):
    masses = defaultdict(int)
    moments = defaultdict(int)
    for x in range(6):
        for increments in product((-1, 0, 1), repeat=2*r):
            xs = [x]
            for v in increments:
                xs.append((xs[-1]+v) % 6)
            p = Q(2**increments.count(0), 6 * 4**(2*r))
            for flags in product((0, 1), repeat=2*r+1):
                report = tuple((z, y if z else y % 3) for y, z in zip(xs, flags))
                w = p * a**sum(flags) * (1-a)**(len(flags)-sum(flags))
                masses[report] += w
                moments[report] += w*f[xs[r]]
    assert sum(masses.values()) == 1
    return sum(moments[y]**2 / mass for y, mass in masses.items()) / 2


a = Q(1, 8)
for r in range(3):
    got = 1 - prediction(r, a)
    assert got == (1-a)**(2*r+1)
    assert got != (1-a)**(2*r)  # missing the central disclosure
    print("radius", r, "residual squared", got)

for m in (2, 10, 100, 1000):
    d = Q(1, m**5)
    a = Q(1, m**2)
    lam = (1-d)*(1-Q(1, 4*m))
    for i in range(6):
        row = []
        for j in range(6):
            p = {0: Q(1, 2), 1: Q(1, 4), 5: Q(1, 4)}.get((i-j) % 6, Q(0))
            row.append((1-d)*((1-Q(1, m))*(i == j)+p/m) + d/6)
        assert min(row) > 0 and sum(row) == 1
        assert sum(p*x for p, x in zip(row, f)) == lam*f[i]
    if m == 1000:
        b = m**3
        near = (2*3*m+1)*a
        far = 8*(exp(-float(a)*(2*b+1)) + float((4*b+1)*d))
        assert near < .007 and far < .00004
        assert abs(-m*log(float(lam)) - .25) < .0001
        # The same upper fails when disclosure probability is held fixed.
        assert (1-Q(1, 8))**(2*3*m+1) < Q(1, 100)
print("positive transitions, eigenfunction, near and far controls passed")
