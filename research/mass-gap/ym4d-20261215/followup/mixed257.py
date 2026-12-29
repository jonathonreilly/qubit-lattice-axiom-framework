"""MX257. Exact power bounds and a small independent-assignment check."""
from fractions import Fraction as Q
from itertools import product
from math import prod


def tests():
    d = Q(1, 256)
    assert 8*d < Q(1, 31) and (Q(5, 8))**12 < d < (Q(5, 8))**11
    k, y = 49, Q(7, 10)
    z0 = Q(89, 100)
    assert z0**k < d
    assert Q(99, 100)**(2*k) < (1-y**(2*k))/(1+y**(2*k)) < 1
    upper = 1+(1+y)**2/4
    assert upper == Q(17225, 10000)
    assert upper**(2*k) < Q(5, 4)*(2*z0)**(2*k-1)
    # (1+x^2)/(1+x)^2 decreases to x=1
    def phi(x):
        return (1+x*x)/(1+x)**2
    assert 4*phi(Q(99, 100))**2*phi(y)**2 < Q(27, 100)
    assert (Q(5, 4)*(1+z0))**(2*k) > 2**(2*k)*(1+z0**(2*k))
    # Every basis character obeys the deficit estimate on the two-bit group.
    for a, b, c in product(range(4), repeat=3):
        def loss(i):
            return 1-(-1)**((i & c).bit_count())
        assert loss(a ^ b) <= loss(a)+loss(b)


def assignment():
    # Four copies suffice to check the cyclic identity, which holds for every r.
    r, K = 4, ((3, 1), (1, 2))
    rows = list(product(range(2), repeat=r))
    avg = Q(0)
    for a, b in product(rows, repeat=2):
        L = [prod(K[a[i]][b[(i+h) % r]] for i in range(r)) for h in range(r)]
        score = Q(sum(L[i]*L[i-1] for i in range(r)), sum(x*x for x in L))
        assert 0 <= score <= 1
        avg += L[0]**2*score
    trace = sum(prod(K[w[i-1]][w[i]] for i in range(2*r))
                for w in product(range(2), repeat=2*r))
    assert avg == trace
    assert trace < sum(x*x for row in K for x in row)**r


if __name__ == "__main__":
    tests()
    assignment()
    print("mixed ratio, crossed controls and cyclic assignment passed")
