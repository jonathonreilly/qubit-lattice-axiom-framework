"""SL54. Check raw versus reflected normalization and the free control."""
from fractions import Fraction as Q
from math import exp, tan, pi, cos
import numpy as np

# Reversible signs, word F=sum_i a_i X_i. Reflection flips the time,
# spatial translation flips the same sign (only this algebra is tested).
def raw(f,g,r):
    return sum(a*b*r**abs(i-j) for i,a in f for j,b in g)
def shift(f,k):
    return [(i+k,a) for i,a in f]
def reflect(f):
    return [(-i,a) for i,a in f]
for r in [Q(1,3), Q(99,100), Q(1)-Q(1,10**10)]:
    for f in [[(0,1)],[(1,1)],[(0,-3),(1,4),(4,-2)]]:
        n=raw(f,f,r)
        norm=raw(reflect(f),f,r)
        reserve=n-norm
        for L in [1,6,25]:
            W=norm*(1-r**L)
            diff=f+shift([(i,-a) for i,a in f],L)
            assert raw(diff,diff,r)<=4*W+8*reserve
            if not reserve: assert raw(diff,diff,r)==2*W
            assert (raw(reflect(diff),diff,r)*(1-r**L)**2
                    == norm*(1-r**L)**4)
print("rational raw and reflected checks, including fourth power")

lo,hi=pi/8,pi/4
for _ in range(65):
    z=(lo+hi)/2
    if tan(2*z)>4*(1-exp(-z)): hi=z
    else: lo=z
d=(exp(z)-1)/(1-cos(4*z))
# Direct angular and radial midpoint quadrature in c and log(r/z).
# Common factors are canceled only after waiting. Use log densities.
def ratio(N,m):
    u=-1.8+3.6*(np.arange(2*m)+.5)/(2*m)
    r=z*np.exp(u)
    c=(np.arange(m)+.5)/m
    h=np.sinc(r/(pi*(N+3)))**(2*(N+3))
    w=np.exp((2*N+2)*u-2*N*(np.exp(u)-1))*h*(-np.expm1(-r))
    v=c**(2*N)
    mean_cos=np.cos(4*np.outer(r,c))@v/v.sum()
    slack=1-d*(1-mean_cos)/np.expm1(r)
    return (w@slack)/w.sum()
for N in [2,8,32,128,512]:
    a,b=ratio(N,1024),ratio(N,2048)
    assert 0<b<1 and abs(a-b)<.0003
    print("N, relative slack, quadrature change", N, "%.6f"%b,"%.3g"%abs(a-b))
