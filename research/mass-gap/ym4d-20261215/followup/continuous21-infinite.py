"""Finite source/rooted-wrap and cylinder-gap controls for CI21."""
from fractions import Fraction as F
from itertools import product
from math import e, exp, log, pi

D=144
eps=1/(100*D*D)
q=2*e*eps/(1-2*e*eps*D*D)
b=((1+q)/(1-q))**40-1
assert q < 1/(2*D) and b < .001 and 1-9*b-9*b*b > .99
print("Uniform finite local source and equal-time plaquette variance constants: pass")

# Exact weighted circle and source x0*x2, with independent fair base variables.
a=F(1,20)
for m in (6,8,10):
    den=F(0); num=F(0)
    for x in product((-1,1),repeat=m):
        w=F(1)
        for j in range(m):
            w *= 1+a*x[j]*x[(j+1)%m]
        den+=w
        num+=x[0]*x[2]*w
    den/=2**m
    num/=2**m
    assert den==1+a**m and num==a**2+a**(m-2)
    # source circle correction is genuinely nonzero from the wrapping path
    assert num/den != a*a
    # direct source (m-2) wrapping correction is below general Cauchy bound
    assert abs(num/den-a*a) <= 4*F(1,2)**(m-2)
# leading Taylor terms coincide below reverse-arc length, fail at that length.
# m=6 reaches degree 4 by its reverse arc; m=8 does not.
def coeff(m,k):
    terms={2:1,m-2:1}
    if m-2==2: terms[2]=2
    out=F(0)
    for j in range(k//m+1):
        if k-j*m in terms: out+=(-1)**j*terms[k-j*m]*a**k
    return out
assert all(coeff(6,k)==coeff(8,k) for k in range(4))
assert coeff(6,4)!=coeff(8,4)
print("Exact interacting circle source; prewrap Taylor cancellation and wrapping failure: pass")

# Centered semigroup norm inequality in an elementary diagonal Hamiltonian.
g=log(2)/(2*log(32/eps))
c=[.2,.3,.4]
for t in (.1,1,10):
    norm2=sum(x*x for x in c[1:])
    out2=sum(x*x*exp(-2*t*E) for x,E in zip(c[1:],[g,2*g]))
    assert out2 <= exp(-2*t*g)*norm2 + 1e-15
    n=10000
    massless=4*pi/n
    assert massless<g and exp(-2*t*massless)>exp(-2*t*g)
print("Uniform centered reflection-semigroup contraction versus massless-volume control: pass")
