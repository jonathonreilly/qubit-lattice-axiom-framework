"""Exact finite tests of PB239. No estimate of the growing Wilson bridge gap."""
from fractions import Fraction as F

def determinant(n, z):
    # det(Delta_D w - z I) by the tridiagonal recurrence
    w = [i * (n + 1 - i) for i in range(n + 1)]
    a, b = 0, 1
    for i in range(1, n + 1):
        a, b = b, (2*w[i] - z)*b - w[i]*w[i - 1]*a
    return b

for n in range(1, 48):
    w = [0] + [i * (n + 1 - i) for i in range(1, n + 1)] + [0]
    S, Q = sum(w), sum(x*x for x in w)
    assert F(S, Q) == F(5, (n + 1)**2 + 1)
    assert sum((x-y)**2 for x, y in zip(w, w[1:])) == 2*S
    assert sum(x*y for x, y in zip(w, w[1:])) == Q-S
    assert all(determinant(n, j*(j+1)) == 0 for j in range(1, n+1))
    # Flat bridge at threshold. Adding the compact correction here is false.
    assert determinant(n, 2) == 0 and determinant(n, 2-F(1,25)) > 0
for k in range(1, 61):
    r = F(k, k+1)
    d = r*(1-r)/(1+r)
    var = 2*r*r/(1+r)+2*r*r/(1-r)
    assert 4*d/var == (1-r)**2/r
    assert 4*d/(2*r*r/(1+r)) > (1-r)**2/r
assert 19 < (5 * (1-F(2,25)))**2
print("PB239: 47 bridge spectra, translated overlaps, 60 bond costs, flat failure OK")
