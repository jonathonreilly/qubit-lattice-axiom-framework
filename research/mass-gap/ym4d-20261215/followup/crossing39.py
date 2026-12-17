"""Exact finite controls for XC39. Integer quaternion two-jets through order two."""
from fractions import Fraction as Q
from math import log, exp

def dot(x,y): return sum(a*b for a,b in zip(x,y))
def add(x,y): return tuple(a+b for a,b in zip(x,y))
def mult(x,y):
    a,b,c,d=x
    e,f,g,h=y
    return (a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e)
zero=(0,0,0,0)
one=(1,0,0,0)
v=[None,(0,2,-1,3),(0,-3,0,2),(0,1,1,-3),(0,1,4,0),(0,-1,0,1)]
def tangent(i):
    return v[i] if i>0 else tuple(-a for a in v[-i])
def jet(word):
    # Ordered product of exponentials. Coefficients, not derivatives.
    a,b,c=one,zero,zero
    for i in word:
        t=tangent(i)
        c=add(add(c,mult(b,t)),mult(a,(-Q(dot(t,t),2),0,0,0)))
        b=add(b,mult(a,t))
    return b[1:],c[1:]
def predicted(path,face):
    d=zero
    b=zero
    u=zero
    for i in path: u=add(u,tangent(i))
    for i in face:
        t=tangent(i)
        b=add(b,mult(d,t))
        d=add(d,t)
    w=mult(u,d)
    return d[1:],add(b,add(w,w))[1:]
def packet(path,face):
    return jet(path+face+[-i for i in path[::-1]])
face=[1,2,-3,-4]
for p in [[5],[5,-1]]:
    j=packet(p,face)
    assert j==predicted(p,face)
    if p[-1]==-1:
        peeled=face[1:]+face[:1]
        assert j==packet(p[:-1],peeled)
        assert j!=packet(p[:-1],face)
    print("path",p,"coefficients",j)

# Product of two attenuation multipliers and the squared filter.
eta=0.3
cost=Q(292,7)/log(2)
target=0.23
beta_ratio=2*eta**2*cost/log(1/target)
d=exp(-eta**2*cost/(2*beta_ratio))
assert abs(d**4-target)<1e-14 and abs(d*d-target)>0.1
print("beta / (m^3 log m) for I_B=1",round(beta_ratio,8),"Q/Q_hi",round(d**4,8))
# A top singular direction stays large at cubic. A scalar first-order
# log expansion is then wrong even when absolute errors tend to zero.
for k in (8,32,128):
    for v0 in (1.,1./k):
        xs=[v0]+[v0/k]*(k*k)
        logexact=-0.5*sum(log(1+x) for x in xs)
        approx=-0.5*sum(xs)
        assert logexact>=approx
        if v0==1:
            assert logexact-approx>0.15
        else:
            assert logexact-approx < 1/k**2
        print("k",k,"scaled" if v0<1 else "cubic",
              "log error",round(logexact-approx,7),
              "absolute error",round(exp(logexact)-exp(approx),7))
