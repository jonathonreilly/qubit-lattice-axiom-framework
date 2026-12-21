"""Exact finite diagnostics for the projected Wilson test. No lattice inference."""
from fractions import Fraction as F
from itertools import product
from math import factorial

states = list(product(range(2),range(8)))
n = len(states)
g = 8
def mul(A,B):
    return [[sum(u*v for u,v in zip(row,col))/n for col in zip(*B)] for row in A]
def project(A):
    return [[sum(A[i^a][j] for a in range(g))/g for j in range(n)] for i in range(n)]
def sq(A):
    return [[a*a for a in row] for row in A]
def avg(A):
    return sum(map(sum,A))/n**2
def sign(s):
    return (-1)**(s&1)
def kernel(r,c):
    return [[1+r*(2*x-1)*(2*y-1)+2*c*x*y*sign(a)*sign(b)
             for y,b in states] for x,a in states]
def triangular(A):
    # Read the binary coordinate first. The later sign is conditionally uniform.
    q = [sum(row)/n/avg(A) for row in A]
    assert all(row[j] == row[j^a] for row in A for j in range(n) for a in range(g))
    cost=F(0)
    for row,marg in zip(A,q):
        forecast = [v/(avg(A)*marg) for v in row]
        cost+=marg*sum((f-h)**2/(2*(f+h)) for f,h in zip(forecast,q))/n**2
    return cost
def example(r,c):
    R=kernel(r,c)
    assert all(min(row)>0 for row in R)
    T=mul(R,R)
    K=mul(T,T)
    assert K==kernel(r**4,c**4)
    J=project(K)
    assert mul(J,J)==project(mul(K,K))
    A,P=project(sq(K)),sq(J)
    Z,Z0=avg(A),avg(P)
    assert Z0==1+r**8 and Z==Z0+c**8
    assert avg([[K[i][j]*J[i][j] for j in range(n)] for i in range(n)])==Z0
    assert avg([[k*k*(Z*j/(Z0*k))**2/Z for k,j in zip(kr,jr)]
                for kr,jr in zip(K,J)])==Z/Z0
    for i,j in product(range(n),repeat=2):
        w=P[i][j]/A[i][j]
        assert F(1,g)<=w<=1
        # Pairing independent signs at the same complete pair.
        ks=[K[i^a][j] for a in range(g)]
        assert sum(ks)**2/(g*sum(k*k for k in ks))==w
    return triangular(A),triangular(P),Z0
ca,cp,z0=example(F(12,25),F(739,1000))
assert ca>F(1,1600) and cp<F(1,45) and z0<F(5,4) and ca!=cp
print("after-square and projected costs",float(ca),float(cp))
assert example(F(999,1000),F(0))[1]>F(1,45)  # neutral survivor
assert example(F(0),F(0))[1]==0

for t in (F(1),F(1,2)):
    B=(3+t)/2-(t-1)/(2*t)
    d=(1+t)**2/t
    # Positive Taylor terms certify the lower bound for exp(d/B).
    exp_under=sum((d/B)**j/factorial(j) for j in range(14))
    upper=d/(1-1/exp_under)
    if t==1:
        assert (1-upper/45)**2>F(4,5)
    else:
        assert 2*(1+t)*upper/1600<F(1,100)
        assert 8/(1-upper/1600)**2<F(806,100)
        assert F(806,100)*F(1,10)<F(81,100)
        assert F(806,100)*F(9,11)**18<F(1,4)
    def pot(z):
        return 1+(1+t)*(z-1)/(2*(z+t))
    for z in [F(1,300),F(2,7),F(1),F(3),F(40)]:
        f,h=(F(3,7),F(4,7)),(F(1,17),F(16,17))
        u=pot(z)-sum(a*pot(z*b/a) for a,b in zip(f,h))
        assert u==(1+t)**2*z*z/(2*(z+t)**2)*sum((a-b)**2/(z*b+t*a) for a,b in zip(f,h))
        assert u<=d*sum((a-b)**2/(2*(a+b)) for a,b in zip(f,h))
# Verify formal series coefficients by convolution, unrelated to endpoint spectra.
a=[F(1)]
for k in range(1,65):
    a.append(a[-1]*(1+F(1,2*k)))
    assert sum(a[j]*a[k-j] for j in range(k+1))==F((k+2)*(k+1),2)
    assert a[-1]**2<F(4,3)*(k+1)
print("projection, half-circle, clipping constants, hidden state and waits passed")
