"""LP292. Exact product tests. No Wilson sampling."""
from fractions import Fraction as Q
from itertools import product
from math import prod, factorial

b, d = 128, 2*128*18
assert 3*(d+1)<b*b
assert 4/(1-Q(9,b))<8
assert sum(Q(5**i,factorial(i)) for i in range(10))>b
p = 6
deltas = [Q(1,20+i) for i in range(p)]
def haar(f):
    return sum(f(x) for x in product((-1,1),repeat=p))/2**p
def coeff(x,w):
    row = [Q(1)]
    for j in range(p):
        v = deltas[j]*x[j]*(-1 if w and j%2 else 1)
        row = [a+v*b for a,b in zip(row+[0],[0]+row)]
    return row

for w in (0,1):
    def law(x):
        return sum(coeff(x,w))
    inv = prod(1/(1-t*t) for t in deltas)
    assert haar(law)==1 and haar(lambda x:1/law(x))==inv
    for z in (2,-2,0):
        def value(x):
            return sum(c*z**j for j,c in enumerate(coeff(x,w)))
        assert haar(lambda x:value(x)**2/law(x))==prod(
            1+(z-1)**2*t*t/(1-t*t) for t in deltas)
    for k in range(p):
        tail = haar(lambda x:sum(coeff(x,w)[k+1:])**2/law(x))
        assert tail<=prod(1+9*t*t/(1-t*t) for t in deltas)/4**k
    for f in [lambda x:int(sum(x)==p),sum,prod]:
        mu = haar(lambda x:f(x)*law(x))
        var = haar(lambda x:(f(x)-mu)**2*law(x))
        assert (mu-haar(f))**2<=(inv-1)*var
assert haar(lambda x:Q(x[0]))==0
assert haar(lambda x:x[0]*(sum(coeff(x,0))+sum(coeff(x,1))))!=0
for m in (32,128,512):
    assert (1-Q(1,m))**(2*m)<Q(1,4)
    assert 1-(1-Q(1,m*m))**(2*m)<=Q(2,m)
print("LP292 product, coefficient, marginal and sign controls passed")
