"""Finite identities for the ordered-word and winding tests. No continuum limit."""
from fractions import Fraction as F
from itertools import product

# e^(ipx) at integer frequencies in units of pi/2, represented by four units.
roots = (1,1j,-1,-1j)
def t(x):
    return max(0, 5-abs(x))
def coef(p,u):
    # Translating the entire modulated bump back by u leaves the original bump.
    return sum(t(x-u+u)*roots[(p*(x-u))%4] for x in range(-8,9))

cases = 0
for ps in product(range(-3,4),repeat=3):
    orig = [coef(p,0) for p in ps]
    for j in range(3):
        for u in (-1,1,2):
            z = 1
            for p in ps[j:]:
                z *= coef(p,u)
            right = roots[(-sum(ps[j:])*u)%4]
            for g in orig[j:]:
                right *= g
            assert z == right
            cases += 1
    assert max(map(abs,ps)) <= 2*max(abs(sum(ps[j:])) for j in range(3))
assert coef(1,1) != coef(1,0)
print('Suffix modulation and suffix bound checked in',cases,'cases. Omitted phase fails.')

def disc(a,b):
    return sum((u-v)**2/(2*(u+v)) for u,v in zip(a,b) if u+v)
p = [F(1,2)]*2
assert disc([F(1),F(0)],p) == F(1,3)
for k in range(2,100):
    e=F(1,k)
    u=[1-e,e]
    split_a=[u[0]/3,2*u[0]/3,u[1]/4,3*u[1]/4]
    split_b=[F(1,4)]*4
    assert disc(u,p) <= disc(split_a,split_b)
    assert disc(u,p) == (1-2*e)**2/((3-2*e)*(1+2*e))
assert disc(p,p)==0 and disc([1,0],[1,0])==0
print('Two-cell limit 1/3 and coarsening exact. Removing the sign asymmetry gives zero.')

for length in range(2,10):
    # All temporal copies of a center change cancel in each crossed square.
    signs=[-1]*length
    assert all(signs[j]*signs[(j+1)%length]==1 for j in range(length))
    signs[0]=1
    assert not all(signs[j]*signs[(j+1)%length]==1 for j in range(length))
print('One-row twist fails the temporal face test.')
