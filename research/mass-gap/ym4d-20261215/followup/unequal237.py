"""UC237. Exact four-point averages and a separate radial integral check."""
from fractions import Fraction as F
from itertools import product
from math import ceil, sqrt, exp, pi

def matmul(x, y):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*y)] for row in x]

def power(x, n):
    out = [[F(i==j) for i in range(len(x))] for j in range(len(x))]
    for _ in range(n):
        out = matmul(out,x)
    return out

def test(T,n):
    r = range(len(T))
    P,Q = [power(T,h) for h in (n-1,n+1)]
    def z(h):
        M = power(T,2*h)
        return sum(M[i][i] for i in r)
    H = z(n-1)*z(n+1)
    u = v = pair_only = F(0)
    for i,j,k,l in product(r, repeat=4):
        A,B,C,D = P[i][k]*Q[j][l],P[j][l]*Q[i][k],P[i][l]*Q[j][k],P[j][k]*Q[i][l]
        S = A*A+B*B+C*C+D*D
        V = ((A-B)**2+(C-D)**2)/S
        U = ((A-C)**2+(A-D)**2+(B-C)**2+(B-D)**2)/(2*S)
        assert 0<=U<=1 and 0<=V<=1 and 2*U-V==(A+B-C-D)**2/S
        u += U*A*A/H
        v += V*A*A/H
        pair_only += ((A-B)**2/(A*A+B*B))*A*A/H if A+B else 0
    assert u == 1-z(2*n)/H and v == 1-z(n)**2/H
    # Comparing only A,B also recovers v by the two-element orbit.
    assert pair_only == v
    return v/u

T = [[F(a) for a in row] for row in ((7,2,1),(2,4,1),(1,1,3))]
for n in (3,5,12):
    r = test(T,n)
    assert 0<r<1
    assert test([[5*a for a in row] for row in T],n)==r
for h in (1,10,10**12):
    # Perron vector (1,h), orthogonal eigenvalue ratio 2/3.
    T = [[F(3+2*h*h),F(h)],[F(h),F(2+3*h*h)]]
    a = F(4,9)
    for n in (3,12):
        assert test(T,n)==(1-a)**2/(1+a*a)
        assert test(T,n)!=1-a

def resetting(k):
    n = k+1+ceil(sqrt(k))
    a,c = F(1,2),F(1,4)
    def z(j):
        return (1+a**j)*(1+4**k*c**j)
    H = z(n-1)*z(n+1)
    return (H-z(n)**2)/(H-z(2*n))

assert abs(resetting(100)-F(9,17))<F(1,10**5)
assert abs(resetting(100)-F(1,5))>F(1,4)
# Midpoint quadrature of the derivative coefficient, diagnostic only.
dr=0.005
f=lambda x: x**4*exp(-x)/(1-exp(-x))**2
radial=dr*sum(f((j+.5)*dr) for j in range(10000))/(2*pi*pi)
coef=6*radial/8
assert abs(coef-pi*pi/10)<1e-9 and abs(coef-pi*pi/20)>0.4
print("UC237: exact orbit, small overlap and age control passed. Curvature",coef)
