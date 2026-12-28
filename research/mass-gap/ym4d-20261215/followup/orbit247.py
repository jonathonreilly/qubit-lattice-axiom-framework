"""OR247 scalar and conditional controls."""
from fractions import Fraction as Q
from math import cosh, exp
for d in [0.1,0.03,0.001]:
    # Independent signs are the one-dimensional rotation comparison.
    assert cosh(d)-1 <= d*d < exp(d)-1
for p in [Q(1,10), Q(1,10**9)]:
    a=p/2
    # Before standardization the mean on T=1 is 1/2.
    increment = p*Q(1,4)/(a*(1-a))
    cost = 2*a*a/(1-a)
    assert increment == 1/(2-p) and cost == p*p/(2-p)
    assert increment > Q(1,2) > cost
print("OR247 scalar and exterior tests passed")
