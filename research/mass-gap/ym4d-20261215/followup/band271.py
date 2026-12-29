"""AB271 exact checks of SU(2) character weights, bins and interpolation.
These tests work in finite examples and supply no Wilson heat bound.
"""
from fractions import Fraction as F
from math import factorial
from itertools import product


def spin_pair(a, b):
    # Multiply the Laurent polynomials, then recover coefficients by differences.
    counts = {}
    for i, j in product(range(-a, a+1), range(-b, b+1)):
        counts[i+j] = counts.get(i+j, 0) + 1
    d = (2*a+1)*(2*b+1)
    mass = F(0)
    for l in range(a+b+2):
        mult = counts.get(l, 0)-counts.get(l+1, 0)
        assert mult == int(abs(a-b) <= l <= a+b)
        mass += F((2*l+1)*mult, d)
    assert mass == 1


def interpolation(n):
    # Uneven positions in middle halves of equal bins in [4,8].
    nodes = [4+F(4*i+1+2*(i % 2), n) for i in range(n)]
    coeffs = []
    for i, x in enumerate(nodes):
        b = F(1)
        for y in nodes:
            if x != y:
                b *= y/(y-x)
        assert abs(b) <= F((4*n)**(n-1), factorial(i)*factorial(n-1-i))
        coeffs.append(b)
    for j in range(n):
        assert sum(b*x**j for b, x in zip(coeffs, nodes)) == (j == 0)
    # An additional degree needs a remainder.
    assert sum(b*x**n for b, x in zip(coeffs, nodes)) != 0


def bins(a, b, j):
    # Shell l=a,...,b. Two masks with very different conditional laws.
    laws = []
    for shift in (0, 1):
        vals = {i: F(i+1) for i in range(a, b+1) if i % 2 == shift}
        laws.append({i: v/sum(vals.values()) for i, v in vals.items()})
    def coefficient(left, right):
        return sum(p*q/((2*l+1)*(2*r+1)*(2*j+1))
                   for l, p in left.items() for r, q in right.items()
                   if abs(l-r) <= j <= l+r)
    exact = sum(coefficient(x, x) for x in laws)/2
    groups = [list(range(i, min(i+j+1,b+1))) for i in range(a,b+1,j+1)]
    lower = sum(sum(law.get(i, 0) for i in g)**2 for g in groups for law in laws)/2
    assert lower >= F(1, len(groups))
    assert exact >= lower/((2*b+1)**2*(2*j+1))
    if j == 0:
        # Independent masks would not give the required same-mask identity.
        separate = sum(coefficient(x,y) for x,y in product(laws,repeat=2))/4
        assert separate != exact and exact == 2*separate


def tails():
    for j in range(1, 80):
        weights = [abs(2*i) for i in range(-j,j+1)]
        assert 3*sum(w >= j for w in weights) >= len(weights)
        assert 3*sum(w*w for w in weights) == 4*j*(j+1)*(2*j+1)
    for r in [F(1,1000), F(9,10), F(1)]:
        p = [F(1,1)/(1+r), r/(1+r)]
        eps = (1-sum(x*x for x in p))/2
        assert eps == p[0]*p[1]
        assert (eps > F(9,100)) == (r > F(1,9) and r < 9)


if __name__ == "__main__":
    for i,j in product(range(20),repeat=2):
        spin_pair(i,j)
    for n in range(2, 22):
        interpolation(n)
    for a in (3, 5, 12, 23):
        for j in range(0,a+1):
            bins(a, 2*a, j)
    tails()
    print("Character products, same-mask bins, interpolation and tail controls passed")
