"""WG139 section 7. Small exact controls, no Wilson simulations."""
from fractions import Fraction as F
from itertools import product


def weighted():
    # D has columns (1,0,1), (0,1,1). B inverse diagonal 2/3, off-diagonal -1/3.
    for x, y, z in product(range(-2,3), repeat=3):
        u, v = x+z, y+z
        val = F(2,3)*(u*u-u*v+v*v)
        assert x*x+y*y+z*z-val == F((x+y-z)**2,3)
    assert 3**2+3**2 > 1+1+4  # Unweighted adjoint on (1,1,2).


def patches():
    for d in (16,32,64,128):
        for base in range(-2,3):
            sizes = []
            for off in range(d//4):
                x = base+d//2-off
                k = 1
                while x//k != (x+1)//k:
                    k *= 2
                sizes.append(k)
            assert max(sizes) <= d
            assert sum(k*k for k in sizes) <= 8*d*len(sizes)
    h = 4
    for r in (1,2,4,8):
        sites = list(product(range(-r,r+1),repeat=3))
        seam = [x for x in sites if any(i%h == 0 for i in x)]
        t = 2*(r//h)+1
        assert len(seam) == len(sites)-(2*r+1-t)**3
        assert len(seam) <= 3*t*(2*r+1)**2 < 10*len(sites)
        assert len(seam) < len(sites)


def scales():
    a, b = F(3,2), F(1,2)
    assert (3-4*a, 3-4*b) == (-3,1)
    assert (3+2*a-9, 4+2*b-4) == (-3,1)
    assert (5+2*(a-1)-9, 1+2*b-4) == (-3,-2)
    assert 4+a-9 < -3
    assert 4+2*a-9 > -3  # Full instead of restricted norm on seam.
    assert F(3,9)==F(1,3) and 1+F(3*4,9)==F(7,3)


if __name__ == "__main__":
    weighted()
    patches()
    scales()
    print("WG139 inverse precision, restricted seam, grid and powers passed")
