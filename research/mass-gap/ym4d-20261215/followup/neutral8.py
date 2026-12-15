"""Finite controls for the two-axis neutral comparison."""
from itertools import product
from math import exp, log, sqrt


def valid(z, directions):
    return all(abs(z[b | i]) <= z[b] for b in range(8)
               for i in directions if not (b & i))


bad = [1, -1, 0, 0, 0, 0, 0, 0]
assert valid(bad, [1]) and sum(bad) < bad[0]
assert not valid(bad, [1, 2])
count = 0
for z in product((-1, 0, 1, 2), repeat=8):
    if valid(z, [1, 2]):
        count += 1
        assert sum(z) >= z[0]
print("Two-axis signed trace controls passed on", count, "arrays")
for k in (1, 2, 4, 8, 11):
    collisions = sum(len(set(row)) < 4 for row in product(range(k), repeat=4))
    assert collisions == k**4-k*(k-1)*(k-2)*(k-3)
    assert collisions <= 6*k**3
print("Four-image collision counts passed")
for L in (16**2, 16**4, 16**6):
    a = L**(-.25)
    gap = 1/(a*sqrt(L))
    thermal = exp(-sqrt(L))
    m = round(1/a)
    corr = (exp(-m/sqrt(L))+exp(-(L-m)/sqrt(L)))/(1+thermal)
    assert abs(gap-a) < 1e-12 and corr >= exp(-gap)-1e-14
    print("physical gap %.6g, spin correlation %.8f" % (gap, corr))
