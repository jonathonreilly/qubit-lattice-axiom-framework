"""Exact checks of several auxiliary inequalities. Python 3, no external data."""
from fractions import Fraction as Q
from collections import Counter
from itertools import product

# If a=1/2 then rho=1/2 and sqrt(a(a+4))=3/2. Verify the Green recurrence.
def coef(k):
    return Q(2,3)*Q(1,2)**abs(k)

for k in range(-10,11):
    assert Q(5,2)*coef(k)-coef(k-1)-coef(k+1)==(k==0)
print("time Fourier recurrence",coef(0),coef(1),coef(10))

# Squared E H_i for independent 3D Gaussian blocks with variances p and q.
# The rotation to the two block eigenvalues preserves total squared length.
def radial_squared(p,q,a):
    det=(1+2*a*p)*(1+2*a*q)
    factor=1+3*a*(p/(1+2*a*p)+q/(1+2*a*q))
    return det**(-3),factor**2*det**(-3)

a=Q(1,100)
for c in (Q(1,8),Q(1,3),Q(3,4)):
    g=radial_squared(1+c,1-c,a)
    h=radial_squared(Q(1),Q(1),a)
    assert g[0]>h[0] and g[1]<h[1]
    print("c",c,"squared differences",g[0]-h[0],g[1]-h[1])

# Small positive paths. Aggregate appearance counts of the plaquettes in each
# strip over every x and every random corner. Compare with fixed corner.
for R in (2,3,4):
    corners=list(product(range(-R,0),repeat=4))
    xs=list(product(range(R),repeat=4))
    cnt=Counter()
    fixed=Counter()
    for origin in corners:
        for x in xs:
            for i in range(4):
                for l in range(i+1,4):
                    for z in range(origin[l],x[l]):
                        key=(i,l,x[:l]+(z,)+origin[l+1:])
                        cnt[key]+=1
                        if origin==corners[0]:
                            fixed[key]+=1
    avg=Q(max(cnt.values()),len(corners))
    assert avg==R and max(fixed.values())==R**3
    print("R",R,"max averaged multiplicity",avg,"max fixed",max(fixed.values()))
print("No field sampling or inference to the continuum.")
