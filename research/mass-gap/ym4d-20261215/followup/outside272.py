"""Finite algebra controls only for the exploratory pressure argument."""
from fractions import Fraction as F
from itertools import product

# A convex pressure p(x) = sum a_i |x-c_i|. Its distributional curvature
# consists of atoms 2 a_i. Compute K from these and tilt independent of K.
atoms = [(F(13,2),F(7,160)),(F(9),F(3,500)),(F(39,4),F(1,500))]
p = lambda x: sum(a*abs(x-c) for c,a in atoms)
maxratio = F(0)
misses = 0
for k in range(96,193):
    b = F(k,16)
    if b in [c for c,_ in atoms]: continue
    slope = sum(a*(1 if b>c else -1) for c,a in atoms)
    ds = [abs(c-b) for c,a in atoms if abs(c-b)<=b/2]
    K = 1+max([F(0)]+[b*b*sum(2*a for c,a in atoms if abs(c-b)<=d)/d for d in ds])
    for j in range(-80,81):
        z = F(j,160)
        if not z: continue
        cost = (p(b*(1-z))-p(b)+b*slope*z)/6
        assert 0 <= cost <= K*z*z
        if cost>z*z: misses += 1
        maxratio = max(maxratio, cost/(K*z*z))
assert misses
print('maximum ratio',maxratio,'dropping curvature fails on',misses,'tests')
# Gaussian output-length moments by product quadrature exact to degree four.
# Choose noise with weights 1/6,2/3,1/6 at ±sqrt(3),0 and shift sqrt(3) on axis 1.
w={-1:F(1,6),0:F(2,3),1:F(1,6)}
law=[]
for z in product(w,repeat=4):
    r=3*((z[0]+1)**2+sum(x*x for x in z[1:]))
    law.append((r,w[z[0]]*w[z[1]]*w[z[2]]*w[z[3]]))
mean=sum(r*q for r,q in law)
var=sum((r-mean)**2*q for r,q in law)
assert (mean,var)==(4+3,8+4*3) and var != 8+2*3
print('noncentral Gaussian moments',mean,var)
