"""Finite exchange checks. Exact rational path weights, no Wilson simulation."""
from fractions import Fraction as F
from itertools import product
from math import exp, log, log1p

def rejection(pi, c, trials):
    # Direct enumeration with the two-record law, in transition coordinates.
    n = len(pi)
    t = range(n)
    joint = [[(1-c)*x*y + (c*x if i == j else 0)
              for j,y in enumerate(pi)] for i,x in enumerate(pi)]
    h = [[0]*n for _ in t]
    for i,j in product(t, repeat=2):
        a = sum(min(joint[i][j]*joint[u][v], joint[i][v]*joint[u][j])
                for u,v in product(t, repeat=2))
        assert 0 <= a <= pi[i]*pi[j]
        rej = 1-a/joint[i][j]
        h[i][j] = joint[i][j]*rej**trials/pi[i]
        assert joint[i][j]-h[i][j]*pi[i] <= trials*pi[i]*pi[j]
    for i,j in product(t, repeat=2):
        assert h[i][j]*pi[i] == h[j][i]*pi[j]
    return h

def advance(h, f, k):
    for _ in range(k):
        f = [sum(x*y for x,y in zip(row, f)) for row in h]
    return f

def inner(pi, f, g):
    return sum(x*y*z for x,y,z in zip(pi, f, g))

c = F(1, 64)
for p in (F(1,2), F(1,17), F(1,10**8)):
    pi = [1-p, p]
    h = rejection(pi, c, 1)
    assert h == [[c*p,0],[0,c*(1-p)]]
    ones = [1,1]
    for k in (1, 4, 20):
        prob = inner(pi, ones, advance(h, ones, k))
        assert prob == (1-p)*(c*p)**k + p*(c*(1-p))**k
    print('rare', p, 'single failure', inner(pi, ones, advance(h, ones, 1)),
          'long root', max(h[0][0], h[1][1]))

pi = [F(3,5), F(1,4), F(3,20)]
ones = [1]*len(pi)
d = 1-c+c/min(pi)
for trials in (1, 3):
    h = rejection(pi, c, trials)
    for k in (2, 4, 6):
        prob = inner(pi, ones, advance(h, ones, k))
        for f in product(range(-2,3), repeat=len(pi)):
            assert inner(pi, f, advance(h, f, k+2)) <= d*prob*inner(pi,f,f)
print('three-state even-power inequality holds on the signed grid')
# For p=exp(-L) use a stable analytic upper and lower on the log-sum.
for L,k in ((100,100), (100,10000), (1000,10**6)):
    b = log1p(-exp(-L))
    lo = max(b-k*L, -L+k*b)
    print('L', L, 'k', k, 'root / c in [%.7f, %.7f]' %
          (exp(lo/k)-1e-7, exp((lo+log(2))/k)+1e-7))
