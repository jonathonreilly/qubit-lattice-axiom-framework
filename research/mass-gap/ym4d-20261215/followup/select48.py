"""Exact checks for SP48. Execute with Python 3, standard library only."""
from fractions import Fraction as F
from itertools import product

def mm(A, B):
    return [[sum(x*y for x,y in zip(r,s)) for s in zip(*B)] for r in A]

def power(A, n):
    return A if n == 1 else mm(A,power(A,n-1))

def law(p, z):
    return [[z*int(i==j)+(1-z)*p[j] for j in range(len(p))]
            for i in range(len(p))]

def tv(p,q):
    return sum(abs(x-y) for x,y in zip(p,q))/2

# Biased slow sign; ordinary two time scales. Duplicate one thermal mode.
p = [F(4,5), F(1,5)]
u = [F(1,3), F(2,3)]
r, z, N = 1-F(1,2**20), F(1,2), 16
X = list(product(range(2), repeat=2))
pi = [p[i]*u[j] for i,j in X]
R = [[law(p,r)[i][k]*law(u,z)[j][l] for k,l in X] for i,j in X]
E = power(R,N)
C = [[int(i==k)*u[l] for k,l in X] for i,j in X]
assert mm([pi],E)==[pi] and mm(C,C)==C
integral = sum(w*tv(row,c) for w,row,c in zip(pi,E,C))
leak = sum(pi[i]*E[i][j] for i,j in product(range(4),repeat=2)
           if X[i][0] != X[j][0])
assert leak == 2*p[0]*p[1]*(1-r**N)
assert sum(w*tv(a,b) for w,a,b in zip(pi,mm(C,E),C))==leak
assert integral <= leak + 2*u[0]*u[1]*z**N
# All signed bounded functions on the four states. Difference after waiting.
supnorm = max(sum(pi[i]*abs(sum((E[i][j]-C[i][j])*f[j] for j in range(4)))
                  for i in range(4)) for f in product((-1,1),repeat=4))
assert supnorm <= 2*integral and supnorm > 0
# Mistaking iid terminal law for one conditional on the cell fails.
assert sum(w*tv(a,pi) for w,a in zip(pi,E)) > F(3,10)
# For a tiny stationary cell, average TV is small even if the rare row is bad.
q = [1-F(1,10**6),F(1,10**6)]
B = law(q,F(999,1000))
assert tv(B[1],q)>F(99,100) and sum(w*tv(b,q) for w,b in zip(q,B))<F(1,10**5)
# Macroscopic hidden bit; a tiny overlap can dominate after waiting.
for i in range(4):
    assert sum(C[i][j]*X[j][1] for j in range(4)) == u[1]
    assert sum(C[i][j]*X[j][0] for j in range(4)) == X[i][0]
assert r**N / 2**10 > z**N
print("two scales: exact stationary law, endpoint leakage, averaged row variation")
print("wrong iid reference rejected; rare worst row and local invisibility distinguished")
print("late weak component overtakes a visible faster component")
