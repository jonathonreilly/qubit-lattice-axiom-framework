"""EN55. Pattern and adverse-weight checks only."""
from fractions import Fraction as F
from math import exp, log
import numpy as np

a = np.array([[7, 2], [2, 2]],dtype=object)
b = np.array([[2, -1], [-1, 1]],dtype=object)
assert (a @ b != b @ a).any()
# Integral powers and products in exact integer arithmetic.
for n in [4, 6, 8]:
    tight = 0
    for mask in range(1 << n):
        w = np.eye(2, dtype=object)
        cost = 1
        for i in range(n):
            c = [a, b][(mask >> i) & 1]
            w = w @ c
            cost *= np.trace(np.linalg.matrix_power(c, n))
        assert abs(np.trace(w))**n <= cost
        tight += abs(np.trace(w))**n == cost
    assert tight == 2
    print("noncommuting patterns",1 << n,"equalities",tight)

for m in [32, 2**12, 2**30]:
    j = log(2*m)
    p, h = F(1,2*m), 2*m
    assert p*h == 1 and p*h*h == 2*m
    log_moment = log(1-float(p)+float(p)*exp(.25*j))
    restricted = float(p*h)*j
    unrestricted = float(p*h)*j*j
    assert log_moment < log(2)
    assert .25*restricted <= log_moment+j
    assert unrestricted/restricted > .99*j
    print("J, cost / J capped, uncapped %.6f %.5f %.6f" %
          (j, restricted/j, unrestricted/j))
