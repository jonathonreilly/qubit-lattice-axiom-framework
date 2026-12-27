"""Exact tangent228 diagnostics on normal-pair coefficients.
A separate deterministic calculation checks the force comparison.
No Wilson large-volume spectrum is calculated here.
"""
from fractions import Fraction as Q
from itertools import product

for k,b in enumerate((Q(43,10),Q(27,10),Q(21,10)),1):
    assert b**(k+1)>18 and (b-Q(1,10))**(k+1)<18
    r=1/b
    for a,c,z in product(range(-2,3), repeat=3):
        for j in range(1,7):
            t=r**j
            # Hermite marginal coordinates A,B with Gram [[1,t],[t,1]]
            # and a unit vector orthogonal to both marginal spaces.
            u=(a,-a*t,z)
            v=(-c*t,c,z)
            def dot(x,y):
                return sum(p*q for p,q in zip(x,y))+t*(x[0]*y[1]+x[1]*y[0])
            assert dot(u,v)==z*z-t*(1-t*t)*a*c
            assert dot(u,u)==z*z+(1-t*t)*a*a
            if j>k:
                assert 2*dot(u,v)>=-r**(k+1)*(dot(u,u)+dot(v,v))
    assert -r < -r**(k+1)  # omitting the two linear modes fails
    print("degree",k,"threshold passes",b)
# Actual chord expansion of the two-field exponent on rational sphere points.
def dot(x,y): return sum(a*b for a,b in zip(x,y))
def add(x,y): return tuple(a+b for a,b in zip(x,y))
def sub(x,y): return tuple(a-b for a,b in zip(x,y))
def mul(s,x): return tuple(s*a for a in x)
p=(Q(1),Q(0),Q(0),Q(0))
q=(Q(3,5),Q(4,5),Q(0),Q(0))
a=sub(mul(4,p),q)
c=sub(mul(5,q),p)
def phi(x,y): return dot(x,y)+dot(a,x)+dot(c,y)
for x,y in product((p,q,mul(-1,p),mul(-1,q)),repeat=2):
    u,v=sub(x,p),sub(y,q)
    assert phi(x,y)-phi(p,q)==-2*dot(u,u)-Q(5,2)*dot(v,v)+dot(u,v)
    assert 2*phi(x,y)-phi(x,q)-phi(p,y)<=-(dot(u,u)+dot(v,v))
print("squared-kernel envelope passed")
