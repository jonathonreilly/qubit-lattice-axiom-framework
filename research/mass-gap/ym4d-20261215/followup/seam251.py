"""SC251 finite algebra checks. No Wilson sampling or continuum test."""
from fractions import Fraction as F
from itertools import product

for x, z, y, w in product(range(-2, 3), repeat=4):
    c = (x-y)**2+(z-w)**2
    e = (x-w)**2+(z-y)**2
    j = (x-z)**2+(y-w)**2
    for t in (F(0), F(1, 7), F(1, 2), F(9, 10), F(1)):
        m = (1-t)*c+t*e
        assert m >= t*(1-t)*j
        assert m-2*t*(1-t)*(x-z)**2 == (
            (y-(1-t)*x-t*z)**2+(w-(1-t)*z-t*x)**2)

# Direct joined-circle enumeration with a symmetric edge label vs oriented.
def joined(a, n, mark):
    z = u = v = 0
    for path in product(range(len(a)), repeat=2*n):
        weight = 1
        for i in range(2*n):
            weight *= a[path[i-1]][path[i]]
        b = mark(path[-1], path[0])
        d = mark(path[n-1], path[n])
        z += weight
        u += b*weight
        v += b*d*weight
    return v*z-u*u

for a in ([[5, 2], [2, 3]], [[5, 2, 1], [2, 7, 1], [1, 1, 3]]):
    for n in (2, 3, 4):
        for lo, hi in product(range(len(a)), repeat=2):
            assert joined(a, n, lambda x, y: sorted((x, y)) == [lo, hi]) >= 0
assert joined([[5, 2], [2, 3]], 3, lambda x, y: (x, y) == (0, 1)) < 0

left = ((9, 16), (25, 0))
right = ((16, 9), (0, 25))
raw = 3*4+4*3
coarse = sum(sum(row) for row in left)
assert list(map(sum, left)) == list(map(sum, right)) and coarse > raw

for side in (3, 8, 16):
    count = 0
    for dimension in (2, 3):
        transverse = side**(dimension-1)
        count += transverse-1+(dimension-1)*(side-1)*transverse
        assert count == (dimension-1)*(side**dimension-1)
    assert 3*side**3-count == side**3+2
print("SC251 square, opposite-mark, conditioning and spatial-count checks passed")
