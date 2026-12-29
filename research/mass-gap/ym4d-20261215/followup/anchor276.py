"""Run python3 anchor276.py. Rational controls for AR276."""
from fractions import Fraction as F
from itertools import product
from math import factorial

eta, c = F(1,10**8), F(19,20)
L = F(21,200)
bounds = [(L,F(2,10**7)),(F(1,5),F(4,10**4)),(2,F(8,100))]
for x,lower in bounds:
    upper = sum((-F(x,2))**i/factorial(i) for i in range(9))
    assert c > upper and (c-upper)**2 > 4*lower
assert 1+L+L**2/(2*(1-L/3)) < F(10,9)
count = 3 + sum((y-x)/q for (x,q),y in zip(bounds,(F(1,5),2,4096)))
assert eta*(count + F(4,3*4096**2) + F(20,4096)) < F(1,32)
# .69 < log 2 < .70 by the first two terms of 2 atanh(1/3) and
# bounding all denominators from the second term on by 3.
assert F(69,100) < F(2,3)+F(2,81)
assert F(2,3)+F(2,81)*F(9,8) < F(7,10)
assert (1+24*F(7,10))*(F(1,1025)+1/(11*F(69,100)))**2 < F(3,5)**2
assert 12**2*6*eta < F(3,1000)**2
assert 144**2*18*eta < F(62,1000)**2
r = F(3,8)
assert (6*r-F(3,1000))**2 > (12+F(62,1000)+42*r*r)/5
# Direct enumeration of a display z and anchors x, y on opposite arcs.
# Each half-step has ratio u. Normalization is by the same j-circle.
for u,j in product((F(1,3),F(3,5),F(29,30)),(8,16)):
    t=u*u
    Z=1+t**j
    for r in range(j//2-1):
        b=2*r+1
        def T(x,y,l):
            return (1+x*y*u**l)/2
        states=list(product((-1,1),repeat=3))
        p={(x,z,y):T(x,z,b)*T(z,y,b)*T(y,x,2*(j-b))/Z
           for x,z,y in states}
        assert sum(p.values()) == 1
        f={v:v[1] for v in states}
        def fix(i,f,v):
            return sum(2*p[q]*f[q] for q in states if q[i]==v[i])
        ratio=Z/(1+t**(j-b))
        proj=sum(p[v]*fix(0,f,v)**2 for v in states)
        assert (1+t**j*proj)/Z >= ratio
        for k in range(1,6):
            f={v:(fix(0,f,v)+fix(2,f,v))/2 for v in states}
            overlap=sum(p[v]*v[1]*f[v] for v in states)
            assert (1+t**j*overlap**2)/Z >= ratio**(2*k)
# A full unconditional redraw need not meet (1).
t=F(9999,10000)
assert 1/(1+t**8) < ((1+t**8)/(1+t**7))**2
print("AR276 rational thresholds, displaced rows, iterates and unrestricted redraw passed")
