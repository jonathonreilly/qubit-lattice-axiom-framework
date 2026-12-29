"""Exact algebraic controls for TE274. Run with Python 3, standard library."""
from fractions import Fraction as F
from itertools import product

# A latent pair of iid arms with a noisy proxy of the latent sign.
signs = (-1, 1)
def law(y, z, a, b):
    return F(1, 2) * (1 + F(1, 2)*y*z)/2 * (1 + F(3, 5)*y*a)/2 * (1 + F(3, 5)*y*b)/2

pts = list(product(signs, repeat=4))
assert sum(law(*p) for p in pts) == 1
mu = {z: 2*sum(law(y,w,a,b)*a for y,w,a,b in pts if w == z) for z in signs}
P = {(z,a,b):sum(law(y,z,a,b) for y in signs) for z,a,b in product(signs,repeat=3)}
Q = {(z,a,b):F(1,8)*(1+a*mu[z])*(1+b*mu[z]) for z,a,b in P}
for z,a in product(signs, repeat=2):
    assert sum(P[z,a,b]-Q[z,a,b] for b in signs) == 0
def drop(fn):
    return sum((P[p]-Q[p])*fn(*p) for p in P)
c = drop(lambda z,a,b:a*b)
var = sum(law(y,z,a,b)*(F(3,5)*y-mu[z])**2 for y,z,a,b in pts)
assert c == var == F(27,100)
assert drop(lambda z,a,b:(z-2*(a+b))**2) == 8*c
assert drop(lambda z,a,b:(3*z+a+b)**2 + 5*z*a - z*b) == 2*c
assert drop(lambda z,a,b:(3*z+a+b)**2) != 4*c
# Omitting the unsplit mixed term would miss a positive cost.
assert drop(lambda z,a,b:z*(a+b)+F(2,7)*a*b) == F(2,7)*c > 0
p = F(2151298712,10**10)
assert F(12,5) > (5-p)/2 > F(239,100)
# A positive heat increment can vanish in the slow-bit limit.
for m in (8,16,32):
    r = 1-F(1,m*m)
    assert 1 < (1+r**(m-1))/(1+r**m) < 1+F(1,m*m)
    assert 1+r**m > F(10,9)
print("TE274 algebra and adverse controls passed")
