"""Finite controls for endpoint10. No physical critical point inferred."""
from fractions import Fraction as F
from itertools import product
from math import exp, expm1, log, log1p, prod

rho=F(2,5)
for N in (1,2,3):
    states=list(product((-1,1),repeat=N))
    D=len(states)
    eps=(1-rho)**N/2
    for z in (F(1,3),F(999,1000)):
        k=[[prod((1+rho*a*b)/2 for a,b in zip(x,y))-eps*(1-z)/D
            for y in states]+[eps*(1-z)] for x in states]
        k.append([(1-eps)*(1-z)/D]*D+[eps+(1-eps)*z])
        p=[(1-eps)/D]*D+[eps]
        assert all(min(row)>0 and sum(row)==1 for row in k)
        assert all(p[i]*k[i][j]==p[j]*k[j][i]
                   for i,j in product(range(D+1),repeat=2))
        mat=k
        for t in range(1,6):
            assert sum(mat[i][i] for i in range(D+1))==(1+rho**t)**N+z**t
            mat=[[sum(a*b for a,b in zip(row,col)) for col in zip(*k)]
                 for row in mat]
for ell in range(2,9):
    s=sum(prod((1+rho*x*y)/2 for x,y in zip(chain,chain[1:]+chain[:1]))
          for chain in product((-1,1),repeat=ell))
    assert s==1+rho**ell
print("Strictly positive reversible matrices and local sign chains passed")
assert 4096**2*4 <= 2*2**26
assert 4*2**26>=4
# Use a moderate aspect for the arithmetic of the control, not for J9.1.
eta=1/8
for n in (256,512,1024):
    u=int(eta*n)
    a=.25-expm1(n**3*log1p(float(rho)**u))
    E=3*n**2*log1p(float(rho)**n)
    delta=(-log(a)/u-E)/n**3
    assert 0<delta<1
    for beta,fn in [(1-delta**.5,lambda b:(1-b)**2),
                    (-log(delta),lambda b:exp(-b))]:
        theta=expm1(n**3*log1p(float(rho)**u))+exp(-u*(fn(beta)*n**3+E))
        assert abs(theta-.25)<1e-9
    assert exp(-delta*(n*n)**3*n)<1e-12
print("Two threshold parametrizations and volume suppression passed")
