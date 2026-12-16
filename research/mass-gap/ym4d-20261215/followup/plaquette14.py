"""Finite diagnostics for the two local insertions and moving spectral interval."""
from fractions import Fraction as Q
from math import factorial
from itertools import product

r=Q(2,3)
assert max(-r,r/2-1,2*r-2,-1,r-2)==-Q(2,3)
assert r-1>-Q(2,3)  # raw first transport bound fails
assert 8*Q(1,12)==r
for H in (3,8,12,100):
    p=Q(2*H,H-1)
    assert 2/p+Q(1,H)==1
    assert 1/p+Q(1,2)+Q(1,2*H)==1

# The coefficient remaining after multiplying the continuum integral by pi^2
assert Q(4,16)*Q(2,3)*factorial(3)==1
v=Q(1,2)
for c in [Q(0),Q(1,16),Q(1,3),Q(1,2)]:
    # Four Gaussian components i,i,j,j. Pairings within and across marks.
    pair=sum(v*v+2*(c*(i==j))**2 for i,j in product(range(3),repeat=2))/4
    assert pair-(3*v/2)**2==Q(3,2)*c*c
assert Q(1,2)*Q(1,3)==Q(1,6)
for h in range(1,10):
    integral=Q(1,h)
    for j in range(1,8):
        integral*=Q(j,h)
    assert integral/factorial(7)==Q(1,h**8)
assert 8*factorial(7)==factorial(8)
print("two-insertion powers, angular factor, local pairings and tilted moments passed")
