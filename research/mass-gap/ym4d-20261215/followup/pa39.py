"""PA39 normalization checks with rational arithmetic, no Wilson sampling."""
from fractions import Fraction as Q
from math import comb, factorial

# Spherical integration of the TH36 (7) angular polynomial, units pi^-2.
moment = (Q(2, 7) - Q(2, 9)) / 8
assert moment == Q(1, 126)
simplex = sum(Q((-1)**j * comb(9, j), 10+j) for j in range(10))
assert simplex * factorial(19) == factorial(9)**2

# Leading small-eta dot product with unequal attenuations and Wick exchange.
# Cartesian signed axes integrate each sphere's second moments exactly.
axes = [tuple(s * int(i == j) for j in range(3))
        for i in range(3) for s in [-1, 1]]
def dot(x, y):
    return sum(a*b for a, b in zip(x, y))
H = [[sum(Q(dot(p,r) * p[i] * r[j], 36) for p in axes for r in axes)
      for i in range(3)] for j in range(3)]
alpha = Q(2, 3) * Q(3, 5)
wick = alpha**2 * sum(H[i][j] * (H[i][j] + H[j][i])
                     for i in range(3) for j in range(3))
assert wick == 6 * (alpha / 9)**2
assert wick * moment**2 * simplex * factorial(19) == (
        6 * (alpha * factorial(9) / (9 * 126))**2)

# Unit-time transfer eigenvalue 1/2. Squaring loses the sign.
def filter_norm(amplitude):
    return amplitude**2 * sum(Q(w, 2**t) for w,t in [(1,2), (-2,3), (1,4)])
assert filter_norm(alpha) == filter_norm(-alpha) == Q(1,100)
assert filter_norm(alpha) != filter_norm(Q(2,3)**2)
print('angular moment (times pi^2)', moment, 'Wick factor', wick,
      'squared filter', filter_norm(alpha))
