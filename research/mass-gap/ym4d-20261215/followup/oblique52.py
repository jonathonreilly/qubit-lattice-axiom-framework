"""OB52 controls. Exact coefficients, no Wilson samples."""
from fractions import Fraction as Q
from math import factorial


def dimension(n):
    return (n + 1) * (n + 2) * (2 * n + 3) // 6


def radial(n):
    # S^3 Haar moments E[X^(2n)]=(2n)!/(4^n n!(n+1)!).
    return Q(1, 4**n * factorial(n) * factorial(n + 1))


for n in range(15):
    assert (4*n*(n+1)+8*(n+1))*radial(n+1) == radial(n)
    assert (4*n*(n+1)+6*(n+1))*radial(n+1) != radial(n)

# L=1, p=w_0,0 - w_1,0. At s=e_0 the coefficient at beta^k of
# K(w_0,0 p) can be tested against half the integral of p^2.
def moment(n):
    return Q(0) if n % 2 else radial(n//2)


def coefficient(k, i, j):
    return sum(moment(r+i)*moment(k-r+j)
               * factorial(r+i)*factorial(k-r+j)
               / (factorial(r)*factorial(k-r)) for r in range(k+1))


for k in range(15):
    assert coefficient(k, 1, 0) == coefficient(k, 0, 1)
    value = coefficient(k, 2, 0) - coefficient(k, 1, 1)
    assert value == (coefficient(k, 2, 0) + coefficient(k, 0, 2)
                     - 2*coefficient(k, 1, 1))/2
    assert value > 0 if k % 2 == 0 else value == 0
assert coefficient(0, 2, 0) == Q(1, 4)
print("Radial recurrence, wrong dimension, L=1 antisymmetry and signal OK")
for length in [1, 2, 3, 6, 12, 32]:
    n = 1
    while dimension(n)**(length+1) <= 2**(length+1)*dimension(6*n)**length:
        n *= 2
    print("L", length, "sufficient dyadic N", n)
