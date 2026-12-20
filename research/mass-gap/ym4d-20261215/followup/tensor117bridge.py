"""Checks for TP117's optional Schatten estimate, with no external packages."""
from math import sqrt, log
from fractions import Fraction as F
for p in [(1, 8, 14, 9), (1, 1, 1, 1), (1000, 1, 1,  100)]:
    m = sum(p)
    a,b,c,d = [v/m for v in p]
    q = ((a+b)*(a+c),(a+b)*(b+d),(c+d)*(a+c),(c+d)*(b+d))
    disc = sqrt(max(0.,1-4*(sqrt(a*d)-sqrt(b*c))**2))
    eig = [(.5+.5*disc),(.5-.5*disc)]
    for t in (0.5,0.25,0.125):
        g = sum((pi/m)**(1-t)*qi**t for pi,qi in zip(p,q))
        lower = sum(x**(1+t) for x in eig)
        assert lower <= g + 1e-12
        if t==.5:
            assert sum(x*x for x in eig)**.75 <= g+1e-12

# Test the limit of the high-rank example and R^3 < m^3 at the larger radius.
for n in (100, 1000):
    s = .25
    mu = 1/(1+s*s)
    surrogate = n*(1-mu**(1+1/n)-(1-mu)**(1+1/n)*2**(-2*n))
    assert surrogate > .05*n > log((1+s)**2*mu)
assert 3 * F(25,4) * F(1,12) == F(25,16) < 3
print('TP117 fractional Schatten, large-rank loss and enlarged radius slack pass')
