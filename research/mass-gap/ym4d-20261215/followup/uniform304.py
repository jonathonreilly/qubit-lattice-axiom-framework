"""UL304. Exact two-end Cauchy check and a failure of marginal errors alone."""
from fractions import Fraction as Q
from itertools import product
from math import exp, sqrt

# Conditioned Bernoulli means with a common rare record. These two emissions
# are independent only after conditioning, and their maximal correlation is 1.
for b in (2, 3, 100, 10**6):
    p = Q(1,b)
    prob = (1-p,p)
    f2 = (p/(1-p),(1-p)/p)
    assert sum(x*y for x,y in zip(prob,f2)) == 1
    h2 = [2-2*sqrt(x) for x in prob]
    weighted = sum(float(prob[i]*(1+f2[i]))*h2[i] for i in range(2))
    assert 2*weighted >= 1
    if b > 10:
        assert 4*sum(float(x)*y for x,y in zip(prob,h2)) < 1

# A subset expansion, and a common variable violating the product hypothesis.
for n in range(2,10):
    p = Q(1,4)
    joint = sum(p**sum(x)*(1-p)**(n-sum(x))*2**sum(x)
                for x in product(range(2),repeat=n))
    assert joint == (1+p)**n < (1-p)+p*2**n
    assert (1-p)+p*exp(1) <= exp(float(p)*(exp(1)-1))
    for r in (Q(0),Q(1,3),Q(999,1000),Q(1)):
        assert all(r**t >= r**(2*n) for t in range(n,2*n+1))
print("UL304 rare weighting, joint moments and time ordering passed")
