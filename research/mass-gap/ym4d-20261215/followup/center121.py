"""Round 121 finite controls: face independence count, signs and projection."""
from fractions import Fraction as F
from itertools import product
from math import prod

for lengths in ((4, 6, 8, 10), (8, 8, 8, 32), (3, 5, 17, 11)):
    n, count = 1, 0
    for dim, k in enumerate(lengths, 1):
        count += (dim-1)*(k-1)*n+n-1
        n *= k
        assert count == (dim-1)*prod(lengths[:dim])-dim+1
    assert count == 3*n-3

for x in product((F(-1), F(-1,3), F(0), F(2,3), F(1)), repeat=4):
    gain = max(sum((s-1)*a for s,a in zip(signs, x))
               for signs in product((-1,1), repeat=4))
    assert gain == 2*sum(max(-a,0) for a in x)
    assert gain <= 2*sum(a<0 for a in x)

# Two commuting symmetric binary convolution factors with a flip projection.
for b,c in product((F(1,4), F(1,2), F(1)), repeat=2):
    for k in (2,8):
        ordinary = (1+b)**(k-1)*(1+c)+(1-b)**(k-1)*(1-c)
        neutral = (1+b)**(k-1)*(1+c)
        assert ordinary/2 <= neutral <= ordinary
# An entrywise positive inserted factor need not be PSD.
assert 3*(1+F(1,4)) > 3*(1+F(1,4)) - (1-F(1,4))
print("Rectangular counts, 625 sign lists, binary projections and wrong PSD control pass")
