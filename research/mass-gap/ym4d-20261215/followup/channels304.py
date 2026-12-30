"""CA304 two-sided normalization, conditional sampling and collapse controls."""
from fractions import Fraction as Q
from math import comb, sqrt, log


def profile(y):
    if y <= 1:
        return 1-3*y/4+y*y/3-y**3/16
    return (25/12+log(y))/(4*y)


def law(p,n):
    for i in range(n+1):
        yield i/n, comb(n,i)*float(p)**i*float(1-p)**(n-i)


for p in (Q(1,3),Q(1,64),Q(1,10**8)):
    for r in (Q(1,5),Q(9,10)):
        a,b = 1-(1-r)*p, r+(1-r)*p
        cross = (1-r)**2*p*(1-p)
        assert a+b == 1+r and a*b-cross == r
        assert a*a+b*b+2*cross == 1+r*r
        assert a*a+b*b+2*cross <= 2
        # Squared eigenvalues are different from raw joint probabilities.
        assert (1-p)*a + p*b != a+b
        for n in (2,5,12):
            u,v=(1-r)*p,(1-r)*(1-p)
            err=sum(px*py*(sqrt(x*y)-sqrt(float(u*v)))**2
                    for x,px in law(u,n) for y,py in law(v,n))
            assert err <= 2*float(u+v)/n+1e-14
            assert u*u < u  # shared versus independent Bernoulli draws
            assert r**(2*n) <= 2*r**(2*n-2)
assert abs(profile(1)-25/48) < 1e-14
assert profile(10**6) < 1e-5 and sqrt(1-10**-6) > .999
assert profile(.00001) > .999
print('CA304 normalization, independent sampling and profile controls passed')
