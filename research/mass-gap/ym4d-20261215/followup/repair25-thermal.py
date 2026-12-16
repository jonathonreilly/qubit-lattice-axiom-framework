#!/usr/bin/env python3
"""Exact positive-polynomial comparison and finite secant check."""
from fractions import Fraction as F
from math import log, exp
full=[F(2),F(0),F(3,8),F(7,11),F(1,9),F(11,7)]
block=[F(1,5),F(0),F(1,8),F(1,11),F(1,16),F(8,7)]
p=block[0]/full[0]
assert 0<p<1 and all(0<=b<=a for a,b in zip(full,block))
Z=lambda coeff,x:sum(a*x**k for k,a in enumerate(coeff))
dlog=lambda coeff,x:sum(k*a*x**k for k,a in enumerate(coeff))/Z(coeff,x)
for z0 in (F(0),F(1,100),F(1,2),F(1),F(5,2),F(10)):
    z=float(z0)
    x=Z(full,z0)/Z(full,F(0))
    y=Z(block,z0)/Z(block,F(0))
    assert y<=1+(x-1)/p
    assert log(float(y))<=log(float(x))/float(p)+1e-12
    if z>0:
        lhs=float(dlog(block,z))
        sec=log(Z(block,exp(1)*z)/Z(block,z))
        upper=log(Z(full,exp(1)*z)/Z(full,F(0)))/float(p)
        assert lhs<=sec+1e-12<=upper+2e-12
print("DR25 thermal: positive restricted trace polynomial, multiplicative log comparison and unit log-fugacity secant pass")
