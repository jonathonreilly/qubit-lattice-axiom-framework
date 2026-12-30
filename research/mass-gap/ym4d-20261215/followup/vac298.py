"""VM298 finite diagnostics. No Wilson limit or inverse-norm claim."""
from fractions import Fraction as F
from itertools import product

# Hellinger and arbitrary prior on two noisy laws with rational square roots.
p, q = (F(9,25), F(16,25)), (F(16,25), F(9,25))
aff = F(24,25)
for k in range(1,7):
    distance = 2*(1-aff**k)
    assert distance <= 2*k*(1-aff)
    for prior in (F(1,2), F(1,10**6)):
        explained = F(0)
        for bits in product((0,1), repeat=k):
            n = sum(bits)
            a = p[0]**(k-n)*p[1]**n
            b = q[0]**(k-n)*q[1]**n
            explained += prior*(1-prior)*(a-b)**2/(prior*a+(1-prior)*b)
        assert explained <= 2*distance

# Link-product ambiguity using unit quaternions, coordinates scaled by 5.
def mul(a,b):
    w,x,y,z = a
    t,u,v,s = b
    return (w*t-x*u-y*v-z*s, w*u+x*t+y*s-z*v,
            w*v-x*s+y*t+z*u, w*s+x*v-y*u+z*t)

def choices(u,v):
    w = mul(u,v)
    r = (w[0],-w[1],-w[2],-w[3])
    return {mul(w,r), mul(mul(v,u),r)}

u,v,w = (3,4,0,0),(3,0,4,0),(3,0,0,4)
a,b = choices(u,v),choices(u,w)
assert len(a) == len(b) == 2
assert a & b == {(625,0,0,0)}
assert len(a & a) == 2
assert F(11,24) < F(5,8)
print("VM298: Hellinger powers, rare prior and display intersection OK")
