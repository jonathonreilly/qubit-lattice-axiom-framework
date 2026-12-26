"""Finite checks of the selection and replication steps. Python 3."""
from itertools import combinations, product
from fractions import Fraction as F
from math import prod, factorial, exp, sqrt, log

# Dyadic returns. A failed doubling may not erase any previous pass.
for k in range(1, 10):
    costs = [12]*k + [14] + [2]*3
    vals = [F(1)]
    for j in costs:
        vals.append(vals[-1]/2**j)
    m = 0
    while m<len(costs) and vals[m] <= 2**13*vals[m+1]:
        m += 1
    assert m == k
    assert all(vals[m-j] <= 2**(13*j)*vals[m] for j in range(m+1))

# Endpoint inequalities for a massive scalar and a massless perturbation.
assert 4*exp(5) < 2**13 < 2*sqrt(2)*exp(10)
assert 4 < 2**13
for j in range(1,40):
    t = 2**(-j)
    assert 4*exp(10*t)<2**13
# The masses bound all mixtures up to the passed doubling. A tiny added
# massless contribution at time 2 cannot repair the failed massive ratio.
assert (2*sqrt(2)*exp(10)+4/100)/(1+1/100)>2**13

# Factorial activation and signs on paths of distinct conditional costs.
for costs in product((F(0),F(1,8),F(1,4)),repeat=5):
    coeff = [sum(prod(z) for z in combinations(costs,j))
             for j in range(len(costs)+1)]
    assert all(v*factorial(j)<=sum(costs)**j for j,v in enumerate(coeff))
    assert sum((-1)**j*v for j,v in enumerate(coeff))==prod(1-z for z in costs)
    assert sum(coeff)==prod(1+z for z in costs)
    if any(costs):
        assert sum(coeff)>1
# A lattice upper at every fixed positive T makes the physical limsup zero.
vals = [12*log(2)/2**j for j in range(16)]
assert vals[-1]<.001 and all(a==2*b for a,b in zip(vals,vals[1:]))
print("Selection, failed doubling, activation and physical-scale controls passed")
