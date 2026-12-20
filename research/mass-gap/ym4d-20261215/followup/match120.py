"""Finite arithmetic checks for the neutral-cylinder argument. No Wilson sampling."""
from fractions import Fraction as F
from itertools import product
from math import comb

def sign(q, c):
    return (-1)**bin(q & c).count("1")

def twists():
    # Exact Fourier extraction for all 8 twists, including negative components.
    z = [F(k, 31) for k in (8, 1, 4, 6, 9, 0, 3, 0)]
    h = [sum(sign(q, c) * z[c] for c in range(8))/8 for q in range(8)]
    assert min(h) < 0 and max(map(abs, h)) == h[0]
    for c in range(8):
        assert z[c] == sum(sign(q, c)*h[q] for q in range(8))
    for n in (2, 4, 6, 8):
        assert h[0]**n <= sum(a**n for a in h) <= 8*h[0]**n
        # Identity-sector-only support attains the factor 8 before taking roots.
        assert sum(F(1, 8)**n for _ in range(8)) == 8*F(1, 8)**n

def diagonal():
    # A positive transfer on the eight flat signs with exactly one level per
    # character. Direct shifted path enumeration versus diagonal insertions.
    step = [F(i, 16) for i in (9, 1, 1, 1, 1, 1, 1, 1)]
    mark = [F(i, 23) for i in (1, 2, 3, 4, 6, 1, 0, 1)]
    def conv(x, y):
        return [sum(x[c]*y[c ^ j] for c in range(8)) for j in range(8)]
    def eigen(x):
        return [sum(sign(q,c)*x[c] for c in range(8)) for q in range(8)]
    r = eigen(step)
    h = eigen(mark)
    assert r[0] == 1 and min(r) > 0 and min(h) < 0
    for gaps in ([5, 5], [3, 5, 3, 5], [3, 3, 3, 3, 3, 5]):
        x = [F(1)] + [F(0)]*7
        for gap in gaps:
            x = conv(x, mark)
            for _ in range(gap):
                x = conv(x, step)
        n = len(gaps)
        tr = 8*x[0]
        assert tr == sum(h[q]**n * r[q]**sum(gaps) for q in range(8))
        assert h[0]**n <= tr <= 8*h[0]**n
    # In the tilted sum, even shifts fix all real one-dimensional leaders.
    assert all(d**6 == 1 for d in (-1, 1))
    assert (-1)**3 < 0

def moments():
    for triple in product(range(-3, 4), repeat=3):
        w = (F(1,3), F(1,4), F(1,5))
        moment = lambda k: sum(t*x**k for t,x in zip(w, triple))
        for k in range(2, 12, 2):
            assert moment(k) >= moment(1)**k
    # Replacing even powers by odd powers can reverse the comparison.
    x = (2, -3)
    p = (F(3,4), F(1,4))
    assert 0 < sum(t*y for t,y in zip(p,x))
    assert sum(t*y**3 for t,y in zip(p,x)) < 0
    for n in range(2, 14):
        for y in (F(1,7), F(1), F(5,3), F(41)):
            ev = sum(comb(n,k)*y**k for k in range(0,n+1,2))
            assert 2*ev == (1+y)**n + (1-y)**n
            assert 2*ev >= (1+y)**(n-1)

def gram():
    # Rational orthogonal columns. Each weighted trace costs one operator norm.
    cols = [[F(sign(q,c), 2) for q in range(4)] for c in range(4)]
    for i,j in product(range(4), repeat=2):
        assert sum(x*y for x,y in zip(cols[i],cols[j])) == (i == j)
    for chosen in product((0, 1), repeat=4):
        weights = [F(1, n) for n in (1, 3, 5, 8)]
        total = sum(w*cols[j][k]**2 for j,b in enumerate(chosen) if b
                    for k,w in enumerate(weights))
        assert total <= sum(weights)
    # Proper cyclic gap terms have at most two incident insertions per gap.
    for n in range(2, 11):
        for mask in product((0, 1),repeat=n):
            hit = sum(bool(mask[i] or mask[i-1]) for i in range(n))
            assert hit <= 2*sum(mask)

def budget():
    assert 1 - (F(25,4)+3)/11 == F(7,44)
    assert 1 - F(16,5)/11 == F(39,55)
    assert 1 - F(3)/11 == F(8,11)
    assert F(1,20) + F(1,10) < F(7,44)

if __name__ == "__main__":
    twists()
    diagonal()
    moments()
    gram()
    budget()
    print("neutral cylinders: character moments, shifted signs, even powers, Gram and budgets pass")
