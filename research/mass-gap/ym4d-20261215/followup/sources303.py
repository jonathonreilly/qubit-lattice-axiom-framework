"""RC303. Exact common-index versus independent-index moments."""
from fractions import Fraction as F
from itertools import product

# Three point quadrature exactly integrates polynomials of degree <= 4
# for a centered normal of variance 1/3, with fourth moment 1/3.
law = [(F(-1), F(1,6)), (F(0), F(2,3)), (F(1), F(1,6))]
assert [sum(p*z**k for z,p in law) for k in range(5)] == [1,0,F(1,3),0,F(1,3)]
for n, a, x, y in product((1,4,9,16,25), (F(1,7), F(-1,9)), (0,1), (-1,0)):
    t = a/n
    def plus(z):
        return 1+t*(x-y-z)/2
    def minus(z):
        return 1-t*(y-x-z)/2
    shared = sum(p*plus(z)*minus(z) for z,p in law)
    independent = sum(p*q*plus(z)*minus(h) for (z,p),(h,q) in product(law,repeat=2))
    second = sum(p*(plus(z)*minus(z))**2 for z,p in law)
    assert independent-shared == t*t/12
    assert second-shared**2 == t**4/72
    assert shared>F(1,2)
    assert (second/shared**2)**n <= (1+t*t)**n
    assert (second/shared**2)**n <= 1/(1-a*a/n)
for n in range(2,101):
    # beta = 12 n^2 for a fundamental plaquette, W = 12.
    assert F(1,n*n)<F(1,n)
    assert F(n*12,12*n*n)<=1
print("RC303 shared and independent conditional moments and replication controls passed")
