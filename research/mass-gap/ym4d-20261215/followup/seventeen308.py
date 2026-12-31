"""Finite algebra challenges to SC308. Uses exact rational arithmetic."""
from fractions import Fraction as F
from itertools import product
from math import isqrt

# Derivative of 3 + sqrt(20+16t)/2 - sqrt(26+10t) has
# the sign of this linear form when the denominators are positive.
def sign(t):
    return 16*(26+10*t)-25*(20+16*t)


t0 = F(-7,20)
assert sign(t0) == 0 and sign(-1)>0 and sign(1)<0
assert 20+16*t0 == 10*F(6,5)**2
assert 26+10*t0 == 10*F(3,2)**2
den = 10**10
root = isqrt(10*den**2)
lo, hi = 3-F(9*(root+1),10*den), 3-F(9*root,10*den)
# Classical bounds 3.14 < pi < 22/7 suffice.
assert 17*(hi+F(2,1000))*11 < 3*F(314,100)**2
assert 18*lo*11 > 3*F(22,7)**2
assert lo>F(15,100)  # rounding the exponent to 0.15 is unsafe

# Check (2) on a nonconstant Gram kernel with a very rare good record.
vec = ((1,3,4),(5,2,7),(20,1,1))
mass = (F(1,10**7), F(1,2), F(1))
g = (10**4,2,-3)
ix = range(3)
K = [[sum(a*b for a,b in zip(x,y)) for y in vec] for x in vec]
unnorm = [[K[i][j]*mass[i]*mass[j] for j in ix] for i in ix]
Z = sum(map(sum,unnorm))
law = [[x/Z for x in row] for row in unnorm]
mu = [sum(row) for row in law]
for i,j in product(ix,repeat=2):
    assert (mu[i]*mu[j]*K[i][j])**2 <= law[i][j]**2*K[i][i]*K[j][j]
assert any(mu[i]*mu[j]>law[i][j] for i,j in product(ix,repeat=2))
D = max(mu[i]*mu[j]/law[i][j] for i,j in product(ix,repeat=2)
        if 0 in (i,j))
var = sum(mu[i]*mu[j]*(g[i]-g[j])**2/2 for i,j in product(ix,repeat=2))
paired = sum(law[i][j]*(g[i]-g[j])**2/2 for i,j in product(ix,repeat=2))
assert var <= D*paired + 2*sum(mu[i]*g[i]**2 for i in (1,2))
# The same comparison can fail for an indefinite kernel.
# For [[1,2],[2,1]] with equal masses the off-diagonal density ratio
# is 3/4, while the proposed upper is 1/2.
assert F(1,4)/F(2,6) > F(1,2)
print("Extremum, 17 versus 18, rare-record PSD ratio and indefinite control passed")
