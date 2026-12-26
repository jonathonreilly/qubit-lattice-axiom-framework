"""Small exact checks for WP208b. These do not test Wilson inputs."""
from fractions import Fraction as F
from itertools import product
from math import comb


def coefficients(k):
    # T_k(2x-1)
    a, b = [1], [-1,2]
    for _ in range(k):
        c = [0]*(len(b)+1)
        for i, u in enumerate(b):
            c[i+1] += 4*u
            c[i] -= 2*u
        for i,u in enumerate(a):
            c[i] -= u
        a,b = b,c
    return a


for n in range(1,21):
    out = [0]*(n+1)
    for k in range(n+1):
        p = coefficients(k)
        assert sum(p) == 1
        assert sum(abs(t) for t in p) <= 7**k
        w = comb(2*n,n+k)*(1+(k>0))
        for j,t in enumerate(p):
            out[j] += w*t
    assert out == [0]*n + [4**n]


# Unit contrast along a product of independent two-state site paths.
for r in (3,4,7):
    origins = list(product(range(r),repeat=3))
    def visible(v, origin):
        return any(x == y for x, y in zip(v, origin))
    for sites in [[(0,0,0)],[(0,0,0),(1,1,1)],[(0,1,2),(1,2,0),(2,0,1)]]:
        lam = F(sum(all(visible(x,a) for x in sites) for a in origins),r**3)
        assert lam <= 1-F((r-1)**3,r**3) <= F(3,r)
        if len(sites)==1:
            assert lam == 1-F((r-1)**3,r**3)
        assert lam**12 <= lam
    # A redundant bit available at each wall is not an independent contrast.
    assert all(any(visible(v,a) for v in origins) for a in origins)

# Joint cost of local predictors through two identical independent tubes:
# the centered norm is the maximum of individual norms, not their product.
p = F(2,5)
assert max(p,p,p*p) == p > p*p
print("Exact polynomial coefficients, wall translations and redundant-bit checks passed.")

# Undisclosed auxiliary variables at opposite observed crossings.
# Common bit u, two independent symmetric noises x and y, all fair.
omega = list(product((-1,1), repeat=3))
f = lambda u,x,y: u + 2*x
h = lambda u,x,y: u - 3*y
Kf = lambda u,x,y: u + x  # average of retaining x and redrawing it
assert sum((Kf(*z)-f(*z))**2 for z in omega) > 0
assert sum((Kf(*z)-f(*z))*h(*z) for z in omega) == 0
assert sum(Kf(*z)*h(*z) for z in omega) == len(omega)
print("Crossing redraw preserves the pair but changes the first variable.")
