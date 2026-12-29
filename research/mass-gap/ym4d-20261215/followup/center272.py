"""Exact checks for the labels and mixed window in ZC272."""
from fractions import Fraction as F
from itertools import product

for s in (8, 12, 16, 32):
    z = [(-1)**i for i in range(s)]
    u = [(-1)**(i//2) for i in range(s)]
    w = [x*y for x, y in zip(u, z)]
    assert u[1:]+u[:1] == w
    assert w[1:]+w[:1] == [-x for x in u]
    for row, sign in ((u, 1), (w, -1)):
        faces = [row[i]*row[(i+1) % s] for i in range(s)]
        assert sum(faces) == 0 and faces == [sign*x for x in z]
        assert sum(1-x for x in faces) == s
    for x, y, gx, gy in product((-1, 1), repeat=4):
        for a in z:
            assert (a*x)*gx*(a*y)*gy == x*gx*y*gy
            assert (a*x)*gx*y*gy == a*x*gx*y*gy
    # One application at a single time instead need not preserve a face.
    assert any(x != 1 for x in z)

# The fourth noisy product with distinct independent noises.
for signs in product((-1, 1), repeat=4):
    def read(noise):
        r = F(1)
        for x, n in zip(signs, noise):
            r *= x+F(n, 2)
        return r
    assert sum(read(n) for n in product((-1, 1), repeat=4))/16 == read([0]*4)
assert (read([-1]*4)+read([1]*4))/2 != read([0]*4)
assert 3-4*F(7, 5) < 0 and 3-4*F(3, 4) == 0 < 3-4*F(1, 2)
print("ZC272 center, temporal faces, independent products and scale checks passed")
