"""Exact affine endpoints for the signed singleton, pair and triple tests."""
from fractions import Fraction as Q


def audit(e):
    l, r = Q(6, 5) + e, 1 + e/2
    d, h, t = r-l, -Q(8,5), Q(4,5)
    a, b, c = Q(1,5), Q(2,5), Q(3,5)
    g, frame = -c+e/2, c+e/2
    assert max(2*r-2, r-b, 3*t-2, r+2*t-2) <= frame
    assert frame-l <= -c
    assert max(r/2-l, r-b-l) <= -c
    assert b+max(-r,r-2*l,10*d,-2,frame-l,-l) <= -a
    U, D = Q(1,4), Q(7,20)
    assert max(-U,-D,2*D-l,D-2,frame-l)<=-a
    assert max(r+max(h,r-2*l-a,10*d,-2),frame-l)<=g
    assert max(t+max(h,r-2*l,10*d,-2,-l),frame-l)<=-b
    assert max(-c,d-a,2*d)<=-b
    assert d>-b  # absolute one-transport derivative would fail
    assert max(d,-a)<=-a
    assert max(-l,r-t-l,d-b)<=g
    assert [3-2*l+g,3+r-b-3*l,3+2*r-a-4*l,3+3*r-5*l]==[
        -3*e/2,-5*e/2,-3*e,-7*e/2]
    assert h==g-r
    fill=[4+2*g-l-2*r,4+g-2*l-r,4+g-3*l,4+20*d-l-r,
          2-l-r,4-l-4*r,2-2*l]
    assert fill[:3]==[-b-e,-2*e,-a-5*e/2]
    assert max(fill)==-2*e
    print("slack",e,"single",3-2*l+g,"first residual",max(fill))


if __name__=="__main__":
    for e in (Q(0),Q(1,100)):
        audit(e)
    assert Q(1,2)+Q(2,8)+Q(10,128)<1
    print("three signed gains and lost derivative margin passed")
