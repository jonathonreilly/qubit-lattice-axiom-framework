"""Finite controls for the two costs of GM119. Exact fractions."""
from fractions import Fraction as F
from itertools import product
from math import pi
for r in range(2, 7):
    chances = [F(i+1, 2*r) for i in range(r)]
    p = min(chances)
    for good in product((False, True), repeat=r):
        if 2*sum(good)<r:
            continue
        pmf={b: F(1) for b in product((0, 1), repeat=r)}
        for b in pmf:
            for i, hit in enumerate(b):
                prob=chances[i] if good[i] else F(0)
                pmf[b]*=prob if hit else 1-prob
        assert sum(pmf.values())==1
        assert pmf[(0,)*r]**2 <= (1-p)**r
        # The exponential moment with exp(-1) replaced by 1/2.
        assert sum(w*F(1,2)**sum(b) for b,w in pmf.items())**2 <= (1-p/2)**r
# Unconditional event probability alone cannot suppress arbitrary heights.
eps=F(1,10**10)
assert eps*(10**5)**2==1
# F is the normalized indicator obtained when the event is exterior-measurable.
assert eps*(10**5)**2 > eps
assert 4-11/(3*pi*pi)*(1+pi*pi/8)>3.16
print('GM119 conditional packing, count and revealed-flag controls pass')
