"""Finite arithmetic and information checks, not Ward or continuum tests."""
from fractions import Fraction as Q
from math import log
from itertools import combinations

for e in [Q(9,1000), Q(1,1000), Q(1,10**6)]:
    l, r = Q(8,7)+e, 1+e/2
    cost = 3*(r-1)
    assert cost-2*e == -e/2
    assert max(r-l, 3-2*l-1+e/2, 3-3*l, 4-Q(5,7)-2*l-r) + cost <= -e/2
for D in [16,32,128]:
    # Number of non-origin lattice points on a maximum-norm shell.
    shells = sum(((2*b+1)**3-(2*b-1)**3)/(b*D)**4 for b in range(1,1001))
    assert shells < 52/D**4
for k in range(2,7):
    rows = [tuple((x & y).bit_count() % 2 for y in range(1,2**k))
            for x in range(2**k)]
    assert len(set(rows)) == len(rows) # entropy k bits on 2**k-1 labels
    for i,j in combinations(range(len(rows[0])),2):
        assert sum(row[i]*row[j] for row in rows) == 2**(k-2)
for r in [0., .01, .2, .65, .99]:
    mi = ((1+r)*log(1+r)+(1-r)*log(1-r))/2
    assert 2*(r/4)**2 <= mi <= log(1+r*r)+1.e-15
    for copies in range(1,21):
        assert abs(log((1+r*r)**copies)-copies*log(1+r*r)) < 1.e-12
print("powers, shell sums, parity-array failure and independent collision costs pass")
