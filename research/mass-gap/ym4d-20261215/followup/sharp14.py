"""Rational margin checks for the centered coefficient and cube stops."""
from fractions import Fraction as Q


def check(e):
    g, r, a = Q(3,7), Q(201,200), Q(9,10)
    l = 3*g + e
    d = r-l
    b, c = Q(32,100), Q(15,100)
    local, plane = Q(70,100), Q(81,100)
    assert 2*g<a<1<r<11*3*g/12
    assert max(r-g,2*r-2,3*a-2)<=local
    assert r+2*a-2<=plane
    assert max(2*d,r+6*d,r-2,plane-l)<=-g
    assert max(2*g-l,-l,r-2*g-l,r/2-l,r-g-l)<=-g
    pair=b+max(-l,-r,r-2*l,2*d,-2,local-l)
    assert max(pair,d,-b/2,-g)<=-c
    D=g+e/4
    assert max(-D,2*D-l,D-2,local-l)<=-g
    assert 3-2*l-g == -2*e
    assert 3+r-c-3*l == -Q(3,1400)-3*e
    assert max(3+2*r-4*l,3-3*l,3+r-4*l)<0


if __name__=='__main__':
    # Bounds are affine in e, including each entry of every maximum.
    for e in (Q(0),Q(1,100)):
        check(e)
    assert 3+Q(101,100)-Q(15,100)-Q(27,7)>0
    print("centered coefficient and cube margins passed")
