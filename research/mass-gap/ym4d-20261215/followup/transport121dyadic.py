"""Finite self-checks for the last decomposition in TR121."""
from fractions import Fraction
from itertools import product
from transport121 import path


def roots_and_scales():
    sites = list(product(range(4), repeat=4))
    root = {(x, h): tuple((i//h)*h for i in x) for x in sites for h in (1,2,4)}
    p = {x: set(path(x)) for x in sites}
    def dist(x,y):
        return len(p[x] ^ p[y])
    heights = set()
    assigned = {}
    for x,y in product(sites, repeat=2):
        good = [h for h in (1,2,4) if dist(root[x,h],root[y,h]) <= 9*h]
        h0 = min(good)
        heights.add(h0)
        assert good == [h for h in (1,2,4) if h >= h0]
        if h0 > 1:
            assert dist(x,y) > h0/2
        for h in (1,2,4):
            t = max(1,h//2)
            key = (h,root[x,t],root[y,t])
            assert assigned.setdefault(key,h == h0) == (h == h0)
    assert heights == {1,2}

    # Points on opposite sides of a large dyadic cut.
    for side in (8,16,32,64):
        x = (side-1,side-1,0,0)
        y = (0,0,side-1,side-1)
        for h in (1,2,4,8,16,32,64):
            if h >= side:
                break
            u = tuple(i//h*h for i in x)
            v = tuple(i//h*h for i in y)
            if len(set(path(u)) ^ set(path(v))) > 9*h:
                assert len(set(path(x)) ^ set(path(y))) > h


def clipping():
    for b in (16,32,64,128,256):
        for L in (2,4,8,16,32):
            if 8*L > b:
                continue
            h = b
            while h:
                t = max(1,h//2)
                masks = {tuple(i for i in range(t) if min(z+i,b-z-i) <= 2*L)
                         for z in range(0,b,t)}
                assert len(masks) <= 3
                if t <= 2*L:
                    assert masks <= {(),(0,),tuple(range(t))}
                else:
                    assert masks <= {(),tuple(range(2*L+1)),tuple(range(t-2*L,t))}
                h //= 2


def powers():
    for r, cutoff in ((Fraction(0),Fraction(1,5)),(Fraction(1,2),Fraction(1,6))):
        assert (5+2*r)*cutoff == 1
        for p in (Fraction(0),cutoff/2,cutoff*99/100):
            b = ((2+r/2)*p + 1-(2+r)*p)/2
            assert (r+2)*p + 2*(p-b) < 0
            assert (r+2)*p + b-1 < 0
            assert (4*r+8)*p + 4*(b-1) < 0
            assert (2*r+5)*p - 1 < 0
            assert (2*r+4)*p + 2*(b-1) < 0


if __name__ == '__main__':
    roots_and_scales()
    clipping()
    powers()
    print('TR121 dyadic assignments, clipped subcells and improved powers pass')
