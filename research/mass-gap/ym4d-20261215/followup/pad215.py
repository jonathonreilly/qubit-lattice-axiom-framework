"""PD215. Exact padded two-sign test with nonconstant exterior weights."""
from fractions import Fraction as F
from itertools import product
from math import prod

signs = (-1, 1)
r, eta, field = F(3, 4), F(1, 128), F(1, 3)
# pi(u,h)=(1+field*u*h)/4, P(x,y)=pi(y)*(1+r*u*v+eta*h*l).
# Conditional hidden edge parameter z=eta/(1+r*u*v).
z = eta/(1-r)
alpha = 2*z
a = alpha**2
# One hidden spin. Its flip ratio has range width <=4z/(1-z^2).
# Two neighbors, distance >=1 from outer pins. The ratio of expectations
# differs from 1 by <=2*width*alpha*(1+z)/(1-z) <= 6*alpha^2.
width = 4*z/(1-z*z)
assert 2*width*alpha*(1+z)/(1-z) <= 6*alpha**2
b = (6*alpha**2)**2
theta = a+(1-a)*b
assert theta < 1
D = A = residual = wrong = norm = actual = F(0)
# R=2, k=j=1. Visible u is read on every slice; h is hidden.
# Sum the two exterior rows with their true conditional weights.
for u in product(signs, repeat=7):
    stats = {}
    for h in product(signs, repeat=7):
        # Keep integer weights. All factors have path-independent denominators.
        w = prod(3+x*y for x,y in zip(u,h))*prod(
            128+96*u[i]*u[i+1]+h[i]*h[i+1] for i in range(6))
        x,y = h[2],h[4]
        key = h[0],h[6]
        row = stats.setdefault(key, [0]*4)
        for i,v in enumerate((1,x,y,x*y)):
            row[i] += w*v
    n,x,y,xy = map(sum, zip(*stats.values()))
    norm += n
    actual += xy
    D += n-F(x*x,n)
    A += sum(F(p*p,m) for m,p,q,c in stats.values())-F(x*x,n)
    residual += xy-F(x*y,n)
    # A forced uniform law for the outer hidden signs changes the pairing.
    wrong += n*sum(F(p,m) for m,p,q,c in stats.values())*sum(
        F(q,m) for m,p,q,c in stats.values())/16-F(x*y,n)
    for m,p,q,c in stats.values():
        # Both residual variables are binary, so this tests maximal correlation.
        assert (m*c-p*q)**2 <= a*a*(m*m-p*p)*(m*m-q*q)
        for v in signs:
            for l,d,e,g in stats.values():
                ratio = F((m+v*p)*l, (l+v*d)*m)
                assert abs(ratio-1) <= 6*alpha**2
assert norm == 12**7 * 128**6
assert 0 < A <= b*D
assert 0 < residual <= a*(D-A)+A
assert (1-theta)*residual <= theta*(norm-actual)
assert wrong != 0  # The uniform exterior law does not give the same pairing.
print("PD215 exact fixed pins, mixed variance and false exterior law passed")
