#!/usr/bin/env python3
"""MS216 diagnostics. Rational kernel calculations, floating square roots."""
from fractions import Fraction as Q
from itertools import product
from math import isclose, sqrt


def check_compression():
    # Uniform four-point torus model. Sign flip is the spatial symmetry.
    # Keep sign and integrate out the independent internal label.
    signs = (-1, 1)
    delta = Q(1, 500)
    for lam in (Q(2, 5), Q(2, 3)):
        for t in (1, 2, 4, 8):
            def k(x, u, y, v, power):
                # Vacuum and one normalized odd eigenfunction.
                return 1+lam**power*x*y*(1+delta*u)*(1+delta*v)/(1+delta**2)

            ratio = max(k(x, u, y, v, 1)/k(x, -u, y, v, 1)
                        for x, u, y, v in product(signs, repeat=4))
            budget = 6*(ratio-1)**2
            assert budget < Q(1, 8)
            # The leakage on the top odd eigenfunction is exact.
            leak = delta**2/(1+delta**2)
            assert lam**2*leak <= budget
            means, rms = [], []
            for y in (1, -1):
                ks = [k(1, u, y, v, t) for u, v in product(signs, repeat=2)]
                assert min(ks) > 0
                assert max(k(1, u, y, v, t)/k(1, -u, y, v, t)
                           for u, v in product(signs, repeat=2)) <= ratio
                mean = sum(ks)/4
                square = sum(x*x for x in ks)/4
                assert (1-2*budget)*square <= mean**2 <= square
                means.append(mean)
                rms.append(sqrt(square))
            # Ordinary two-character matrices have rows (a,b),(b,a).
            odd = lambda z: abs(z[0]-z[1])/(z[0]+z[1])
            x_m, x_a = odd(means), odd(rms)
            assert x_m == lam**t*(1-leak)
            assert (1-budget/lam**2)*lam**t <= x_m <= lam**t/(1-budget)
            assert abs(x_m-x_a) <= 8*budget
            # A common tiny thermal scale must not enter either ratio.
            for scale in (1e-12, 1e-80):
                assert isclose(odd([scale*v for v in rms]), x_a, rel_tol=1e-11)


def check_patch():
    # In units of 2*pi take W centered at (1,1,1), radius 1/4.
    for L in (16, 32, 64):
        count = sum(16*(i*i+j*j+k*k) < L*L for i, j, k in
                    product(range(-L//4, L//4+1), repeat=3))
        assert L**3 < 100*count and count < L**3
        for m in (4, 16, 1024):
            fraction = Q(count, (m*L)**3)
            assert Q(1, 100*m**3) < fraction < Q(1, m**3)
    # Sharp square-root threshold and an invisible stationary sign.
    a, mass = Q(3), Q(4)
    b = Q(5)
    assert b*b-a*a == mass*mass
    for L in (8, 32, 128):
        eigenvalue = Q(2, 3)
        hidden = 1-Q(1, L**2)
        assert max(eigenvalue, eigenvalue*hidden) == eigenvalue
        assert hidden > eigenvalue


if __name__ == "__main__":
    check_compression()
    check_patch()
    print("MS216 finite controls passed (bin leakage, RMS, sectors, patch counts)")
# A diagonal toy compression with disjoint principal planes and positive overlaps.
from fractions import Fraction as RF
vals=[RF(1), RF(97,100), RF(3,4), RF(1,2)]
loss=[RF(1,20), RF(1,12), RF(1,6), RF(1,4)]
vtest=max(z*y*y for y,z in zip(vals,loss))
assert vtest<=RF(1,8)
for ttest in (2,3,11,101):
    spec=sorted(((1-z)*y**ttest for y,z in zip(vals,loss)),reverse=True)
    spec=[z/spec[0] for z in spec]
    assert all((1-4*vtest)*y**ttest<=z<=y**ttest/(1-vtest) for y,z in zip(vals,spec))
    assert (1-4*vtest)**4*sum(y**(4*ttest) for y in vals[1:])<=sum(z**4 for z in spec[1:])
print("MS216 complete low sector compression passed")
