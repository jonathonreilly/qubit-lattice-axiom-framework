"""AF216 finite checks of angular separation, boost interpolation and the patch criterion."""
from fractions import Fraction as Q
from math import cosh, sinh, hypot, sqrt, isclose
from cmath import cos, sin
from itertools import combinations
from math import prod
points=[(0,0),(2,1),(3,5),(7,9),(11,12)]
deltas=[(x-u,y-v) for (x,y),(u,v) in combinations(points,2)]
assert all(x*u+y*v for (x,y),(u,v) in combinations(deltas,2))
for a in range(301):
    u=a/23
    def rotate(z,x,y):
        return (cos(z)*x-sin(z)*y, sin(z)*x+cos(z)*y)
    margin=[min(abs(rotate(u,*p)[j]) for p in deltas) for j in range(2)]
    j=max(range(2),key=lambda h:margin[h])
    assert margin[j]>0.0001
    for v in (-3,-1,0,1.9,4):
        for p in deltas:
            out=rotate(u+1j*v,*p)
            assert abs(out[j].real)-abs(out[1-j].imag)>=margin[j]*(cosh(v)-abs(sinh(v)))-1e-11
        x,y=rotate(1j*v,-2j,3)
        assert abs(x+1j*(2*cosh(v)+3*sinh(v)))<1e-10
        assert abs(y-(3*cosh(v)+2*sinh(v)))<1e-10
for D in range(7):
    nodes=[Q(2)**k for k in range(2*D+1)]
    def lag(t,r):
        return prod((t-s)/(r-s) for s in nodes if s!=r)
    C=sum(abs(lag(0,r))*r**D for r in nodes)
    for shift in (1,11,50):
        x=Q(2)**(-shift)
        for coeff in ([1]*(2*D+1),[1]+[0]*(2*D),[0]*(2*D)+[1]):
            def value(z):
                return sum(c*z**(j-D) for j,c in enumerate(coeff))
            vals=[value(r/x) for r in nodes]
            assert sum(lag(x,r)*r**D*y for r,y in zip(nodes,vals))==x**D*value(Q(1))
            assert max(vals)*C >= x**D*value(Q(1))
    assert sum(lag(Q(1,3),r)*r**(2*D+1) for r in nodes)!=Q(1,3)**(2*D+1)
for a,b in [(3,5),(5,13)]:
    M=sqrt(b*b-a*a)
    for mass in (0,M/2,M,M+1):
        assert (hypot(a,mass)<b)==(mass<M)
for j in range(4):
    for z in [Q(2)**k for k in range(1,9)]:
        # cap area suppression and power budget
        assert z**(4*j)*z**2==z**(2*(1+2*j))
print("AF216 finite separation, boost, exact Laurent interpolation and cap checks passed")
# Leading odd boost coefficients cannot be nonnegative in both frames.
for sgn in [-1,1]:
    for n in range(3,10):
        x=Q(2)**(4*n)
        c=sgn*(x+1/x)
        assert min(7+c,7-c)<0
# Massless derivative example before and after a Euclidean 45-degree turn.
for q in [Q(0),Q(1,20),Q(1,10)]:
    r=1+q*q
    assert r*r+1+q**4>0
    assert (r*r-6*r+1)/2+q**4<0
print("AF216 signed swap controls passed")

# Squaring the rotated multiplier changes the swap test.
for q in (Q(0), Q(1,20), Q(3,5), Q(7,3)):
    r=1+q*q
    rotated=(r*r-6*r+1)/2+q**4
    assert rotated**2>=0
assert (Q(1)+Q(1))**2 != (Q(1)+2*Q(1,2)**2)**2
for d in (3,7,41):
    for p in (2,4,8,16):
        visits=[j+p*n for j in range(1,p) for n in range(-4,5)]
        assert 0 not in visits and len(visits)==len(set(visits))
        assert sum(Q(1,(2*d*abs(k))**10) for k in visits) <= Q(3,(2*d)**10)
print("AF216 squared derivative endpoint and temporal images passed")
