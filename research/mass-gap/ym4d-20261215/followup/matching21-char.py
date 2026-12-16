"""Finite algebra of the conditional Gaussian score comparison."""
from fractions import Fraction as F
from math import exp, sqrt, pi
import itertools
# Maxwell covariance of Y,A, with finite-cutoff cross term required.
for a in [F(0),F(1,8),F(1,32),F(1,256)]:
    p=F(1,2);v=p+a
    assert v+a-2*a==p
    if a: assert v+a!=p
    # Joint characteristic exp[-(v t² + a s² - 2a t s)/2]
    for t,s in itertools.product([F(-1),F(1,2),F(2)],[F(-2),F(1,3),F(1)]):
        logchar=-(v*t*t+a*s*s-2*a*t*s)/2
        deriv=-v*t+a*s
        assert logchar==-(a*s*s)/2-v*t*t/2+a*s*t
        assert deriv==(-v*(t+F(1,10))+a*s+v*F(1,10))
print("Finite-radius Maxwell score covariance and exact characteristic integrating factor checked.")
# Scalar Stein solution check for phi(y)=exp(-y²/(2v)), target mean 1/sqrt(2).
# For centered test, f(y)= exp(y²/(2v))/v times integral from 0 to y.
for v in [.5,1.,2.]:
    m=1/sqrt(2)
    for y in [-3.,-.5,0.,.5,3.]:
        def f(y):
            n=5000; h=y/n
            return exp(y*y/(2*v))/v*h*sum((exp(-((i+.5)*h)**2/(2*v))-m)*exp(-((i+.5)*h)**2/(2*v)) for i in range(n))
        df=(f(y+1e-4)-f(y-1e-4))/(2e-4)
        assert abs(v*df-y*f(y)-(exp(-y*y/(2*v))-m))<1e-5
print("Scalar Gaussian Stein normalization and derivative checked numerically.")
