"""Finite algebra for GP117. No stochastic simulation or Wilson scaling test."""
from fractions import Fraction as F
from math import comb, exp, sqrt

# The k-fold difference packet kills all lower polynomial moments.
for k in range(1, 12):
    for d in (1, 3, 11):
        for i in range(k+1):
            moment = sum((-1)**j * comb(k, j) * (4+j*d)**i for j in range(k+1))
            assert (moment == 0) == (i < k)
        assert sum(comb(k, j) for j in range(k+1)) != 0

# Scalar time Green recurrence and a wrong factor of two.
for r in [F(1,10), F(2,3), F(8,9)]:
    def green(n):
        return r**abs(n)/(1/r-r)
    for n in range(-9,10):
        assert (r+1/r)*green(n)-green(n-1)-green(n+1) == int(n==0)
    assert 2*((r+1/r)*green(0)-2*green(1)) != 1

# The full conditional mean contrast requires both covariance terms.
for v,w,c in [(2.,3.,.7), (1.,1.,.99), (.5,.7,.05)]:
    D = (1+2*v)*(1+2*w)
    cov = (D-4*c*c)**(-1.5)-D**(-1.5)
    assert cov > 0
    disc = sqrt((v-w)**2+4*c*c)
    assert abs((1+v+w+disc)*(1+v+w-disc) - (D-4*c*c)) < 1e-12
    assert abs(cov - ((D-4*(-c)**2)**(-1.5)-D**(-1.5))) < 1e-15

assert F(3)*F(25,4)*F(1,16) < 3
print('GP117 packet moments, temporal Green equation, quadratic covariance and cap slack pass')
