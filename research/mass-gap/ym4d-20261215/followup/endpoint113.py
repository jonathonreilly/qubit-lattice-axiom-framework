"""EP113 exact scalar checks. Python 3 standard library."""
from fractions import Fraction as F
from itertools import product

samples = [F(0), F(1, 7), F(2, 3), F(8, 9), F(1)]
count = 0
for a, b, q, t in product(samples, samples, (1, 2, 4), (1, 3, 6, 11)):
    n = 24
    z = n - t - 2*q
    term = a**z*b**t*(a**q-b**q)**2
    assert term <= (4*F(q, t)**2*a**n if b <= a else 4*F(q, z)**2*b**n)
    count += 1
# A bound charging only the outer endpoint would miss growing ratios.
a, b, t, q, n = F(1, 2), F(1), 12, 1, 20
assert a**(n-t-2*q)*b**t*(a**q-b**q)**2 > 4*F(q,t)**2*a**n
print(count, "two-endpoint checks passed, one endpoint alone fails")
for m1,m2,n in product((2,8,64),repeat=3):
    assert F(m1*m2,m1*m2*n) == F(1,n)
    assert F(m1+m1*m2,m1*m2*n) <= F(2,n)
print("27 unequal grids passed, linear prefix cost survives")
