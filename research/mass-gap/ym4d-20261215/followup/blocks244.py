"""Finite algebra diagnostics for BL244. Run with Python 3."""
from fractions import Fraction as F
from math import log, tanh, pi, sin, cos

def blocks(n,L,start,r):
    C=sum(r**k for k in range(1,n))/(1+r**n)
    c=[sum(r**abs(i-k) for k in range(1,n))-C*(r**i+r**(n-i))
       for i in range(n+1)]
    assert c[0] == c[n] == 0
    for i in range(1,n):
        assert (1+r*r)*c[i]-r*(c[i-1]+c[i+1]) == 1-r*r
        assert c[i-1]+c[i+1] <= 2*c[i]
    w=[i*(n-i) for i in range(n+1)]
    actual=sum(c[i]**2/w[i] for i in range(1,n))
    used=F(0)
    for a in range(start,n-start-L+2,L):
        b=a+L-1
        W=L*max(w[a:b+1])
        C=sum(c[a:b+1])-(c[a]+c[b])/2
        part=sum(c[i]**2/w[i] for i in range(a,b+1))
        assert ((F(L-1,L)**2)/(1+F(L,start))**3)*part <= C*C/W <= part
        used+=C*C/W
    h=lambda k:sum(F(1,i) for i in range(1,k+1))
    assert used/actual >= (1-h(start+L)/h((n-1)//2))*F(L-1,L)**2/(1+F(L,start))**3
    return float(used/actual)

for r in (F(1,7),F(5,6),F(10007,10009)):
    print("finite fraction retained",blocks(101,5,9,r))
# Duplicating one slot cannot earn twice the gain.
assert 2**2/4 < 2
for m in (32,512):
    for g in (.5,1/m):
        d=tanh(g/(2*m))
        assert abs(-m*log((1-d)/(1+d))-g)<1e-12

def mul(u,v):
    a,b,c,d=u
    w,x,y,z=v
    return (a*w-b*x-c*y-d*z,a*x+b*w+c*z-d*y,
            a*y-b*z+c*w+d*x,a*z+b*y-c*x+d*w)
for t in (.05,.09,.13):
    for r in (1,round(pi/(2*t))):
        x,y=cos(r*t),sin(r*t)
        hol=mul(mul((x,y,0,0),(x,0,y,0)),mul((x,-y,0,0),(x,0,-y,0)))
        assert abs(hol[0]-(1-2*y**4))<1e-12
        if r>1:
            assert hol[0]<-.97
        else:
            assert 1-hol[0]<=2*t**4
print("profile, disjointness, orbit and rate controls passed")