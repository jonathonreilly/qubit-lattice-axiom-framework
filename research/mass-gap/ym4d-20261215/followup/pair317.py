"""Finite checks for TP317. Run with python3 pair317.py. No simulations."""
from fractions import Fraction as Q
from itertools import product
from math import exp, sin


def packing(s):
    vertices = list(product(range(s), repeat=3))
    edges = []
    blocked = set()
    for x in vertices:
        y = ((x[0] + 1) % s, x[1], x[2])
        if x in blocked or y in blocked:
            continue
        edges.append((x, y))
        for v in (x, y):
            blocked.add(v)
            for j in range(3):
                for a in (-1, 1):
                    u = list(v)
                    u[j] = (u[j] + a) % s
                    blocked.add(tuple(u))
    owner = {v: i for i, e in enumerate(edges) for v in e}
    assert len(owner) == 2*len(edges) and 28*len(edges) >= s**3
    for v, i in owner.items():
        for j in range(3):
            w = list(v)
            w[j] = (w[j] + 1) % s
            assert owner.get(tuple(w), i) == i


def symmetrize():
    points = (0, 1, -1, 1j, -1j, 1+1j)
    for u, v in product(product(points, repeat=2), repeat=2):
        n = sum(abs(a*b) for a in u for b in v)
        for p in (-1, 1, 2, 1j, 2+3j):
            diff = sum(abs(u[j]*v[i] - p*u[i]*v[j])
                       for i, j in product(range(2), repeat=2))
            assert 3*diff + 1e-12 >= abs(1-p)*n
    # An arbitrary antisymmetric matrix would invalidate this bound at p=-1.
    assert abs(1+(-1)) == 0 and abs(1-(-1)) > 0


def fraction(b, ell):
    # Two-state transfer with weight t for a flip, one otherwise.
    # Count flips cyclically. Compare the bulk share with a log derivative
    # computed from the two eigenvalues, at an exact rational parameter.
    t = Q(1, 3)
    def track(n, retained):
        z = e = 0
        for word in product((0, 1), repeat=n):
            switches = [int(word[i] != word[(i+1) % n]) for i in range(n)]
            weight = t**sum(switches)
            z += weight
            e += weight*sum(switches[i] for i in retained)
        assert z == (1+t)**n + (1-t)**n
        return e/z
    def score(n):
        return n*t*((1+t)**(n-1)-(1-t)**(n-1))/((1+t)**n+(1-t)**n)
    join = track(2*b, [i for i in range(2*b) if i % b < ell])
    separate = 2*track(b, range(ell))
    assert join-separate == Q(ell,b)*(score(2*b)-2*score(b))
    assert join-separate != score(2*b)-2*score(b)


if __name__ == "__main__":
    for side in range(5, 13):
        packing(side)
    # sqrt(26)-5 > 1/11, with room for both score losses
    assert 26 > (5+Q(1,11))**2 and Q(1,11)-Q(12,512) > Q(1,50)
    for r in (0.01, 1, 5, 100):
        assert 1-(sin(r)/r)**2 > 0.2*min(1, r*r)
    symmetrize()
    for b in (4, 6):
        for ell in range(1, b):
            fraction(b, ell)
    for m in (100, 10000):
        def purity(y):
            return (1+y*y)/(1+y)**2
        assert purity(exp(-3)) > 0.79 > purity(exp(-3/m))
    print("TP317 packing, field margin, conditional loss, tensor, action and controls passed")
