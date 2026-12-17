"""Exact algebraic controls for the localized Gaussian lower measure."""
from fractions import Fraction as Q
from math import comb, factorial as fac, exp

# Uniform area divided by pi. Coordinate symmetry and sum of squares.
sphere_diag = Q(4, 3)
assert Q(3, 8) * sphere_diag == Q(1, 2)
radial = (2 * sphere_diag) / (2 * 8)
assert radial == Q(1, 6)  # times 1 / pi^2
# Opposite linear potentials add in the curl.
assert 2 * Q(3, 8) * sphere_diag == 1
print("curl at zero", 1, "radial times pi^2", radial)

# Sum the two Wick pairings directly on a discrete frequency test.
x, y = (1, 3, -2, 1), (4, -2, 1, 2)
dot = lambda a, b: sum(u*v for u, v in zip(a, b))
prod = [[Q(u*v + x[j]*y[i], 2) for j, v in enumerate(y)]
        for i, u in enumerate(x)]
sym = sum(z*z for row in prod for z in row)
wick = 3*(dot(x,x)*dot(y,y)+dot(x,y)**2)
assert wick == 6*sym and wick != 3*dot(x,x)*dot(y,y)
simplex = sum(Q((-1)**i*comb(3,i),4+i) for i in range(4))
assert simplex == Q(fac(3)**2, fac(7)) == Q(1,140)
print("Wick / sym", wick/sym, "simplex", simplex)
for d in [Q(1, 2**j) for j in range(2, 14)]:
    band = ((2*d)**8 - d**8) / 8
    assert band / d**8 == Q(255,8)
print("integral on (d,2d) / d^8", band/d**8)

# A very late return can come from a single vanishing-overlap level.
for L in (100, 1000, 10000):
    wait = L
    a, b = L**-7*exp(-wait/L), exp(-wait)
    ratio = (a*exp(-1/L) + b*exp(-1))/(a+b)
    assert ratio >= 1-2/L
    assert not (1/32<1/L<1/16 or 1/32<1<1/16)
    print("L", L, "ratio", round(ratio, 6), "fixed shell mass", 0)
