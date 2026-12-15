"""Exact scale costs and transverse placement diagnostics."""
from fractions import Fraction as Q
from math import floor


def check_offset():
    for j in range(6,15):
        s = 2**j
        offset = s//3
        for i in range(5,j+1):
            a = 2**i
            dist = min(offset % a, a-offset % a)
            assert 4*dist >= a
            # Each restricted line at distance d costs O(1/(1+d)).
            charge = sum(Q(a,1+abs(k*a-offset)) for k in range(-4*s//a,4*s//a+1))
            assert charge <= 12+4*j
        # Placing the plane exactly at a seam yields a linear charge at that scale.
        assert s > 12+4*j


if __name__ == "__main__":
    p,d,t = Q(3,2),Q(9,8),Q(3,4)
    alpha=d-p
    cubic = [
        2-d-t/2, 2-p, 2+d-2*p, 2+4*alpha, 2+alpha-d,
        2+alpha-p, 2+alpha+d-2*p, 2+2*d-3*p
    ]
    quadratic = [1,4-2*p,2-p]
    assert max(cubic)==Q(1,2)
    assert max(quadratic)==1
    assert 2-d>Q(1,2) and 3+d-2*p>1
    assert 2+3*alpha>Q(1,2)
    check_offset()
    print("initial, cubic and quadratic powers, offsets and three lost bounds passed")
