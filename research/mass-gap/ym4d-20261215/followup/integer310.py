"""IC310. Exact checks of a common denominator and integral congruences."""
from fractions import Fraction as F
from itertools import product
from math import factorial as fac
def mul(A,B):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]
def tr(A):
    return A[0][0]+A[1][1]
def det(A):
    return A[0][0]*A[1][1]-A[1][0]*A[0][1]
def purity(A,t):
    X = [[1,0],[0,1]]
    for _ in range(t):
        X = mul(X,A)
    return F(tr(mul(X,X)),tr(X)**2)

U,V = [[1,1],[0,1]],[[1,-1],[0,1]]
assert mul(U,V)==[[1,0],[0,1]]
for m in (8,16,32,64):
    A = [[m*m+1,1],[1,m*m+1]]
    B = mul(list(zip(*U)),mul(A,U))
    assert det(A)==det(B)>0 and mul(list(zip(*V)),mul(B,V))==A
    assert purity(A,m)<F(41,50)<purity(B,m)
    assert purity(A,m)==purity([[5*x for x in row] for row in A],m)
    assert det(A)**3==det(mul(mul(A,A),A))
def rising(x,n):
    p=F(1)
    for k in range(n):
        p*=x+k
    return p
for B in range(1,5):
    for a in product(range(B+1), repeat=4):
        z=F(1,1)
        for j in a:
            z*=rising(F(1,2),j)/rising(2,j)
        assert (z*(2**(10*B))*fac(20*B)).denominator==1
        if sum(a)<=B:
            for v in (1,3,5):
                C=(2*v)**(3*B)*fac(B)**3*2**(10*B)*fac(20*B)
                for j in range(B+1):
                    x=F(1,(2*v)**j*fac(j))**2
                    for k in a:
                        x/=v**k*fac(k)
                    assert (C*z*x).denominator==1
print("IC310 common denominator, congruence, changing and invariant purity passed")
