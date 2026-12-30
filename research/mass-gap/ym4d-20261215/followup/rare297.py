"""VR297 exact two-copy controls."""
from fractions import Fraction as F
from itertools import product
for p in (F(1,2),F(1,19),F(1,10**9)):
    for r in (F(0),F(1,3),F(1)):
        law={(x,y): (p if x else 1-p)*(r*(x==y)+(1-r)*(p if y else 1-p))
             for x,y in product((0,1),repeat=2)}
        ew=es=es2=F(0)
        for (x,y),(a,b) in product(law,repeat=2):
            w=(x-a)**2+(y-b)**2
            s=F(2*(x-a)*(y-b),w) if w else F(0)
            mass=law[x,y]*law[a,b]*w
            ew+=mass
            es+=mass*s
            es2+=mass*s*s
        assert ew==4*p*(1-p) and es/ew==r
        if not r:
            assert es2>0  # reusing a pair breaks the test
        q=(1+r)/2
        assert (1-2*q)**2==r*r
print("VR297 tilt, rare bit and repeated-pair controls passed")
