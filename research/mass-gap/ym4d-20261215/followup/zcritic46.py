"""ZC46. Finite algebra and occupancy tests. No Wilson sampling."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, factorial

def occupancy(word):
    ans=1
    for n in Counter(word).values():
        ans*=n**n
    return ans

def series(M, v):
    # [x^v] (sum_b b^b x^b/b!)^M
    a=[F(b**b,factorial(b)) for b in range(v+1)]
    p=[F(1)]+[F(0)]*v
    for _ in range(M):
        p=[sum(p[i]*a[j-i] for i in range(j+1)) for j in range(v+1)]
    return p[v]*factorial(v)/M**v

for M,v in product(range(1,6),range(1,7)):
    b=series(M,v)
    assert b==F(sum(map(occupancy,product(range(M),repeat=v))),M**v)
    assert b<=3**v*F(factorial(v)*comb(M+v-1,v),M**v)
    assert b<=3**v*(1+F(v-1,M))**v
print('30 occupancy moments equal their rational power-series values')

for M,v in [(2,4),(3,3),(4,2)]:
    cubes=product(product(range(M),repeat=3),repeat=v)
    raw=sum(occupancy(x)*occupancy(y)*occupancy(z) for x,y,z in
            (zip(*word) for word in cubes))
    assert F(raw,M**(3*v))==series(M,v)**3
    print('3D product moment',M,v,series(M,v)**3)
# Cauchy *after* summing tuples would involve the square of the occupancy
# product. Even one fully collapsed projected axis defeats an exponential bound.
for M in (2,4,8,16):
    v=M
    assert F(M*v**(2*v),M**v)==M**(v+1)
    assert series(M,v)<6**v
print('collapsed one-axis lower contribution to second moment M^(M+1)')

# Verify the cyclic nearest-distance bound for a rational upper weight.
# (1+d)^(-4/3) <= (1+d)^(-1) there. Check the gap expansion with ties.
for r,q in [(2,1),(3,2),(4,3),(5,2)]:
    for word in product(range(r),repeat=2*q):
        a=sorted(word)
        gaps=[y-x for x,y in zip(a,a[1:]+[a[0]+r])]
        for j,x in enumerate(a):
            exact=min(min(abs(x-y), r-abs(x-y)) for i,y in enumerate(a) if i!=j)
            assert exact==min(gaps[j-1],gaps[j])
    for signs in product([0,1],repeat=2*q):
        assert len({(j-s)%(2*q) for j,s in enumerate(signs)})>=q
print('cyclic nearest gaps and q-gap selection including ties passed')

# Exact polynomial certificate for the even contact estimate. Write z=t^64,
# eta=1/64. Divide the proposed lower-bound residual by 1-t.
k=8
c=comb(2*k,k)
p=[0]*(64*k+1)
p[0]=3*c
p[64]=c
for j in range(1,k+1):
    p[64*j-1]+=8*(-1)**j*comb(2*k,k+j)
assert sum(p)==0
# Nonnegative Bernstein coefficients on [0,1] after division.
from itertools import accumulate
b=list(accumulate(p))[:-1]
n=len(b)-1
assert all(sum(b[i]*comb(n-i,j-i) for i in range(j+1))>=0 for j in range(n+1))
assert 4*(2**(2*k)-c)<=64*c
print('exact k=8 even contact residual positive on [0,1) by Bernstein coefficients')

# Independent hidden level x=L^-2, a vanishing overlap, and late crossover.
for j in range(2,13):
    L=2**j
    x=F(1,L**2)
    assert x>F(1,L**3)
    assert x*F(1,L**8)<F(1,L**3)
    # If the other energy is 1, at 16 log L the original fast contribution
    # is at most L^-7 times the slow one for L>=4.
    assert 16*(1-x)-8>=7
print('visible L^-2 level fails cubic rate at bounded D, L^-8 weight can pass')
