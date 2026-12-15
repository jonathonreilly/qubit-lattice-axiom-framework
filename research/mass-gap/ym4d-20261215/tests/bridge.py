"""Deterministic finite controls for the shear to pressure argument."""
from fractions import Fraction as F
from itertools import product
from math import exp, log

for values in product(range(1, 6), repeat=3):
    for k in range(1, 6):
        tail = sum(F(a*a, 3) for a in values if a > k)
        fourth = sum(F(a**4, 3) for a in values)
        assert k*k*tail <= fourth
assert F(3**2, 3) > F(3**2, 3*2**2)  # second instead of fourth would fail
for j in range(1, 25):
    T = 2**j
    A = F(1,T)
    for d in [6,8,20]:
        for q in [1,2,4,8]:
            B=q*A
            lower=B**5*q**(d-5)
            assert (lower**2 <= 16*B**10) == (q**(2*d-10)<=16)
    assert exp(-T*float(A)) == exp(-1)
    assert abs(T*exp(-T*(log(T)/T))-1) < 1e-12
# Signed multiplier for Laplace parameter y = exp(-t E).
# A negative transfer lowers the measured difference.
for a in range(0,201):
    y=F(a,100)
    if y>1: assert y-y*y < 0
    elif y<F(1,10) or y>F(9,10): assert y-y*y <= F(1,10)
    else: assert F(9,100)<=y-y*y<=F(1,4)
print("Truncation, scale comparison and thermal-loss controls passed.")
