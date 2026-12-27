"""Finite arithmetic controls for CU230. Python 3."""
from fractions import Fraction as F
from itertools import product

# A winding cube and a balancing dual-tree flow, in multiples of pi/3.
target = [-5, 1, 1, 1, 1, 1]
balance = [0]*6
for leaf, parent in [(1, 2), (2, 0), (3, 0), (4, 0), (5, 0)]:
    assert leaf//2 != parent//2
    flow = target[leaf]-balance[leaf]
    balance[leaf] += flow
    balance[parent] -= flow
assert balance == target
assert sum(balance) == 0 and sum(v % 6 for v in balance) == 6
alpha = F(9, 20)
assert 16*alpha > F(8, 3)**2
x = F(11, 10)
assert 1-x*x/2+x**4/24-x**6/720 > alpha
assert 2*F(314159, 100000)-5*x > 0
assert F(1, 6)*F(12, 7)/2 == F(1, 7)

# Rational two-coordinate Schur inequality.
for a, b in product([alpha, F(3, 4), F(1)], repeat=2):
    for u, v in product(range(-4, 5), repeat=2):
        g1, g2 = F(3*u-4*v, 5), F(4*u+3*v, 5)
        bn = (-4*a*g1+3*b*g2)/5
        assert a*g1*g1+b*g2*g2 >= alpha*u*u+bn*bn
assert 16*F(4, 9) == F(8, 3)**2
print("CU230: winding cube, powers and Schur bounds passed")
