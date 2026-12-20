"""GM119 finite algebra controls. Python 3. No Wilson samples."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import cos, pi

# On (Z/4)^4 compute the (12)-component of d d* / Laplacian directly.
# The missing constant mode must be accounted for in the finite check.
diag = Q()
norm2 = Q()
for k in product(range(4), repeat=4):
    c = [1j**i-1 for i in k]
    d = int(sum((v*v.conjugate()).real for v in c))
    if not d:
        continue
    w = [-c[1].conjugate(), c[0].conjugate(), 0, 0]
    image = [c[i]*w[j]-c[j]*w[i] for i, j in combinations(range(4), 2)]
    diag += Q(int(image[0].real), d)
    norm2 += Q(int(sum((v*v.conjugate()).real for v in image)), d*d)
assert norm2 == diag == Q(4**4-1, 2)
assert diag/4**4 != Q(1, 2)

# Build the four distinct incident three-cubes and list their faces.
def step(x, i, a):
    return tuple(t + (a if j == i else 0) for j, t in enumerate(x))
zero = (0,)*4
target = (zero, (0, 1))
others = set()
for k, offset in product((2, 3), (-1, 0)):
    base = step(zero, k, offset)
    axes = (0, 1, k)
    faces = {(step(base, a, e), tuple(j for j in axes if j != a))
             for a, e in product(axes, (0, 1))}
    faces.remove(target)
    assert len(faces) == 5 and others.isdisjoint(faces)
    others.update(faces)
assert len(others) == 20
lo, hi = 1 + 20*(1-cos(pi/10)), 1+pi*pi/8
old = 1+20*(1-cos(pi/8))
assert 1 < lo < hi < old
assert 11/(3*pi*pi) < 4/old < 1.79 < 4/hi < 4/lo
# Using the quadratic cost on the central face loses the displayed bound.
assert 4/(pi*pi/4) < 1.79

# The heat probes must use separated copies. A shared rectangle can instead
# make a nonzero second moment even under independent Haar.
for r in (2, 9, 32):
    edges = {(i, 0, 0) for i in range(0, r, 2)}
    assert len(edges) >= r/2
    for i in range(-1, r+1):
        for j in (-1, 0, 1):
            face = {(i, j, 0), (i, j+1, 0), (i, j, 1), (i+1, j, 1)}
            assert len(edges & face) <= 1
    assert len({(0, 0, 0), (0, 1, 0)} & {(0, 0, 0), (0, 1, 0), (0, 0, 1), (1, 0, 1)}) == 2
print("GM119 projection, zero mode, cube incidence, cost and ribbon controls pass")
print(f"energy bounds {lo:.9f} {hi:.9f}, gate coefficient bounds {4/hi:.9f} {4/lo:.9f}")
