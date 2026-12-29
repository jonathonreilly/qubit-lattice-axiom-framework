"""DP256. Decimal arithmetic on the constants, not a Wilson calibration."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as Q
getcontext().prec = 65
a = D(4)/7
k = 1/a
u = D('.0198')
s = D(1)/31
f = lambda x: (1+x).ln()-a*(1+x**k).ln()
assert f(s**(D(8)/7)) < f(u) < (1+s**(D(8)/7)).ln()
assert 3-4*u.ln()*u**D('.75')+u.ln()/(1+u) < D('-.017')
assert 1/(1+(D(1)/30)**(D(8)/7))-4*(D(1)/30)**(D(6)/7) > 0
assert Q(31**2+1,32**2) == Q(481,512)
assert 21*(-D(44)/7).exp() > s
assert (1+D('1e-5'))**38-1 < D('.0004')
for n in range(2,65):
    x = [s*2*j/(n*(n+1)) for j in range(1,n+1)]
    g = (1+sum(y**(D(8)/7) for y in x)).ln()
    h = (1+sum(y*y for y in x)).ln()
    assert g-a*h < f(s**(D(8)/7))
    assert g-a*h >= f(g.exp()-1)
print('DP256 constants and sign-sensitive initial subtraction passed')
