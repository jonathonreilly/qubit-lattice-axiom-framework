"""CB282. Exact checks, including a wrong one-character extrapolation."""
from fractions import Fraction as F
from math import prod, comb, isqrt
from itertools import product

def sign(z):
    return (-1)**z.bit_count()

a = F(1,13)
for labels in product(range(4), repeat=4):
    moments = []
    words = [z for z in range(16) if all(
        sum(((z>>j)&1)*((labels[j]>>k)&1) for j in range(4)) % 2 == 0
        for k in range(2))]
    for b in range(16):
        s = [sum(sign(b & (1<<j)) for j,v in enumerate(labels) if v == l)
             for l in range(4)]
        co = [sum(sign(z & b) for z in words if z.bit_count()==p)
              for p in range(5)]
        assert co[0] == 1 and co[1] == s[0]
        assert 2*co[2]-co[1]**2 == sum(x*x for x in s[1:])-4
        moments.append(a*s[0] + 3*a**2*F(sum(x*x for x in s[1:])-4, 2))
        direct = sum(c*a**p for p,c in enumerate(co))
        other = sum(prod(1+a*sign(b & (1<<j))*sign(t & v)
                         for j,v in enumerate(labels)) for t in range(4))/4
        assert direct == other > 0

    count = [labels.count(i) for i in range(4)]
    mu = -F(3,2)*a*a*count[0]
    assert sum(moments)/16 == mu
    assert sum((x-mu)**2 for x in moments)/16 == (
        a*a*count[0]+9*a**4*sum(comb(i,2) for i in count[1:]))
for length in range(1, 64):
    sixth = sum(comb(length,j)*(2*j-length)**6 for j in range(length+1))
    assert sixth <= 15*length**3*2**length
# A finite example of the bias in both directions, with even checks.
def even_weight(x, k, n):
    return ((1+x)**k*(1-x)**(n-k)+(1-x)**k*(1+x)**(n-k))/2

p = 40
rho = F(99999,100000)
for k in (0, 10):
    u = even_weight(F(1,10), k, 20)**p
    v = (rho**3*even_weight(F(1,5), k, 20))**p
    assert max(u,v)/(u+v)>F(99,100)
    assert (v>u) == (k==0)
    assert 1/(1+rho**(3*p)) < F(51,100)
for n in range(1,128):
    assert comb(n,n//2)**2*n <= 4**n
    # Interval in the square, including the possible atom at zero.
    for start in (0,3,n*n//2):
        for width in (1,2,4,23):
            assert sum(start <= t*t <= start+width
                       for t in range(-n,n+1)) <= 2*(1+isqrt(width))

clo = 11/(3*F(22,7)**2)
chi = 11/(3*F(31415,10000)**2)
assert 4-F("10.74")*chi > F(".009")
assert 1+3*(F(3,2)-F("5.37")*clo) < 0
print("CB282 passed. Constraint expansion, second log coefficient, interval counts and bias.")
