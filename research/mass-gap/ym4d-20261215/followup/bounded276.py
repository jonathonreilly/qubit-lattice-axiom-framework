"""Exact checks for AB276."""
from fractions import Fraction as F
eta = F(1,10**8)
c = F(19,20)
assert 1-c*c < F(5,16)**2
for x,y,b in [(F(949,1000),F(3152,10000),500000),
              (F(61,100),F(79,100),20)]:
    assert y*y < 1-x*x
    d = c*y - F(5,16)*x
    assert d>0 and d*d/4 > F(1,b)
assert F(1,20)>F(288,6000) and F(4,5)**3>F(1,2)
assert 1+16*F(5,3) < 28
assert (500000**2 + 5*6000**2)*eta**2 < F(1,32)
assert (500000+5*6000+28)*eta < F(1,32)

def passes(n,w,c):
    A,B = 1+(n-1)*w,(n-1)**2*(1-w)
    u = (n*c)**2-A-B
    return u<=0 or 4*A*B>=u*u

# At N=2^216, 1+log N lies in (150,151) since .69<log 2<.694.
# This gives B in [1/6,1/5] or [1/36,1/25].
n = 2**216
for i in (1,2):
    lo,hi = F(1,6**i), F(1,5**i)
    assert passes(n,hi/20,1-lo/20)
    assert not passes(n,lo/5,1-hi/20)
    assert not passes(n,1-c*c+c*c*lo/20,c)
# AR276 squared comparison after multiplying by sqrt(1+2 log y).
assert F(4,25)*(2+F(1,8)) < (F(3,5)-F(1,1000))**2
# Two-route sign calculation by summation under the finite circle.
for u in (F(9,10),F(99,100)):
    r = u*u
    for j in (8,16):
        for a in range(j//2-1):
            d = u**(2*a+1)
            e = u**(2*j-2*a-1)
            law = {(x,y):(1+x*y*d)*(1+x*y*e)/(4*(1+r**j))
                   for x in (-1,1) for y in (-1,1)}
            assert sum(law.values()) == 1
            assert sum(x*y*p for (x,y),p in law.items())==(d+e)/(1+r**j)>=d
            # Gaussian covariance with formal e^{-omega}=r
            C = lambda k:(r**k+r**(j-k))/(1+r**j)
            assert (C(a)+C(a+1))**2 >= r**(2*a+1)*(r+2+1/r)
print("AB276 exact constants and both sides of calibrated copy comparison passed")
