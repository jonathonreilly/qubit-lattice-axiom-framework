"""CL225. Exact small traces and spectral tests. Run with Python 3."""
from fractions import Fraction as F
from itertools import product
from math import exp, sqrt

def mul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)]
            for row in a]

def trace_power(a,n):
    u = [[1,0],[0,1]]
    for _ in range(n):
        u = mul(u,a)
    return u[0][0]+u[1][1]

# Non-symmetric mark on one true step. Compare all cyclic words.
K = [[F(3,4),F(1,4)],[F(1,4),F(3,4)]]
G = [[1,3],[2,1]]
D = [[K[i][j]*G[i][j] for j in range(2)] for i in range(2)]
for k in (1,2,4):
    n = 2*k
    a = b = 0
    for word in product(range(2),repeat=n):
        p = q = 1
        for t in range(n):
            i,j = word[t],word[(t+1)%n]
            p *= K[i][j]
            q *= G[j][i] if t%2 else G[i][j]
        a += p*q
        b += p
    assert a == trace_power(mul(D,list(zip(*D))), k)
    assert b == trace_power(K,n)
    assert a != trace_power(D,n)  # reflection matters

last = 0
for beta in (3., 8., 16., 32.):
    r = exp(-1/beta)
    e = exp(-beta)
    rho = (1+r+sqrt((1-r)**2+4*e**2))/2
    p = e**2/((rho-r)**2+e**2)
    lower = (1-p)*(rho-r)*exp(.5*beta)/rho
    assert lower > last and (1+r-rho)/rho > .5
    last = lower
assert last > 100000
# Doubled operator error beats both enlarged spectral margins.
for j in range(3,40):
    err = F(2,2**(5*j))
    lo,hi = F(1,2**(3*j)), F(1,2**(2*j))
    assert lo-F(1,2**(4*j)) > err and F(1,2**j)-hi > err
    assert lo-F(1,2**(4*j)) < F(1,2**j)  # slow error fails
print("CL225 checks passed. Last one-sided lower",last)
