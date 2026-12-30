"""SF288. Finite sign, power and odds tests."""
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product
from math import prod


def e(t):
    return sum(prod(u) for u in combinations(t,5))


def h(t):
    return sum(prod(u) for u in combinations_with_replacement(t,5))


z=Q(16,25)
assert h([1]*4+[z]) == 56+35*z+20*z*z+10*z**3+4*z**4+z**5
cut=z*(1+z)/h([1]*4+[z])
for y in [Q(1,16),Q(999,1000),Q(1)]:
    t=[1]*4+[y]*4
    assert (e(t)/h(t)<cut) == (y==Q(1,16))
assert Q(1,16)<cut*10
assert (1-Q(5,8))/(1+Q(5,8))==Q(3,13)
assert 2*Q(1,9)/(1+Q(1,81))<Q(5,8)
assert 1-Q(81,200)<Q(5,8)<Q(17,25)
# A three-point circle with L eigenvalues 7,4,4 and D eigenvalues 1,1/2,1/2.
den=Q(15)
mean=second=Q(0)
for i,j in product(range(3),repeat=2):
    v=Q(9-(3 if i==j else 2)**2,25)
    assert 0<=v<=1
    mean+=v/9
    second+=v*v/9
assert mean==(Q(9)/den)**2*(1-Q(51,81))
assert second-mean**2<=mean
print("SF288 homogeneous, elementary, odds barrier and full kernel controls passed")
