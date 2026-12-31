"""EP318 rational interpolation and diagonal-block diagnostics."""
from fractions import Fraction as F
from itertools import product


def sign(a,b):
    return (-1)**((a & b).bit_count())


def tests():
    for d in range(1,6):
        n = 2**d
        for i,j in product(range(n),repeat=2):
            assert sum(sign(i,k)*sign(j,k) for k in range(n)) == n*(i==j)
    for root in (1,2,3,4):
        q = root**2
        h = {(i,j): F(i+j+2,2*q) for i,j in product(range(q),repeat=2)}
        a = F(0)
        for (i,j),z in h.items():
            p = F(int(i==j),q)
            r = F(1,q*q)
            x = F(int(i==j),root**3)
            assert x*x == p*r
            assert (x+F(1,q**3))**2 > p*r
            a += x*z*z
        assert a == sum(h[i,i]**2 for i in range(q))/root**3
        assert a <= F(1,root)
        if root>1:
            assert F(1,root**4) < F(79,100)
        # Ungrounded inference from restricting the span to constants.
        assert sum(F(1,q*q) for _ in h)==sum(F(1,q) for _ in range(q))==1
    print("EP318 rational controls passed")


if __name__ == "__main__":
    tests()
