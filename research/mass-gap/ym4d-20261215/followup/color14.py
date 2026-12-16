"""Endpoint and symmetry checks for the centered transport estimate."""
from fractions import Fraction as Q
from itertools import product


def powers():
    l, r, a, b = (Q(i,100) for i in (130,101,90,32))
    D, U = Q(435,1000), Q(42,100)
    g, d = l/3, r-l
    assert 2*g < a < 1 < r < 11*l/12
    path = max(2*r-2, 3*a-2, r+2*a-2, r-g)
    single = max(r-2, 3*a-2, 1-g)
    assert path <= Q(81,100) and single <= Q(70,100)
    assert max(-g,2*d,r+6*d,r-2,path-l) <= -g
    assert max(2*g-l,-g) <= -Q(41,100)
    centered = max(b+max(-r,r-2*l,2*d,-2,single-l,-l),d)
    assert max(centered,-b/2,-g) <= -Q(15,100)
    assert max(-D,2*D-l,D-2,single-l,-U) <= -Q(41,100)
    assert 3-2*l-Q(41,100) < 0 < 3-2*l
    assert 3+r-3*l-Q(15,100) < 0 < 3+r-3*l
    assert 3+2*r-4*l < 0
    # H summation saves R in the derivative on the earlier coefficient.
    assert 3-3*l < 0 < 3+r-3*l
    # Ignoring the derivative on the second factor in a centered product
    # would be invalid. Without centering its relative charge can be 1.
    uncentered = max(Q(x,y) for y in range(1,33) for x in range(1,y+1))
    assert uncentered == 1 and d<0


def color():
    # A fixed component of a cross product can have nonzero input,
    # while the rotation average of any vector vanishes.
    rotations = [s for s in product((-1,1),repeat=3) if s[0]*s[1]*s[2]==1]
    for i in range(3):
        j,k = (i+1)%3, (i+2)%3
        assert all(s[j]*s[k]==s[i] for s in rotations)
        assert sum(s[j]*s[k] for s in rotations)==0
    # The product itself can have a nonzero disconnected term.
    # A Rademacher pair with coincident entries and constant Y gives 1.
    values=(-1,1)
    assert sum(x*x for x in values)==2
    assert sum(x*y for x,y in product(values,repeat=2))==0


if __name__=="__main__":
    powers()
    color()
    print("centered transport scales and color checks passed")
