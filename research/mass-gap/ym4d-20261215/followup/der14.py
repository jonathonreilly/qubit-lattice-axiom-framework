"""Exact arithmetic and plane path controls for der14."""
from fractions import Fraction as Q
from itertools import product


def powers(e):
    L, R = Q(4,3)+e, 1+2*e
    D, S = Q(45,100), Q(2,3)
    errors = [-R,R-2*L,4*(R-L),-2]
    assert max(errors) <= -1
    assert S+max(errors) <= -Q(1,3)
    assert 1-L <= -Q(1,3)
    odd = [-D,2*D-L,D-2,1-L]
    assert max(odd) <= -Q(1,3)
    assert 3-2*L-Q(1,3) == -2*e
    assert 3+R-3*L == -e
    assert 2*Q(3,5)-L > -Q(1,3)
    assert 3-2*L>0


def shells():
    for s,a,b in product((1,2,4,8,16,32,64,128),repeat=3):
        m = 128
        if b < a:
            c = (1+Q(s,a))**2*Q(min(a,s+b),b)*Q(a**3,m**2)
            assert c <= 8*s*m
        else:
            assert s*s*b <= m*m*s*m
    # A line of s points inside the plane realizes at least s
    # and at most Cs, even though charging all s^2 sites would be larger.
    for s in (1,2,4,8,16):
        c = sum(Q(1,(1+max(abs(x-y),z))**3)
                for x,y,z in product(range(s),repeat=3))
        assert s<=c<=20*s


if __name__ == "__main__":
    for e in (Q(0),Q(1,1000),Q(1,60),Q(1,50)):
        powers(e)
    shells()
    print("derivative powers, failing radius and plane path bounds passed")
