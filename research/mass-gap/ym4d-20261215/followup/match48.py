"""Finite exact controls for MP48. Python 3, standard library only."""
from fractions import Fraction as Q
from itertools import product

# Range, not just one offset. Every difference is affine on the rectangle.
corners = list(product([Q(1, 32), Q(1, 28)], [Q(1, 128), Q(1, 112)]))
cells = list(product([-1, 1], [-1, 1], [0, 1], [0, 1]))
def center(c, h, l):
    x, t, y, z = c
    return Q(x, 8) + Q(t, 16) + y*h + z*l

gap = 1
for i, c in enumerate(cells):
    for d in cells[:i]:
        offsets = [center(c, h, l) - center(d, h, l) for h, l in corners]
        assert min(offsets) * max(offsets) > 0 and max(map(abs, offsets)) < Q(1, 2)
        gap = min(gap, *map(abs, offsets))
assert gap == Q(1, 128)
assert len({center(c, 0, 0) for c in cells}) == 4
assert gap/2 - Q(8, 2**17) > Q(3, 2**12)
print("Projected minimum gap fraction", gap, "unshifted distinct centers", 4)

for s in [16, 26, 128]:
    for n in range(s, 21*s, 2):
        q = 1 << ((2*n//s).bit_length()-1)
        d = n-q*s//2
        assert q*Q(s, 2*n)+Q(d, n) == 1
        assert q**3 * Q(1, 2)**3 * Q(8, q**3) == 1
        assert n < q*s
print("Three packing exponents, including positive remainders, agree")

# Finite roots with exact integer powers, repeated phases after taking a step.
roots = [1, -1, 1j, -1j, -1]
coefficients = [1, 7, -3, 4, -2]
def value(h):
    return sum(a*(z**(h % 4)) for a, z in zip(coefficients, roots))

for step in [1, 2, 4, 7]:
    poly = [1]
    for z in roots:
        poly = [a - z**(step % 4)*b for a, b in zip([0]+poly, poly+[0])]
    assert abs(poly[0]) == 1
    window = [value(r*step) for r in range(27, 27+len(roots))]
    for r in reversed(range(27)):
        back = -sum(a*b for a,b in zip(poly[1:], window))/poly[0]
        assert back == value(r*step)
        window = [back] + window[:-1]
print("Backward recurrence recovered", int(window[0].real), "including aliases")

p = Q(8, 7)
assert p*(1-Q(1, 4)/2) == 1
assert 1+8*(2-p*2) < 0
assert 2*8 == 16
print("Rare diagonal contribution exponent", 1+8*(2-2*p), "versus", 1, "for the squared density")
