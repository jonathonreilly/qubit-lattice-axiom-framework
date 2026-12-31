"""Exact finite algebra checks for HP322. No Wilson samples."""
from fractions import Fraction as F
from itertools import product

for j in range(8):
    b = 3
    r = b*2**j
    assert b + sum(b*2**i for i in range(j)) == r
    # Six times the gain in the sum is 4-p > 0.
    for J in (1, 2, 5, 50):
        p = 2 + F(1, 2*J)
        assert 4-p >= F(3, 2)

for n in range(1, 9):
    x = [(-1)**j * F(j+1, j+2) for j in range(n)]
    sixth = sum(sum(s*v for s,v in zip(z, x))**6
                for z in product((-1,1), repeat=n))/2**n
    benchmark = sum(v*v for v in x)**3
    assert benchmark <= sixth <= 15*benchmark
    # Two labels at each site, one selected using its disclosed sign.
    u = [F((i*5+2)%7-3, i+1) for i in range(2*n)]
    average = sum(u)/(2*n)
    total = F(0)
    for z in product((-1,1), repeat=n):
        mass = [F(1+s*z[j], 2*n) for j in range(n) for s in (1,-1)]
        assert sum(mass) == 1 and sum(abs(v-F(1,2*n)) for v in mass) == 1
        total += (sum(v*w for v,w in zip(mass,u))-average)**6
    assert total/2**n <= F(15, n**3)*sum(v**6 for v in u)/(2*n)
print("HP322 finite geometry, sign moments and adaptive counterexample passed")
