"""Finite controls for EN57. Probability laws here use counting coordinates."""
from fractions import Fraction as F
from math import exp, log, cosh, sqrt, tanh
from itertools import product

s=1/sqrt(44)
c=(1+s*s)/(1+s)**2
for t,d in [(1.2,1/16),(.8,.15)]:
    a=(1-d)/cosh(t/2)
    assert a>c and 1-d-tanh(t/2)**2<c
    print("target and new lower",format(c,'.9f'),format(a,'.9f'))
for eps,t in [(F(1,10**7),F(999,1000)),(F(1,3),F(3,4)),(F(1,2),F(1,100))]:
    p=[1-eps,eps]
    k=lambda i,j:t*(i==j)+(1-t)*p[j]
    law=lambda i,j:k(i,j)*k(j,i)/(1+t*t)
    assert sum(law(i,j) for i,j in product(range(2),repeat=2))==1
    A=wrong=I=0.
    for i,j,u,v in product(range(2),repeat=4):
        a,b=law(i,j)*law(u,v),law(i,v)*law(u,j)
        A+=float((a+b)/2)/cosh(.5*log(a/b))
        wrong+=float((a+b)/2)/cosh(log(a/b))
    for i,j in product(range(2),repeat=2):
        pi=lambda x:law(x,0)+law(x,1)
        I+=float(law(i,j))*log(law(i,j)/(pi(i)*pi(j)))
    assert abs(A-float((1+t**4)/(1+t*t)**2))<1e-12
    assert A>=exp(-2*I)-1e-12 and (eps<F(1,10**5) or abs(A-wrong)>1e-10)
    assert (A>c)==(t<F(1,2))
    print("stationary rare mass, thermal affinity, wrong argument",*(format(float(x),".10g") for x in (eps,A,wrong)))
for n in (4,7,32):
    count=0
    for dim in [2,3]:
        base=n**(dim-1)
        count+=(dim-1)*base*(n-1)+base-1
    assert count==2*(n**3-1) and 3*n**3-(n**3-1)-count==3
print("triangular Haar count leaves three windings")
