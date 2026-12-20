"""Exact MS97c projection and derivative controls. Run with Python 3."""
from fractions import Fraction as F
from itertools import product
from math import prod

# Four signed orthonormal vectors reproduce Haar quadratic moments.
axes = list(product(range(4), (-1,1)))
def mul(x,y):
    a,b,c,d=x
    e,f,g,h=y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)
def adj(x): return x[:1]+tuple(-a for a in x[1:])
def axis(e):
    return tuple(int(i==e[0])*e[1] for i in range(4))
o=(1,0,0,0)
for X,Y in [((F(3,5),F(4,5),0,0),(F(5,13),0,F(12,13),0)),
            ((0,1,0,0),o), (o,(-1,0,0,0))]:
    # Gauge the first three edges of both rows to identity.
    # The three ordinary factors force all four axes to agree up to sign.
    value = 0
    for choices in product(axes,repeat=4):
        if len(set(t[0] for t in choices))!=1:
            continue
        first=choices[0][1]*choices[-1][1]
        a,b=axis(choices[0]),axis(choices[-1])
        value += first*mul(mul(mul(X,a),adj(Y)),adj(b))[0]
    assert F(value,len(axes)**4)==X[0]*Y[0]/64
print("nontrivial, zero and signed square coefficients")

def matmul(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def power(A,k):
    Y=[[1,0],[0,1]]
    for _ in range(k): Y=matmul(Y,A)
    return Y
def tr(A):return A[0][0]+A[1][1]
def outer(x):return [[a*b for b in x] for a in x]
def add(A,B):return [[a+b for a,b in zip(row,col)] for row,col in zip(A,B)]

for C in ([[3,1],[1,2]], [[2,2],[2,2]]):
    b=(F(2),F(3))
    h=(F(1,5),F(3,5))
    A=outer(b)
    dA=outer([b[i]*(1-h[i])/8 for i in range(2)])
    Z=tr(matmul(A,C))
    p=[[A[i][j]*C[i][j]/Z for j in range(2)] for i in range(2)]
    mean=sum(h[i]*sum(p[i]) for i in range(2))
    cov=sum(p[i][j]*h[i]*h[j] for i,j in product(range(2),repeat=2))-mean**2
    M=matmul(A,C)
    dM=matmul(dA,C)
    T=add(A,dA)
    J=[[T[i][0]*T[0][j]/T[0][0] for j in range(2)] for i in range(2)]
    for l in (2,3,5):
        slope=(l*tr(dM)/Z-l*tr(matmul(dM,power(M,l-1)))/tr(power(M,l)))/(l-1)
        assert slope==F(l,64*(l-1))*cov
        z=tr(power(matmul(T,C),l))
        assert tr(matmul(J,C))**l<=z<=tr(matmul(T,C))**l
        if C[0][0]==2:
            assert slope==0 and tr(dM)>0
    print("open covariance and projection bounds for copies 2,3,5",cov)
