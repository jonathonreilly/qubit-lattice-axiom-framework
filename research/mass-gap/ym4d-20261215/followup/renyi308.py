"""RV308 exact positivity certificate. Coefficients are generated in ascending order."""
from math import comb

def mul(u,v):
    out=[0]*(len(u)+len(v)-1)
    for i,a in enumerate(u):
        for j,b in enumerate(v):
            out[i+j]+=a*b
    return out

def add(u,v,c=1):
    r=[0]*max(len(u),len(v))
    for i,a in enumerate(u):
        r[i]+=a
    for i,a in enumerate(v):
        r[i]+=c*a
    return r

def power(u,k):
    r=[1]
    for _ in range(k):
        r=mul(r,u)
    return r

def bernstein(f):
    d=len(f)-1
    # Coefficients of (1+t)^d f(t/(1+t)).
    return [sum(f[j]*comb(d-j,i-j) for j in range(i+1))
            for i in range(d+1)]

P=[1,0,1]
U=mul(power([1,0,0,1],2),power(P,21))
F=add(power(add(power(P,8),[1]),3),add(U,[1]),-2)
G=add(power(F,2),U,-16)
for f,d in [(F,48),(G,96)]:
    c=bernstein(f)
    assert len(c)==d+1 and min(c)>=0 and c[-1]>0
    print(d,'nonnegative coefficients',len(c),'endpoint',c[-1])
assert F[0]==4 and G[0]==0
# Collision effective count can be <2 under the same scalar constraints.
from fractions import Fraction as Q
x=Q(1,3)
q=(1+x)**-7
assert x+q<1 and (1+x+q)**2<2*(1+x*x+q*q)
# Strictness. A second static level gives equality.
assert (1+1)**3==2*(1+1)**2
