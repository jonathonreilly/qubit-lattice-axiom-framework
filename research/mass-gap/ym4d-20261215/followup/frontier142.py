"""Finite checks of the Wilson first-crossing estimates. No fitted spectrum."""
from fractions import Fraction as F
from math import expm1, log, log1p, isclose
from itertools import product

# Exact series certificates for the exponent margins and log differences.
def log_integer_lower(n, terms=25):
    # log(2) by its atanh expansion, then powers of two.
    assert n >= 1 and n & (n-1) == 0
    return 2*(n.bit_length()-1)*sum(F(1, (2*i+1)*3**(2*i+1))
                                    for i in range(terms))


K = F(314, 100)
for n, margin in [(128, 1), (256, 2)]:
    assert log_integer_lower(n) - K*F(65,64) > margin
for j, extra in product([64, 65, 128, 4096], [1, 2, 17, 300]):
    t = j+extra
    exact = sum(F(1,s*s) for s in range(j,t))
    assert exact <= F(j+1,j)*(F(1,j)-F(1,t))
    assert exact > F(1,j)-F(1,t)  # the endpoint factor cannot be dropped

for power in (1, 3, 6, 10):
    d = F(1,10**power)/256
    # log(1+x) >= x/(1+x) by integrating its decreasing derivative.
    assert d/(2*(1+d)) >= d/4
    assert d/(1+2*d) >= d/2
    assert 2*d+d*d < 3*d
    assert d/(4+72*d) > d/29

# Exact finite spin-line calculation against the two eigenvalues.
def cycle(a, k):
    result = F(0)
    for spins in product([-1,1], repeat=k):
        p = F(1)
        for x,y in zip(spins, spins[1:]+spins[:1]):
            p *= (1+x*y*a)/2
        result += p
    return result


for a in (F(1,3),F(4,5)):
    for j in (2,3,4):
        torus = cycle(a,j)**((2*j)**3)*cycle(a,2*j)**(3*j*(2*j)**2)
        doubled = cycle(a,2*j)**(4*(2*j)**3)
        ratio = torus*torus/doubled
        assert ratio == ((1+a**j)**2/(1+a**(2*j)))**((2*j)**3)
        assert ratio > 1

for d in (1e-4,1e-10):
    for j in (8,64,1024,16384):
        n = (2*j)**3
        power = expm1(log1p(d)/n)
        assert isclose(expm1(n*log1p(power)), d, rel_tol=1e-13)
        assert d/(1+d) <= n*power <= d*(1+1e-14)
        ratio = expm1(n*(2*log1p(power)-log1p(power*power)))
        assert 1.99*d < ratio < 3*d
        assert expm1(n*log1p(power**2)) < 2*d*d/n
        assert power < d  # the one-heavy-level control would have power d
print("First-crossing margins, finite spin circles and disappearing late return reproduced.")
