"""Exact finite diagnostics for smooth14. Standard library only."""
from fractions import Fraction as Q
from itertools import product


def rectangles(r):
    # Local sections with a nonzero value on the top corner.
    def q(i,j):
        return 2*i*j+i-4*j+7 if i < r and j < r else 0
    b = {(i,j): q(i,j)-q(i+1,j)-q(i,j+1)+q(i+1,j+1)
         for i,j in product(range(r), repeat=2)}
    for x,y in b:
        assert sum(b[i,j] for i,j in b if i>=x and j>=y) == q(x,y)
    d = 1
    while d <= r:
        for w,h in product(range(1,r+1), repeat=2):
            partial = 0
            for i,j in product(range(0,r,d),repeat=2):
                partial += i<w and j<h and (i+d>w or j+d>h)
            assert partial <= 2*(r//d)
        d *= 2


def colors():
    # The derivative direction a disappears in b for distinct colors.
    for a,b in product(range(3), repeat=2):
        gen = tuple(int(i==a) for i in range(3))
        assert bool(gen[b]) == (a==b)
    # Violating the color condition allows a disconnected product.
    law = list(product((-1,1),repeat=2))
    assert sum(x*x for x,y in law) > 0 == sum(x*y for x,y in law)


def powers():
    # All powers here use T as the base, lambda >= T^2.
    for i in range(51):
        d = Q(i,100)
        R = Q(5,4)
        assert Q(7,2)*d-1 <= 4*d-1 and 5*d-2 <= 4*d-1
        assert 2-d-2*R <= -Q(1,2)
        assert max(d-2,d/2-2) <= -Q(1,2)
    assert 2-2*Q(6,5) > -Q(1,2)  # crude near count fails below threshold
    l,r = Q(135,100),Q(128,100)
    assert r>=5*l/8 and min(r,l)+l/4 == Q(16175,10000)


if __name__ == "__main__":
    for r in (1,2,4,8,16):
        rectangles(r)
    colors()
    powers()
    print("341 partial rectangles, color control and scale powers passed")
