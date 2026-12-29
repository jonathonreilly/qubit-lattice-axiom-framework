"""Exact finite checks for GP274. Python 3, no dependencies."""
from fractions import Fraction as F
from itertools import product

def ret(t, k):
    return F(1,2)**t + F(1,2)**k*F(3,4)**t

for k in (12,40,90):
    assert ret(k,k)/ret(k-1,k) < F(51,100)
    assert F(74,100) < ret(4*k+1,k)/ret(4*k,k) < F(3,4)
    # Moving the overlap limit inside the waiting-time limit loses the state.
    assert ret(k+1,k*k)/ret(k,k*k) < F(51,100)

pts=list(product((-1,1),repeat=4))
for a,b in ((F(0),F(0)),(F(1,4),F(-1,4)),(F(1),F(-1))):
    def weight(x,y,z,w):
        return (1+a*x)*(1+b*y)*(1+a*z)*(1+b*w)/16
    assert sum(weight(*p) for p in pts)==1
    assert sum(weight(x,y,z,w)*(x-y)*(z-w) for x,y,z,w in pts)==(a-b)**2
    if a==b:
        assert sum(weight(x,y,z,w)*(x-y)**2 for x,y,z,w in pts)==2
# Static sign visible only to the paired reading.
for sign in (-1,1):
    assert sum(sign*x for x in (-1,1))==0
    assert sum(x*sign*x for x in (-1,1))==2*sign
# Near cancellation: no deterministic lower at a selected seed.
assert (F(1)+F(-1))**2==0 < F(1)**2+F(-1)**2
# The index choice is shared even when the four fields are independent.
weights = (F(1,8), F(1,8))
differences = (F(-1), F(1))
assert sum(p*d*d for p,d in zip(weights,differences))==F(1,4)
assert sum(p*d for p,d in zip(weights,differences))**2==0
print("GP274 late weights, paired static sign and independent replicas passed")
