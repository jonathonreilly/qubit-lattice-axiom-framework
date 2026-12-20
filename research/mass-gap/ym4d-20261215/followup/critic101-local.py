"""CL101. Exact finite controls for signed sectors and orbit integration."""
from fractions import Fraction as Q
from itertools import product

# A three-site time circle with a two-atom magnitude law.
n = 3
def bond(v, w, flip):
    return Q(1, 37 + v*w) if flip else 1 - Q(4-v*w, 17)

def direct(twist):
    total = Q()
    for values in product([1, 2], repeat=n):
        for signs in product([0, 1], repeat=n):
            term = Q(1, 4**n)
            for i, v in enumerate(values):
                term *= bond(v, values[i-1], signs[i] ^ signs[i-1] ^ (twist if i == 0 else 0))
            total += term
    return total

def gas(character):
    total = Q()
    # 0 means no mark, 1 a disagreement, 2 an equal-sign correction.
    for state in product([0, 1, 2], repeat=n):
        for values in product([1, 2], repeat=n):
            term = Q((-1)**(character*state.count(1)), 2**n)
            for i, flag in enumerate(state):
                if flag:
                    term *= bond(values[i], values[i-1], flag == 1) - (flag == 2)
            total += term
    return total

g0, g1 = gas(0), gas(1)
for t in (0, 1):
    assert direct(t) == Q(2, 2**n) * (g0 + (-1)**t * g1)/2
assert direct(0) > direct(1) > 0
print('signed activity, character projection and both twist normalizations pass')

# Test the orbit calculation on genuine noncommuting directions of independent
# doubly stochastic kernels using ordinary matrices (not Haar densities).
def multiply(x, y):
    return [[sum(a*b for a, b in zip(row, col)) for col in zip(*y)] for row in x]

def kernel(perm, eps):
    return [[eps/3 + (1-eps)*(perm[i] == j) for j in range(3)] for i in range(3)]

eps = Q(1, 13)
p, q = (1, 0, 2), (0, 2, 1)
assert multiply(kernel(p, eps), kernel(q, eps)) != multiply(kernel(q, eps), kernel(p, eps))
for twist in ((0, 1, 2), p, q):
    a = b = kernel(twist, Q())
    for idx, g in enumerate((q, p, q, q, p, p, q), start=1):
        a = multiply(a, kernel(g, eps))
        b = multiply(b, kernel(g, Q()))
        assert all(a[i][j] == Q(1, 3) + (1-eps)**idx*(b[i][j] - Q(1, 3))
                   for i in range(3) for j in range(3))
print('noncommuting orbital kernels with three terminal permutations pass')

# e > 2, so this majorizes 2 exp(-30) (20/19)^33.
x = Q(2, 2**30) * Q(20, 19)**33
assert 1024*x < 1 and x/(1-1024*x) < Q(1, 20)
print('absolute deletion estimate passes')
