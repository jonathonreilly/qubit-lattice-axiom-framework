"""FE299. Rational checks of smoothing, rare starts, and horizon correction."""
from fractions import Fraction as F
from itertools import product

def mean(pi, v):
    return sum(x*y for x,y in zip(pi,v))

for p in (F(1,2), F(1,10**8)):
    pi=(1-p,p)
    v=(-p,1-p)
    for a in (F(1,3), F(999,1000), F(1)):
        def P(t, x):
            return tuple(a**t*y+(1-a**t)*mean(pi,x) for y in x)
        def sq(x):
            return tuple(y*y for y in x)
        for k,j,n in product((1,3,10),(1,5),(0,3,17)):
            u=P(k,v)
            t=P(j,u)
            H=(F(0),F(1))
            err=mean(pi, sq([y-z for y,z in zip(u,t)]))
            assert err <= (F(j,k+1)**2)*mean(pi,sq(v))
            left=mean(pi,[b*c for b,c in zip(sq(u),P(n,H))])
            right=mean(pi,[b*c for b,c in zip(sq(u),P(n+j,H))])
            assert left<=2*err+2*right
        for M,l in ((17,2),(40,1)):
            excess=a**(2*M)*(1-a**(2*l))
            assert 0 <= excess <= F(l,2*M)
            gap=1-a**(2*M)
            # A completely hidden label gives zero extra prediction.
            spread=a**(2*l)*gap
            assert (1-a**(2*l))+spread-gap==excess
            if a==1:
                assert gap==0
            else:
                assert gap>0
# Wrong step without the small-good-prior exception.
for good in (F(1,10),F(1,10**10)):
    bad=1-good
    hg,hb=bad,-good
    assert good*hg+bad*hb==0
    assert good*hg**2>bad*hb**2
print("FE299 exact smoothing, hidden-label and rare-prior controls passed")
