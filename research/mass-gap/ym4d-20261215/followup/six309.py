"""Exact algebra for SF309. No Wilson integration or numerical fit."""
from fractions import Fraction as Q
from itertools import combinations
from math import factorial

faces = tuple(combinations(range(4), 2))
def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]
def add(a, b, c=1):
    return [[x + c*y for x, y in zip(row, col)] for row, col in zip(a, b)]
def mul(a, b):
    return [[sum(x*y for x,y in zip(row, col)) for col in zip(*b)] for row in a]
def trace(a):
    return sum(row[i] for i,row in enumerate(a))
def wedge(h):
    return [[h[i][k]*h[j][l]-h[i][l]*h[j][k] for k,l in faces] for i,j in faces]
def reflector(z):
    return wedge(add(eye(4), [[x*y for y in z] for x in z], -Q(2,sum(x*x for x in z))))
def square_entries(a):
    return [[x*x for x in row] for row in a]
def laplace(i):
    a=[[0]*6 for _ in faces]
    for k in range(1,4):
        if k != i:
            u,v=faces.index((0,k)),faces.index(tuple(sorted((i,k))))
            a[u][u]+=1
            a[v][v]+=1
            a[u][v]-=1
            a[v][u]-=1
    return a

id6=eye(6)
ones=[[1]*6 for _ in faces]
assert square_entries(reflector((1,0,0,0))) == id6
angular=square_entries(reflector((1,1,1,1)))
assert angular == [[Q(len(set(a)&set(b))==1,4) for b in faces] for a in faces]
complement=[[int(not set(a)&set(b)) for b in faces] for a in faces]
assert mul(complement,complement)==id6
assert add(add(ones,id6,-1),complement,-1)==add([[0]*6 for _ in faces],angular,4)
L=[[0]*6 for _ in faces]
for i in (1,2,3):
    Li=laplace(i)
    L=add(L,Li)
    for t,r in ((1,0),(1,1),(3,-4),(19,2),(2**50,1)):
        z=[t,0,0,0]
        z[i]=r
        O=reflector(z)
        assert mul(O,O)==id6
        assert square_entries(O)==add(id6,Li,-Q(4*t*t*r*r,(t*t+r*r)**2))
assert all(L[a][a]==2 for a in range(6))
assert all(L[a][b]==0 for a in range(3,6) for b in range(3,6) if a!=b)
# Verify full cycle spectrum by polynomial and traces (no rounded eigenvalues).
assert mul(mul(L,add(L,id6,-1)), mul(add(L,id6,-3),add(L,id6,-4)))==[[0]*6 for _ in faces]
assert [trace(L),trace(mul(L,L)),trace(mul(mul(L,L),L))]==[12,36,120]
assert [Q(1,3)+Q(d,9) for d in (0,2)]==[Q(1,3),Q(5,9)]
assert angular[3][3]==0 and angular[0][0]==0
assert sum(angular[i][j] for i in range(3,6) for j in range(3,6))/3==Q(1,2)
z1,z2=(1,2,3,4),(2,1,-5,0)
z3=tuple(-x-y for x,y in zip(z1,z2))
tri=mul(mul(reflector(z1),reflector(z2)),reflector(z3))
assert trace(tri)==0
assert trace(mul(reflector(z1),reflector(z1)))==6
assert factorial(9)==72*factorial(7) and Q(8,72)==Q(1,9)
def radial(k):
    return Q(1,k+1)-Q(2,k+3)+Q(1,k+5)
assert 4*radial(2)*factorial(7)==1536
assert radial(4)/radial(2)==Q(1,3)
# Arbitrarily small spectral weights need a relative bound.
tiny=Q(1,2**256)
assert (tiny*Q(5,9))/tiny==Q(5,9)
assert (tiny*Q(5,9)+tiny*Q(1,3))/(2*tiny)==Q(4,9)
# A perturbation below an absolute test tolerance can control a late wait.
assert tiny*Q(1,2)**128 > Q(1,16)**128
print("SF309 exact controls passed")
