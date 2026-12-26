"""Finite controls only for the profile and shared-wall replication."""
from math import log, exp
for n in (1,2,3,13,256,5000):
    for k in range(257):
        x=k/256
        y=n*(1-x)
        # Integral up to 1 is 25/12 and thereafter the derivative is 1/y.
        phi=(1-3*y/4+y*y/3-y**3/16 if y<=1 else (25/12+log(y))/(4*y))
        assert (1-x**n)/16 <= 1-phi+1e-13
        assert 1-phi <= (1-x**n)/(1-exp(-1))+1e-13
# Equal wall weights and likelihoods (1,1) and (0,2) on a fair private bit.
for j in range(2,11):
    assert (1+2**j)/2 > 1.5**j
print("profile and common-wall controls pass")
