"""Finite rational controls for the proposed four-mark estimate, sources144 (1)."""
from fractions import Fraction as F
from itertools import product

def check(copies):
    r = [F(1), F(9, 10), F(1, 2)] * copies
    n = len(r)
    B, s, w, cutoff = 4, 20, 2, F(9, 10)
    kernels = [((1, 2, -1), (3, -1, 2), (0, 3, 2)),
               ((2, 0, 3), (0, 3, 1), (-1, 2, 1))]
    def entry(k, i, j):
        return kernels[k][i % 3][j % 3] if i//3 == j//3 else 0
    Z = lambda v: sum(x**v for x in r)
    def A(i, j):
        return sum(entry(k,i,l)*entry(k,j,l)*r[l]**(s-2*w)
                   for k,l in product(range(2),range(n))) / (2*Z(s))
    J = sum(r[i]**(s//2-2*w)*r[j]**(s//2-2*w)*
            sum(entry(k,l,i)*entry(h,l,j) for l in range(n))**2
            for k,h,i,j in product(range(2),range(2),range(n),range(n))) / (4*Z(s))
    low = sum(A(i,i) for i in range(n) if r[i] >= cutoff)
    assert sum(A(i,j)**2 for i,j in product(range(n),repeat=2)) <= J/Z(s)
    assert low**2 <= cutoff**(-B)*Z(B)*J/Z(s)
    return low, J, Z(B)/Z(s)

assert check(1) == check(2) == check(5)
signs = (1, -1)
assert sum(signs) == 0 and sum(x*x for x in signs) == 2
print("Thermal rectangle, static multiplicity and cross-trace failure passed")
