"""Exact payments for SA228. Python 3, no external packages."""
from fractions import Fraction as Q

assert 256*(1+Q(9,32)+Q(1,4))==392
assert Q(392,4)+72==170 and Q(392,4)+64==162
assert Q(392,4)+136==234
assert 4*10*468 > 78**2
assert (131-Q(39**2,123))/256==Q(19,41)
assert Q(101,100)*Q(41,19)<Q(218,100)
assert Q(218,100)*Q(45,100)<1
assert Q(218,100)*Q(46,100)>1
assert not (Q(101,100)*Q(41,19)<Q(41,19))
# Quadratic remainder on a deterministic rational grid, including d=0.
for R in (Q(k,4) for k in range(9)):
    for S in (Q(k,4) for k in range(9)):
        A=R+S
        for p in (Q(0),A/4,A/2):
            for d in (A,6):
                assert 49*d*d-39*d*(A+2*p)+117*p*(A+2*p)>=0
print("19/41 price, 0.45 moment and failed slack checks passed")
