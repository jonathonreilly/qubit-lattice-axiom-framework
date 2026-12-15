"""Exact scale diagnostics for the longer smooth estimate."""
from fractions import Fraction as Q
from itertools import product


def powers():
    # Exponents in T, lambda >= T^(3/2), R >= T.
    L = Q(3,2)
    assert 2*(1-L) <= -1 < 1-L
    for i in range(51):
        d = Q(i,100)
        assert max(Q(7,2)*d-1,5*d-L) <= 4*d-1
        assert d-2*L <= -L-Q(1,2)
        for j in range(100,160):
            r = Q(j,100)
            assert 2-d-L-2*r <= -r-Q(1,2)
    assert 2-L-2 > -L-Q(1,2)  # stronger target fails on close pairs
    l,r = Q(13,10),Q(101,100)
    assert 2*l/3<=r<=11*l/12
    assert l/4+l>=l/3+r and l/3==Q(13,30)


def kernel(v):
    return Q(1,(1+max(map(abs,v)))**3)


def two_kernel():
    # Model the worst allowed linear seam envelope in the bounded box.
    vlist = list(product(range(-5,6),repeat=4))
    for d in (1,2,4):
        for u in ((d,0,0,0),(-d,d,-d,d),(0,0,0,0)):
            total = sum(kernel(v)*(d+max(map(abs,v)))*
                        kernel(tuple(x-y for x,y in zip(v,u))) for v in vlist)
            assert total <= 100*d


if __name__ == "__main__":
    powers()
    two_kernel()
    print("two local steps, near-pair alternative and nine kernel samples passed")
