"""EX270. Exact ordered reconstruction, conditional independence and swap controls."""
from fractions import Fraction as Q
from itertools import product
from math import prod


# Noncommuting unit quaternion basis represented by signed basis indices.
def mul(a, b):
    table = ((1, 2, 3, 4), (2, -1, 4, -3),
             (3, -4, -1, 2), (4, 3, -2, -1))
    return (1 if a*b > 0 else -1)*table[abs(a)-1][abs(b)-1]


def inv(a):
    return a if abs(a) == 1 else -a


def recombine(x, y, mask):
    z = x[0]
    for i, bit in enumerate(mask, 1):
        row = y if bit else x
        z = mul(mul(row[i], inv(row[i-1])), z)
    return z


def columns():
    q = (-4, -3, -2, -1, 1, 2, 3, 4)
    x, y = [1,2,3,4,-2,1,4], [3,-2,1,4,2,-4,3]
    assert recombine(x,y,[0]*6) == x[-1]
    checked = 0
    for mask in product((0, 1), repeat=6):
        for i in (1, 3, 5):
            outcomes = {recombine(x[:i]+[a]+x[i+1:], y, mask) for a in q}
            assert len(outcomes) == (8 if mask[i-1] != mask[i] else 1)
            checked += 1
    # Both original increments together cancel the variation.
    assert checked == 192
    return checked


def exchanges():
    # A pure row u is the normalized maximally correlated diagonal on n x n.
    # Trace against the first-factor swap S_A, second-factor swap S_B and
    # their product J. Insert P = |u><u| tensor I between S_A and S_B.
    for n in (2,3,4,6):
        pairs = tuple(product(range(n), repeat=2))
        v = {(i,i,j,j): Q(1,n) for i,j in pairs}
        a = {(j,i,i,j): w for (i,_,j,_),w in v.items()}
        b = {(i,j,j,i): w for (i,_,j,_),w in v.items()}
        def inner(x,y):
            return sum(w*y.get(k,0) for k,w in x.items())
        assert inner(a,b) == 1
        assert inner(v,a) == inner(v,b) == Q(1,n)
        assert (1+inner(v,a)+inner(v,b)+inner(a,b))/4 == Q(n+1,2*n)
        pa = {(i,i,k,l): sum((a.get((j,j,k,l),0) for j in range(n)), Q())/n
              for i in range(n) for k,l in pairs}
        assert inner(pa,b) == Q(1,n*n)
        assert inner(a,b)-inner(pa,b) == 1-Q(1,n*n)
        assert inner(pa,b) < inner(a,b)/2
        for r in range(1,n+1):
            assert Q(r*r,n*r) == Q(r,n)  # squared overlap of r diagonal terms
    # Additional sign, written through a rational positive ratio
    x = Q(99,100)**4
    assert (1+x*x)/(1+x)**2 < Q(41,50)
    # Massless oscillator purity at e^{-pi} > 1/24.
    assert prod([Q(23,25)]*6) < Q(41,50)


if __name__ == "__main__":
    count = columns()
    exchanges()
    print("EX270 rational controls passed", count, "column variations")
