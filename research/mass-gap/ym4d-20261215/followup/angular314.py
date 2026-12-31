"""Exact finite controls for the conditional angular fourth-moment test."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial

def check():
    # Loose enclosures using the bracket in SH170i (5).
    assert F(1549, 1000) ** 125 * F(459, 1000) ** 98 < F(842, 1000) ** 125
    assert (F(14341, 10000) - F(842, 1000)) / 4 > F(148, 1000)
    lo,hi = F(78487,100000), F(784871,1000000)
    x = lo * 2*sum(F(1,(2*k+1)*3**(2*k+1)) for k in range(7))
    z = F(172292,100000)
    assert sum(x**k / factorial(k) for k in range(9)) > z
    assert (1 + 2/hi)*(F(3,4)-1/(4*(z-1))) > F(14341,10000)
    assert 2/lo - 1 < F(1549,1000)
    # N=x^16 gives exact rational powers at d=1/4,1/2,3/4,1.
    for x, y in ((1, 1), (1, 2), (2, 3), (2, 7)):
        for d in range(1, 5):
            # Counts and fourth-power probabilities in each block.
            n, m = x**16, y**16
            for k in (1, 2, 4, 13):
                moments = []
                for shift in (-d, 0, d):
                    total = 0
                    for j in range(k + 1):
                        multiplicity = comb(k, j) * n**(k-j) * m**j
                        weight = F(1, x**(k-j) * y**j)
                        total += multiplicity * weight**(16+shift)
                    moments.append(total)
                left, center, right = moments
                assert center == 2**k
                ratio = left * right / center**2
                assert ratio == ((2+F(y, x)**d+F(x, y)**d)/4)**k
                assert (ratio == 1) == (x == y)
    # Tensor tail: each coordinate beyond the ceiling, even with ties.
    for weights in ((F(1,2), F(1,4), F(1,4)), (F(1,3),)*3,
                    (F(12,20), F(7,20), F(1,20))):
        for k in range(1,7):
            ordered = sorted((product_weight(t) for t in product(weights, repeat=k)),reverse=True)
            assert sum(ordered) == 1
            for r in (1,2):
                assert sum(ordered[:r**k]) >= sum(weights[:r])**k
                assert sum(ordered[r**k:]) >= sum(weights[r:])**k
    print("Rational threshold, two-block moments, flat control and product tails passed")

def product_weight(items):
    value = F(1)
    for x in items:
        value *= x
    return value

if __name__ == "__main__":
    check()
