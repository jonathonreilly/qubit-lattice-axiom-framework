"""Exact two-copy and independent-address checks for HS210b. Python 3."""
from fractions import Fraction as F
from itertools import product

def average(values):
    return sum(values) / len(values)

for p in (F(1,2), F(1,10), F(1,10**9)):
    z = p**2 + (1-p)**2
    cross = 2*p*(1-p)
    # The two sign choices have the same nonzero spectra as the conditional children.
    assert average([z+s*s*cross for s in (-1,1)]) == 1
    assert average([z+s*t*cross for s,t in product((-1,1),repeat=2)]) == z < 1
    for n in (1,2,5):
        # Independent transfers with one Fourier split for each bit.
        assert sum(cross*z**k for k in range(n)) == 1-z**n
    print(p, z, cross)
for n in range(1,7):
    a=list(product((0,1),repeat=n))
    assert F(sum(x==y for x in a for y in a),len(a)**2) == F(1,2**n)
print("independent signs lose the entire cross term")
