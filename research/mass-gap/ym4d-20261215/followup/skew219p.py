"""Small exact controls for SA219p. Run with Python 3, no external data."""
from fractions import Fraction as Q
from itertools import product
from math import prod, log, pi, sin, ceil

# Start with adjacent sites coupled through the magnetic half weight.
states = tuple(product(range(2), repeat=2))
C = ((3, 1), (1, 2))
L = (((1, 2), (-1, 3)), ((1, -3), (2, 1)))
D = (1, 2, 3, 1)
t = [[D[i]*D[j]*prod(C[a][b] for a,b in zip(x,y))
      for j,y in enumerate(states)] for i,x in enumerate(states)]
def matmul(a,b):
    return [[sum(a[i][j]*b[j][k] for j in range(4))
             for k in range(4)] for i in range(4)]
def reverse(a):
    return [list(y) for y in zip(*a)]
def sub(a,b):
    return [[x-y for x,y in zip(r,s)] for r,s in zip(a,b)]
def bond(i,j,v):
    a,b = states[i][v],states[j][v]
    return Q(L[v][a][b],C[a][b])
cinv = ((Q(2,5),Q(-1,5)),(Q(-1,5),Q(3,5)))
def right(v):
    return [[Q(D[j],D[i]) * (x[1-v] == y[1-v]) *
             sum(cinv[x[v]][b]*L[v][b][y[v]] for b in range(2))
             for j,y in enumerate(states)] for i,x in enumerate(states)]
R,S = right(0),right(1)
A,B = sub(R,reverse(R)),sub(S,reverse(S))
assert matmul(A,B) != matmul(B,A)
def inserted(indices):
    return [[sum(t[i][j]*t[j][k]*prod(bond(i,j,v)-bond(k,j,v)
                 for v in indices) for j in range(4))
             for k in range(4)] for i in range(4)]
# Distinct active links alone do not suffice. The mixed order matters.
assert inserted([0,1]) != matmul(t,matmul(matmul(A,B),t))
# Tests on separate supports. The half weights now factor.
D = (1, 2, 3, 6)
t = [[D[i]*D[j]*prod(C[a][b] for a,b in zip(x,y))
      for j,y in enumerate(states)] for i,x in enumerate(states)]
R,S = right(0),right(1)
A,B = sub(R,reverse(R)),sub(S,reverse(S))
assert matmul(A,B) == matmul(B,A)
assert inserted([0,1]) == matmul(t,matmul(matmul(A,B),t))
assert inserted([0,0]) != matmul(t,matmul(matmul(A,A),t))
assert inserted([0]) == matmul(t,matmul(A,t))
wrong = [[sum(t[i][j]*t[j][k]*(bond(i,j,0)-bond(j,k,0))
              for j in range(4)) for k in range(4)] for i in range(4)]
assert wrong != inserted([0])
assert reverse(wrong) != [[-x for x in row] for row in wrong]
# An orbit label can hide information. Test genuine row ratios by enumeration.
for n in (2,3,4,5):
    v = tuple(product(range(2), repeat=n))
    for rho in (Q(1,5),Q(3,4)):
        costs = [(prod(1 + (1 if a==b else -1)*rho for a,b in zip(x,y)))
                 for x,y in product(v,repeat=2)]
        assert sum(z*z for z in costs)/len(costs)==(1+rho*rho)**n
        assert sum(float(z)*log(z) for z in costs)/len(costs) <= n*log(1+rho*rho)
        shifted = [sum(prod(1+(1 if x[i]==x[(i+d)%n] else -1)*rho*rho
                  for i in range(n)) for x in v)/len(v) for d in range(n)]
        assert 0 < shifted[0] == (1+rho*rho)**n <= sum(shifted)
        assert sum(shifted)/n < shifted[0]
# Trigonometric sanity tests only. All cases stay above 1 by a wide margin.
for s in (17,32,59,128):
    for k in range(1,s//2+1):
        p=2*pi*k/s
        m=ceil(4*pi/p)
        assert sum(4*sin(j*p/2)**2 for j in range(1,m+1))/m>1.1
assert abs(sin(pi)) < 1.e-13  # a single stride can alias a nonzero angle
print("Empty factors, skew products, collision and reversal controls passed.")
print("Row second moments, translated means and stride checks passed.")
