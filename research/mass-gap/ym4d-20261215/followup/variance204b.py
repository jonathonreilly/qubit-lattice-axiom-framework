"""Finite algebra checks for VP204b. Python 3, no Wilson asymptotic claims."""
from fractions import Fraction as F
from itertools import product
from math import factorial, e


def moment(values, j):
    return sum(p * x**j for x, p in values)


def mul(x, y, n):
    return [sum(x[i] * y[j-i] for i in range(j+1)) for j in range(n+1)]


def power(a, j, n):
    p = [1] + [0] * n
    for _ in range(j):
        p = mul(p, a, n)
    return p


def mgf(values, n):
    return [moment(values, j) / factorial(j) for j in range(n+1)]


# Total variance, with nonconstant conditional variances.
law = [(F(1, 4), [(-3, F(1, 3)), (3, F(2, 3))]),
       (F(3, 4), [(0, F(3, 4)), (8, F(1, 4))])]
all_values = [(x, p*q) for p, row in law for x, q in row]
means = [(moment(row, 1), p) for p, row in law]


def var(values):
    return moment(values, 2) - moment(values, 1)**2


assert var(all_values) == var(means) + sum(p * var(row) for p, row in law)
assert 0 < var(means) < var(all_values)


# Centered, skew law. Direct polynomial multiplication versus independent
# square-bias moments on each nonempty row.
n = 16
law = [(-3, F(1, 3)), (1, F(1, 3)), (2, F(1, 3))]
v = var(law)
p = mgf(law, n)
assert not p[1]
p[0] = 0
star = [(z, z*z*prob/v) for z, prob in law]
bias = [moment(star, j) * 2 / factorial(j+2) for j in range(n+1)]
for ell in range(1, n//2+1):
    direct = power(p, ell, n)
    augmented = power(bias, ell, n)
    assert direct[2*ell] == (v/2)**ell
    for h in range(n//2-ell+1):
        assert direct[2*ell+2*h] == (v/2)**ell * augmented[2*h]
        assert augmented[2*h]*factorial(2*h) >= (ell*v/18)**h


# Marginal independent sign sums at three periods. Large logarithm
# contributions cancel even though the full cumulant is extensive.
def parts(t, k):
    # Sum t independent signs, moment series at zero.
    p = power([F((j+1)%2, factorial(j)) for j in range(k+1)], t, k)
    p[0] = 0
    return [(-1)**(ell-1)*power(p, ell, k)[k]/ell for ell in range(1, k//2+1)]


for B, k in product((3, 9, 32), (4, 6, 8, 10, 12, 14)):
    rows = [parts(t, k) for t in (B, 2*B, 3*B)]
    ell = k//2
    assert rows[0][-1] == (-1)**(ell-1)*F(B, 2)**ell/ell
    pairs = [2*x-y for x, y in zip(*rows[:2])]
    triple = [x-2*y+z for x, y, z in zip(*rows)]
    assert sum(pairs) == sum(triple) == 0
    assert (pairs[-1] > 0) == (k%4 == 0)
    assert (triple[-1] > 0) == (k%4 == 2)
    assert sum(max(x, 0) for x in pairs) > 0
    if k == 4:
        assert rows[0][0] - F(B**2, 8) == sum(rows[0])

for k in (4, 40, 400, 4000):
    assert (k+.25)*e**(-1/(16*k)) > k

print("Variance, square bias, clipping, period signs and fourth order passed")
