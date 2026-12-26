"""HA214 finite checks using the Python standard library."""
from fractions import Fraction as Q
from itertools import combinations
from math import cos, sin


def character(j, x):
    # Recurrence of sin((j+1)t)/sin(t) at x=cos(t).
    a,b = Q(0), Q(1)
    for _ in range(j):
        a,b = b, 2*x*b-a
    return b


def spherical():
    # Integrate the degree-j polynomial in the axis dot product exactly.
    for x,s,y,t in [(Q(3,5),Q(4,5),Q(5,13),Q(12,13)),
                    (Q(-4,5),Q(3,5),Q(0),Q(1))]:
        assert x*x+s*s == y*y+t*t == 1
        a,b = [],[Q(1)]
        for j in range(20):
            mean = sum(c/Q(k+1) for k,c in enumerate(b) if k%2 == 0)
            assert mean == character(j,x)*character(j,y)/(j+1)
            c = [Q(0)]*(len(b)+1)
            for i,z in enumerate(b):
                c[i] += 2*x*y*z
                c[i+1] -= 2*s*t*z
            for i,z in enumerate(a):
                c[i] -= z
            a,b = b,c
    # Common axis instead of a uniform relative axis fails.
    assert character(1, x*y-s*t) != character(1,x)*character(1,y)/2


def cap():
    for l in (1,2,4,9,32):
        for j in range(1,12*l+1):
            low = j+1 <= 8*l
            for i in range(9):
                t = (1+i/8)/(l*(16 if low else 2))
                deficit = 1-sin((j+1)*t)/((j+1)*sin(t))
                if low:
                    assert deficit >= j*j/(4096*l*l)
                else:
                    assert deficit > 0.5
    assert sum((j+1)/j**4 for j in range(1,2048)) < 3


def graph():
    edges = list(combinations(range(4),2))
    for bits in range(1<<len(edges)):
        e = {entry for i,entry in enumerate(edges) if bits>>i&1}
        triangles = [A for A in combinations(range(4),3)
                     if all(pair in e for pair in combinations(A,2))]
        if not triangles:
            assert len(e) <= 4
            if len(e) == 4:
                assert all(sum(v in edge for edge in e) == 2 for v in range(4))
    for l in (1,2,8,32):
        n = 8*l**5
        a,t = l**3,Q(l*l,n)
        assert a*t == Q(1,8)
        assert sum(a**(p-4)*t**p for p in range(5,25)) < t**4/7
        assert Q(a,n**4) <= t**4


if __name__ == '__main__':
    for test in (spherical, cap, graph):
        test()
        print(test.__name__, 'ok')
