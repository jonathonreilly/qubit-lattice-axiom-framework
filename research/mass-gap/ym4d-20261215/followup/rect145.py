"""Finite controls for the tilted, repeated-mark argument. Python 3, no dependencies."""
from fractions import Fraction as Q
from itertools import product
from math import exp, log, log1p, isclose
from collections import Counter

def matmul(a, b):
    bt = tuple(zip(*b))
    return [[sum(x*y for x, y in zip(row, col)) for col in bt] for row in a]

def square_seam():
    # Actual periodic nearest-neighbor spin square, edge weight 2 on equal spins.
    # This tests only the gluing geometry, with an independent edge enumeration.
    s = 4
    edges = [(s*t+x, s*((t+dt)%s)+(x+dx)%s)
             for t, x in product(range(s), repeat=2)
             for dt, dx in ((1, 0), (0, 1))]
    direct = sum(1 << sum(conf[i] == conf[j] for i, j in edges)
                 for conf in product((0, 1), repeat=s*s))
    # In layer a=t+x, label sites by t. At a+1 the two neighbors
    # have labels t and t+1. Use a translated even-layer frame.
    rows = list(product((0, 1), repeat=s))
    v = [[1 << sum((a[t] == b[t]) + (a[t] == b[(t+1)%s])
                   for t in range(s)) for b in rows] for a in rows]
    d = matmul(v, tuple(zip(*v)))
    d2 = matmul(d, d)
    wrong = sum(d2[i][i] for i in range(len(rows)))
    twisted = sum(d2[i][rows.index(a[2:]+a[:2])] for i, a in enumerate(rows))
    assert direct == twisted and wrong != twisted
    print("periodic spin square, twisted, untwisted", direct, twisted, wrong)

def two_state():
    r = Q(7, 8)
    a, b = (1+r)/2, (1-r)/2
    d = [[a,b],[b,a]]
    power = matmul(d, matmul(d, d))
    swapped = [row[::-1] for row in power]
    assert sum(power[i][i] for i in range(2)) == 1+r**3
    assert sum(swapped[i][i] for i in range(2)) == 1-r**3
    anti = matmul([[Q(1,2),Q(-1,2)],[Q(-1,2),Q(1,2)]], swapped)
    assert sum(anti[i][i] for i in range(2)) == -(r**3)

def stencil():
    # Each pair records (t,x) in half strides. Compare the expanded
    # product of tilted differences with an ordinary spatial second difference.
    def multiply(a, b):
        c = Counter()
        for (t,x), i in a.items():
            for (u,y), j in b.items():
                c[t+u,x+y] += i*j
        return {k:v for k,v in c.items() if v}
    first = Counter({(0,0): 1, (1,1): -1})
    second = Counter({(1,1): 1, (0,2): -1})
    unit = first.copy()
    unit.update(second)
    assert multiply(unit, unit) == {(0,0):1, (0,2):-2, (0,4):1}
    wrong = first.copy()
    wrong.update({(0,0):1, (-1,1):-1})
    assert multiply(wrong, wrong) != multiply(unit, unit)
    for assignment in product((0,1), repeat=8):
        orders = [assignment.count(sign) for sign in (0,1)]
        assert sum(orders) == 8
    # Each physical slot is a pair of repeated positions half a circle apart.
    s = 192
    for x, y in product(range(8,18), repeat=2):
        for sign in (-1,1):
            pts = [(sign*t+u)%s for t in (0,s//2) for u in (x,y)]
            assert (pts[2]-pts[0])%s == s//2
            assert pts[1]-pts[0] == y-x
    # Two otherwise disjoint bins a half period apart would collide.
    assert (s//2+11+s//2)%s == 11

def pressure():
    # The x-direction extrapolation must retain the Perron factor.
    eig = (Q(3,2),Q(3,4),Q(1,3))
    tr = lambda n:sum(x**n for x in eig)
    for s in (4,8,12):
        assert tr(3*s) <= eig[0]**(2*s)*tr(s)
        assert tr(3*s) > tr(s)
        assert tr(2*s) <= eig[0]**s*tr(s)
        # A fixed number of identical summands cancels from the ratio.
        assert (243*tr(s))/(243*tr(2*s)) == tr(s)/tr(2*s)

def heat():
    for L in (32,128,512):
        C=4
        b=C*log(L)
        def f(t,mass):
            return sum((j**3-(j-1)**3)*log1p(exp(-t*(mass+j/L)))
                       for j in range(1,L+1))
        g=f(b,1)-f(L,1)
        z=f(b,0)-f(L,0)
        floor_shell=int(L/b)
        assert 0 < g <= 1/L
        assert z >= floor_shell**3*log1p(exp(-1))-f(L,0)
        assert z > log(L)
        # Remove the static log multiplicity in both directions.
        static = L*L*log(2)
        assert isclose((static+f(b,0))-(static+f(L,0)),z,rel_tol=1e-10)
        print("L, gapped and massless log ratios",L,format(g,'.7g'),format(z,'.7g'))

if __name__ == '__main__':
    square_seam()
    two_state()
    stencil()
    pressure()
    heat()
