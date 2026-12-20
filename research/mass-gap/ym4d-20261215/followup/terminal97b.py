"""Exact, finite algebra checks for the terminal proof. No Wilson quadrature."""
from fractions import Fraction as F
from itertools import product
from math import lcm, prod

I = range(3)
u, v = [F(t, 3) for t in (2, 1, 2)], [F(t, 3) for t in (1, 2, -2)]
r = F(13, 20)
A = [[F(3, 5)*(i == j)+F(2, 5)*u[i]*u[j]+F(1, 20)*v[i]*v[j]
      for j in I] for i in I]

def apply(B, x):
    return [sum(b*t for b,t in zip(row,x)) for row in B]

assert apply(A,u) == u and apply(A,v) == [r*t for t in v]
assert all(a > 0 for row in A for a in row)
h = list(map(abs,v))
b = apply(A,h)
c = sum(x*y for x,y in zip(h,b))
q = [[A[i][j]*h[i]*h[j]/c for j in I] for i in I]
p = list(map(sum,q))
M = [[q[i][j]/p[i] for j in I] for i in I]
assert sum(p) == 1 and p != [x*x for x in h]
assert all(p[i] >= r*h[i]**2 and p[i]*M[i][j] == p[j]*M[j][i]
           for i,j in product(I, repeat=2))
# Exponentiate after clearing rational weights. No logs or rounding.
d = lcm(*(x.denominator for row in q for x in row))
lhs = prod((A[i][j]/M[i][j])**int(d*q[i][j]) for i,j in product(I,repeat=2))
rhs = c**d * prod((p[i]/h[i]**2)**int(d*p[i]) for i in I)
assert lhs == rhs and lhs > c**d
f = [0,-1,4]
g = apply(M,f)
fails = 0
for path in product(I, repeat=6):
    diff = sum(f[j]-g[i]-(f[i]-g[j]) for i,j in zip(path,path[1:]))
    a,b = path[0],path[-1]
    res = f[b]-g[b]-f[a]+g[a]
    assert diff+res == 2*(f[b]-f[a])
    fails += int(diff != 2*(f[b]-f[a]))
assert fails
print('q, entropy and positive divergence exact. Paths tested',3**6,'boundary omissions caught',fails)

k,m = F(1,6), F(7,24)
assert max(3*k-F(1,2),4*k-1,3*k-2*m) <= 0
assert m-k == 1-3*m == F(1,8)
assert m > F(1,4) and k+2*m < 1
assert 3*(k+F(1,100)) > F(1,2)
assert F(99,100)**2-F(1,100)**2 == F(49,50)
print('Block, taper, amplification and good-set powers exact. Oversized initial block rejected.')
