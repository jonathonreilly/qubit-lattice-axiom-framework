"""Finite identities for HM108 and VM108. Python 3. No continuum inference."""
from fractions import Fraction as F
from math import exp,tanh,sqrt
for t in (0,1):
    # Endpoints in t^2 for the residual minus (1+kappa)/2.
    a=F(5,36)*(1-t)
    b=F(t,2)-F(1-t,6)-F(1,2)
    c=F(3,2)
    assert b>=0 or (a>0 and 4*a*c>b*b)
print("Bochner residual above target for all nonnegative tilts")
for E in (1,.1,.001):
    u=exp(-E)
    # Schur complement of the 2x2 endpoint covariance.
    V=1-2*u*u/(1+u*u)
    assert abs(V-tanh(E))<1e-14
    print("rate, residual variance, witness lower",E,round(V,9),round(V/5,9))
for q in (F(1,10),F(1,10000)):
    for p in (F(1,2),F(1,8)):
        P=((1-q*p,q*p),(q*(1-p),1-q*(1-p)))
        eig=P[0][0]+P[1][1]-1
        assert (1-P[0][0])/(1-eig)==p
        z=p
        conditional=F(1)
        for k in range(1,10):
            conditional=(1-conditional)*P[0][1]+conditional*P[1][1]
            assert conditional==p+(1-p)*eig**k
        print("flip scale, eta/g",q,p)
