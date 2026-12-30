"""GS290 exact quaternion and scalar checks using only Python 3."""
from fractions import Fraction as F
from itertools import product
from math import pi

def mul(q,r):
    a,b,c,d=q
    e,f,g,h=r
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g+c*e+d*f-b*h, a*h+d*e+b*g-c*f)

def inv(q):
    return (q[0],-q[1],-q[2],-q[3])

def rotate(q,E):
    return mul(inv(q),mul(E,q))

q=(F(3,5), F(4,5), 0, 0)
r=(F(5,13),0,F(12,13),0)
s=(F(1,2),F(-1,2),F(1,2),F(1,2))
bad=0
for g,y,k,E in product([q,r,s],repeat=4):
    u=mul(g,mul(y,k))
    x=mul(E,g)
    y1=mul(rotate(g,E),y)
    z=mul(rotate(mul(g,y),E),k)
    correct=mul(E,mul(E,mul(E,u)))
    assert mul(x,mul(y1,z))==correct
    bad+=mul(x,mul(y1,mul(E,k)))!=correct
assert bad>0
c=F(3,16)
assert F(9,4*12)==c
for i,j in product(range(1,33),range(-64,65)):
    D=F(i,16)
    u=F(j,16)*D
    t=min(1,max(0,(2*D-u)/(4*D)))
    bill=max(t*(2*D+u),(1-t)*(2*D-u))-2*c*t*(1-t)*D**2
    assert bill<=F(13,8)
    if D==2 and u==0:
        assert bill==F(13,8)
assert 0.39<1-143/(24*pi*pi)<0.4
print("GS290 rotations, untransported control, barrier and exponent passed")
