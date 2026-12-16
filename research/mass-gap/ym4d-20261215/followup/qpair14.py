"""Exact exponent audit for the smooth self-test."""
from fractions import Fraction as Q


def check(r):
    a,g,t = Q(8,9),Q(1,3),Q(11,9)
    d = a-1
    assert Q(2,3)<a<Q(11,12)
    assert a<=2*r and 2*r>t
    local=max(-4*r,-1-r)+t
    assert local<=-Q(19,36)
    initial=max(-a,a-2,6*d,local)
    assert initial<=-Q(19,36)
    assert max(Q(2,9)+initial,Q(2,9)-1,d)<=-Q(1,9)
    assert Q(1,4)+t-4*r<=-Q(1,9)
    assert max(-Q(1,8),-Q(1,4),Q(1,2)-1,local)<=-Q(1,9)
    assert -3*r-1+max(0,a-r)<=-4*r
    assert Q(2,3)/2+Q(1,3)/4==Q(5,12)
    assert Q(1,2)+Q(5,12)+Q(1,12)==1
    assert max(-g-a,d-Q(2,9)-a,20*d,a-2-Q(1,9),a-2+d)==-t
    # Dropping the residual gain at positive depth fails this target.
    assert d-a>-t
    assert local>-t


if __name__=='__main__':
    for r in (Q(3,4),Q(8,9)):
        check(r)
    print("smooth self-test margins and interpolation passed")
