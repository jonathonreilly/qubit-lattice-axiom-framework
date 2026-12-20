"""Finite algebra for the Gaussian separator. No Wilson sampling."""
from fractions import Fraction as F
from itertools import product
from math import sqrt

def control(model, n):
    # Prior of U is fair.  p gives the law of A,C conditional on U.
    sign = (-1, 1)
    if model == "noisy":
        def p(u, a, c):
            return (1 + u*a*F(3, 4))*(1 + u*c*F(1, 4))/4
    elif model == "hidden":
        def p(u, a, c):
            return F(u == a == c)
    else:
        def p(u, a, c):
            return F(u == a*c, 2)

    def prior_mean(a=None,c=None):
        prob,mean = F(0),F(0)
        for u,i,j in product(sign,repeat=3):
            if (a is None or i == a) and (c is None or j == c):
                q=p(u,i,j)/2
                prob+=q
                mean+=q*u
        return prob,mean/prob if prob else 0

    # A binary white-noise surrogate has likelihood 1+epsilon*s*U.
    # Average both s signs, so its second coefficient agrees with a
    # Gaussian display at precision epsilon**2. Compare powers directly.
    t=F(1,n)
    loss,curv=0.,0.
    for a,c in product(sign,repeat=2):
        r,m=prior_mean(a,c)
        if not r:
            continue
        ra,x=prior_mean(a)
        rc,y=prior_mean(None,c)
        weight=float(r)*float(ra*rc/r)**float(t)
        jet=[F(1),F(0),F(0)]
        for power,linear in [(1-t,m),(t,x),(t,y)]:
            q=power*linear
            qq=power*(power-1)*linear**2/2
            jet=[jet[0],jet[1]+q*jet[0],jet[2]+q*jet[1]+qq*jet[0]]
        rhs=x*y-(1-t)*(m-x-y)**2/2
        assert jet[2]*n==rhs
        curv += weight*float(rhs)
        loss += weight
    if model=="hidden":
        assert abs(curv-(1+float(t))*2**(-float(t))/2)<1e-13
        if n==2:
            assert abs(n*(1-loss)-(2-sqrt(2)))<1e-13
    if model=="parity":
        assert abs(curv+(1-float(t))/2)<1e-13
        assert abs(loss-1)<1e-13

for n in (2,3,17,2**33):
    for model in ("noisy","hidden","parity"):
        control(model,n)
print("Gaussian separator: exact local coefficient, hidden sign and parity pass")
