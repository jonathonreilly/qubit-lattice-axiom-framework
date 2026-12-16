"""Finite checks on conditional matrices and scale absorption."""
from fractions import Fraction as Q
from itertools import product
from math import exp

# Conditional signs (++,+-,-+,--) have biases 1/2 each but product mean zero.
law = {(1,1):Q(1,2), (1,-1):Q(1,4),(-1,1):Q(1,4)}
f = [sum(p*x[i] for x,p in law.items()) for i in range(2)]
assert f == [Q(1,2)]*2 and sum(p*x[0]*x[1] for x,p in law.items()) == 0
for a,b in product(range(-5,6),repeat=2):
    assert (a*f[0]+b*f[1])**2 <= sum(p*(a*x[0]+b*x[1])**2 for x,p in law.items())

for n in range(2,21):
    rho = Q(1,n)
    for k in [1,n,n*n]:
        assert 1-(1-rho)**k <= k*rho

for j,i in product(range(-10,11),repeat=2):
    z=2.**(j-i)/4
    for x in (z,1.5*z,2*z):
        if i==j:
            W=exp(-4*x)*(1-exp(-4*x))**2*(1-exp(-x))**4/x**2
            assert W>=1/5000
        assert min(8*x,4/x)<=16*2.**(-abs(j-i))
    for N in range(8):
        assert min(j,N)-min(i,N)<=abs(j-i)
assert 80000*Q(22,7)<400000

# Discrete variance from the signed double sum vs. two geometric blocks.
for s,x in product((2,5,9),(Q(0),Q(1,3),Q(9,10),Q(1))):
    signs=[1]*s+[-1]*s
    v=sum(a*b*x**abs(i-j) for i,a in enumerate(signs) for j,b in enumerate(signs))
    block=s+2*sum((s-h)*x**h for h in range(1,s))
    assert v==2*block-2*x*sum(x**i for i in range(s))**2
    assert v>=0
print("conditional Gram, rare-copy, band and dyadic weight checks passed")
