"""CB246 finite checks. Run python3 -E critic246_bond.py."""
from fractions import Fraction as Q
from math import cos, sin, sqrt, exp, log, expm1, pi
for M in [40, 400, 4000]:
    for b in [Q(1, M**7), Q(1, M**6)]:
        z = Q(1, M**8)
        a, c = z/(b+z), b*z/(1+b*z)
        p = (b*b+b*z)/(1+2*b*z+b*b)
        r = 1-a-c
        assert p*a == (1-p)*c
        assert a*a/(1-p) + c*c/p == (1-r)**2
        assert c-p == -r*p and 1-a-p == r*(1-p)
        assert a*a + c*c < (1-r)**2
# Direct integration substitute with a positive finite mixture of directions.
# The global upper is the sum of the weights, without any asymptotic input.
for beta in [1, 7, 100]:
    for i in range(31):
        x = 2*pi*i/31
        w = [.3, .5, .2]
        y = [-.1, 0, .7]
        z = [a*exp(beta*(cos(x-b)-1)) for a,b in zip(w,y)]
        slope = sum(-beta*sin(x-b)*a for a,b in zip(z,y))/sum(z)
        assert slope*slope <= 2*beta*log(1/sum(z)) + 1e-12
        u = x+slope/beta
        high = sum(a*exp(beta*(cos(u-b)-1)) for a,b in zip(w,y))
        assert log(high/sum(z))+1e-12 >= slope*slope/(2*beta)
for m in [10,100,1000,10000]:
    for E in (1/m, 1/m**2):
        r, beta = exp(-E), 4*log(4*m)
        sigma2 = r/(-beta*expm1(-2*E))
        price = beta*r*sigma2
        assert abs(price*expm1(2*E)-1) < 1e-12
        assert (price > m) == (E < 1/m)
print("CB246 balance, geodesic ascent and Gaussian price OK")
