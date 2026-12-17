"""Dyadic energy budgets, exact small-control posteriors, no Wilson simulation."""
from fractions import Fraction as F
from math import comb


def dyadic(D, k, count_dim, levels):
    # Normalized h=1, one unit packing constant, geometric upper count.
    return sum((F(2**(count_dim*j),(D*2**j)**(4+2*k))
                for j in range(levels)), F(0))


for k in (0,1):
    for D in (4,16,64,256):
        cap = F(1,1- F(1,2**(1+2*k)))
        for levels in (1,8,32,128):
            patch = dyadic(D,k,3,levels)
            assert patch * D**(4+2*k) <= cap
            annulus = F(1,(64*D**2)**(2+2*k))
            assert annulus * D**(4+2*k) <= 1
            if k==0:
                assert dyadic(D,k,4,levels)*D**4 == levels
        print("k D normalized patch+annulus",k,D,
              format(float((patch+annulus)*D**(4+2*k)),".9f"))
assert 2+F(3,8) == F(19,8)
assert 8*(2+F(3,8)) == 19 and 8*(2+F(3,4)) == 22


def static(n,b):
    p=(1+b)/2
    q=1-p
    total=F(0)
    for j in range(n+1):
        a = p**j*q**(n-j)
        d = q**j*p**(n-j)
        total += comb(n,j)*b*b*(a-d)**2/(2*(a+d))
    return total


b=F(1,3)
prev=-1
for n in (0,1,4,16,64,128):
    v=static(n,b)
    assert prev < v < b*b
    prev=v
    print("static n normalized mean square",n,format(float(v/(b*b)),".9f"))
assert prev >= F(999,1000)*b*b
print("four-dimensional zeroth-order normalized patch budget grows with levels")
