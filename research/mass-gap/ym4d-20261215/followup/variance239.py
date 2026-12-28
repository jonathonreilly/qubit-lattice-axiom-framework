"""Exact controls for VC239. No lower on the Wilson variance is assumed."""
from fractions import Fraction as F
from itertools import product

for m in (4, 16, 64, 256, 1024):
    for power in (1, 2):
        r = 1 - F(1, m**power)
        chi = (1+r)/(1-r)
        lam = r+1/r-2
        d = r+1/r+96
        V = (1/r-r)/d
        assert lam*(chi-V)**2 <= 291*chi*V
        assert V <= 1-r*r
        assert chi*(1-r*r) == (1+r)**2
        for j in range(1, 6):
            assert (96*r**j+r**(j+1)+r**(j-1))/d == r**j
            assert 96*r**j/d != r**j
        assert m**(power)*V >= F(1,60)
        assert m**(power)*V <= F(1,38)

# One conditional product redraw compared with separate single-site losses.
for n in range(1, 10):
    states = list(product((-1,1), repeat=n))
    f = lambda s: (-1)**s.count(-1)
    H = F(sum((f(s)-f(t))**2 for s in states for t in states), 2*len(states)**2)
    single = sum(F(sum((f(s)-f(s[:i]+(v,)+s[i+1:]))**2 for s in states
                       for v in (-1,1)), 4*len(states)) for i in range(n))
    assert H == 1 and single == n*H
assert 1/(1-F(24,90)) == F(15,11)
assert 96+F(2,33) < 97
print("VC239: common conditional predictions, slow scales, product update costs OK")
