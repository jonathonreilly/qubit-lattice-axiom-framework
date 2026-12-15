"""Rational power and color checks for stopped13.md."""
from fractions import Fraction as Q
from itertools import product


def cross(x,y):
    return tuple(x[(i+1)%3]*y[(i+2)%3]-x[(i+2)%3]*y[(i+1)%3]
                 for i in range(3))


if __name__ == "__main__":
    L,R,S,G = Q(1499,1000),Q(1475,1000),Q(6,100),Q(3,100)
    W = Q(45,100)
    assert S-W <= -G and 3*S-L <= -G and R-L-G < 0
    base,step = 3-2*L,R-L
    assert base>0
    for name,v in {"linear":base-G, "cross":base+step, "matched":base+step,
                   "interior":3+R-3*L,"seam":base-S,
                   "cubic":base-W,"replacement":base-L}.items():
        assert v<0
        print(name,v)
    assert 3-2*L+Q(149,100)-L < 0
    assert 3-2*Q(149,100)+Q(1485,1000)-Q(149,100)>0
    missed = 0
    for i,j in product(range(3),repeat=2):
        e = tuple(int(k==i) for k in range(3))
        for c in product((-1,0,1),repeat=3):
            assert cross(c,e)[i]==0==cross(e,c)[i]
            missed += int(cross(c,e)[j]!=0)
    assert missed>0
    print("same-color cancellations and unmatched failures tested")
