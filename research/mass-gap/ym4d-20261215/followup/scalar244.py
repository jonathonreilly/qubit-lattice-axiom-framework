"""Finite controls for SD244. No simulation of Wilson dynamics."""
from math import asinh, sin, sinh, exp, cos, isclose, sqrt
from itertools import product

def control(m,g,r,mu):
    n=round(1/r)
    E=2*asinh(sqrt((mu*g)**2+12*sin(r/2)**2)/2)
    z=exp(-E)
    b=g*g/(2*sinh(E))
    raw=n+b*(n+2*sum((n-k)*z**k for k in range(1,n)))
    reflected=b*z**(2*m+1)*((1-z**n)/(1-z))**2
    D=lambda q:1+g*g/((mu*g)**2+16*sin(q/2)**2)
    return 1-D(2*r)/D(r), m*E, reflected/raw

m=256
rates=[control(m,g,r,mu) for g,r,mu in
       [(1/m,1/m,0),(1/m,1/m,1),(m**-2,m**-2,1),(m**-2,1/m,1)]]
for row in rates:
    print(*(f"{x:.9g}" for x in row))
assert rates[0][0]>.1 and rates[1][0]>.1
assert rates[2][1]<.01 and rates[2][2]>.03 and rates[3][2]<1e-6

for z,q in product([0.,.4,.9,.99],[.02,.1,1.,2.5]):
    D=(1-z)**2+2*z*(1-cos(q))
    exact=2*(cos(q)-z)/D+2/(1+z)
    split=2*(1-z)*(1+cos(q))/((1+z)*D)
    assert isclose(exact,split,rel_tol=1e-10)
    assert not isclose(exact,split*(1+z)+1,rel_tol=1e-8)
# Geometric shells can all be weak in relative terms at large susceptibility.
for J in (10,30,70):
    S=lambda q:1+sum(1/(1+4**k*16*sin(q/2)**2) for k in range(1,J+1))
    assert S(0)==J+1
    for l in range(1,J+3):
        r=2.**-l
        assert 0 <= S(r)-S(2*r) <= 1.01
# Adding a hidden constant to unit noise changes the normalized return.
for eps in (.1,.01,.001):
    n=round(eps**-2)
    assert isclose(n*n*eps**2/(n+n*n*eps**2),.5)
print("scalar tests passed")