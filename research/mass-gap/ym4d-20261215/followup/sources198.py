"""Finite algebra for the two axial differences, including zero modes."""
from fractions import Fraction as F
from itertools import product
from math import comb

for A, u, v in ((1, 9, 10), (2, 18, 13), (3, 40, 53)):
    for x, y in product(map(F, [0, "2/7", "1/2", "9/10", 1]), repeat=2):
        actual = sum((-1)**(i+j)*comb(2, i)*comb(2, j)
                     * x**(u+A*(i-j))*y**(v-A*(i-j))
                     for i, j in product(range(3), repeat=2))/16
        exact = x**(u-2*A)*y**(v-2*A)*(x**A-y**A)**4/16
        assert actual == exact >= 0
        if x <= y:
            q = x**(u//2)*y**(u+v-u//2)
        else:
            q = y**(v//2)*x**(u+v-v//2)
        assert actual <= 4096*F(A, min(u, v))**4*q
        if x == y:
            assert actual == 0
# Dropping powers would change the trace normalization.
assert F(1, 2)**10 > F(1, 2)**20
print("Common-length redistribution and stencil cancellation passed")
