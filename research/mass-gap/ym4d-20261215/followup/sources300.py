"""Exact finite tests of the product argument in sources300.md."""
from fractions import Fraction as Q
from itertools import product


def run(p, a, b, c):
    mass, f = (p, 1-p), (1-p, -p)
    matrix = ((a,b),(b,c))
    norm = p*(1-p)
    u = v = 0
    for i,j in product(range(2), repeat=2):
        z = mass[i]*mass[j]*matrix[i][j]/norm
        u += z*f[i]**2
        v += z*f[i]*f[j]
    assert abs(v) <= min(u, 1-u)
    for d in range(1,13):
        assert 0 <= u**d-v**d <= u-v


if __name__ == "__main__":
    for p in (Q(1,2), Q(1,7), Q(1,10**6)):
        for a,b,c in product((Q(0),Q(1,3),Q(1)), repeat=3):
            run(p,a,b,c)
    for r in (Q(0), Q(1,2), Q(999,1000), Q(1)):
        spectator = (1+(1-r*r))/2
        assert spectator == 1-r*r/2
        if 0 < r < 1:
            assert (1-r*r)*spectator**50 < (1-r*r)/100
    # A raw likelihood can violate the complementary bound.
    u,v = Q(3,4), Q(1,2)
    assert u**2-v**2 > u-v
    print("Common-exchange replica and spectator tests passed")
