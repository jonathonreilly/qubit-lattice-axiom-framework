"""PG121. Geometry, exponents and independent Poisson comparison. Python 3."""
from itertools import combinations
from fractions import Fraction as F
from math import cos, exp, pi, factorial, comb

def shift(p, i, s):
    return tuple(x+(s if k==i else 0) for k,x in enumerate(p))

def boundary(p, axes):
    return {(shift(p,i,s),tuple(k for k in axes if k!=i))
            for i in axes for s in (0,1)}

zero = (0,)*4
for axes in combinations(range(4),2):
    a = (zero,axes)
    lists = [boundary(shift(zero,i,s),tuple(sorted((*axes,i))))-{a}
             for i in range(4) if i not in axes for s in (-1,0)]
    assert all(len(t)==5 for t in lists)
    assert len(set.union(*lists))==20
    for b in set.union(*lists):
        assert sum(b not in t for t in lists)==3
assert 2+15*(1-cos(pi/10))>2.73>2.24>1+pi*pi/8
w, r = F(1,4), F(15,4)
assert 3*(1-w)+4*w-r == -F(1,2)
assert 4+4*w-2*r == -F(5,2)
for u in (0.01,0.125,0.25,1.0):
    p = [1-u,u]+[0.]*62
    q = [exp(-u)*u**i/factorial(i) for i in range(64)]
    tv = sum(abs(a-b) for a,b in zip(p,q))/2
    assert abs(tv-u*(1-exp(-u))) < 1e-14 and tv <= u*u
for n in (10,40,100):
    mass = lambda v,k: comb(n,k)*v**k*(1-v)**(n-k) if k<=n else 0.
    tv = sum(abs(mass(1/n,k)-exp(-1)/factorial(k)) for k in range(128))/2
    assert tv < 1/n
    # Conditional independence with one shared bit of intensity 0 or 2.
    assert (1+mass(2/n,0))/2-exp(-1) > .15
    # Counting every defect twice forbids count one even with mean two.
    assert 2*exp(-2)>.27
print('PG121 cube lists, powers, Poisson comparison, mixing and parity controls pass')
