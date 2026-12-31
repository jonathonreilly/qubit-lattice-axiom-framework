"""Exact finite challenges to last308.md. These do not test Wilson asymptotics."""
from fractions import Fraction as F
from itertools import product


def series(x, spherical, n=72):
    """Rational enclosure of Phi(sqrt(x)) or exp(x) at x>=0."""
    assert x >= 0
    value = term = F(1)
    for j in range(1, n+1):
        term *= F(x, 4*j*(j+1) if spherical else j)
        value += term
    r = F(x, 4*(n+1)*(n+2) if spherical else n+1)
    assert r < 1
    return value, value+term*r/(1-r)


def pi_interval():
    # Machin identity by rational tangent addition.
    def arc(q):
        z = sum(F((-1)**i, (2*i+1)*q**(2*i+1)) for i in range(9))
        return z-F(1, 19*q**19), z
    a, b = arc(5)
    c, d = arc(239)
    return 16*a-4*d, 16*b-4*c


pl, pu = pi_interval()
cl, cu = 11/(3*pu**2), 11/(3*pl**2)
assert 2*cu < 1
assert cl*(4-10*cu) > F(1,10)
assert 12*cl > 4  # even perfect staples cannot certify six by (2)
# One explicit threshold for five and a pool m^(1/10).
d = F(373,100)
assert 10*cu < d and cl*(4-d) > F(1,10)

# Opposite temporal staples at S=0 realize the unrestricted cross ratio.
for beta in (1, 2, 4):
    lo, hi = series(4*beta**2, True)
    assert lo**2 > hi  # wrongly dropping the square fails
    # At S=4 choose half-sums length 1/4 opposite S and matching
    # perpendicular half-differences of length sqrt(15)/4.
    # Both direct vectors have length 4; both swapped vectors 7/2.
    # At large beta the log cross ratio approaches beta up to O(1).
    x, y = series(16*beta**2, True)
    z, w = series(F(49,4)*beta**2, True)
    assert (y/z)**2 < series(beta, False)[0]
    if beta == 4:
        assert (x/w)**2 > series(F(3,4)*beta, False)[1]
# The geometric inequality for every pair of lengths in a rational grid.
for r in (F(2), F(5,2), F(3), F(4)):
    for u in set([F(i,20) for i in range(21)]+[1/r]):
        lhs_sq = r*r-4*r*u+4
        rhs = r-2*u+2/r
        assert rhs >= 0 and lhs_sq <= rhs**2
        assert (lhs_sq == rhs**2) == (u == 1/r)

# Two iid binary records given a fair hidden sign.
# The conditional copy operator is AA*, so the loss uses squared norm.
for keep in (F(1,4), F(1,2), F(9,10)):
    signs = (-1, 1)
    def A(x, y):
        return (1+keep*x*y)/2
    def C(y, z):
        return sum(A(x,y)*A(x,z) for x in signs)
    D = C(1,1)/C(1,-1)
    loss = sum(A(x,y)*(x-keep*y)**2/2 for x,y in product(signs,repeat=2))
    assert (1+D)*loss/2 == 1
    assert (1+D)*loss/4 < 1

# Rank-one deletion on four distinct binary temporal bonds.
# Test PSD before multiplying the halves.
def kernel(x,y):
    v = F(1)
    for u,w in zip(x,y):
        v *= F(1) if u==w else F(1,5)
    return v

grid = list(product((-1,1), repeat=4))
c4 = sum(kernel(grid[0],y) for y in grid)/len(grid)
assert c4 == F(3,5)**4
for mask in range(len(grid)):
    def sign(x):
        return (-1)**sum(bit<0 and (mask>>i)&1 for i,bit in enumerate(x))
    test = sum(sign(x)*sign(y)*(kernel(x,y)-c4)
               for x,y in product(grid,repeat=2))
    assert test >= 0
    if not mask:
        assert sum(kernel(x,y)-F(3,5)**3
                   for x,y in product(grid,repeat=2)) < 0

print("Spherical integral, geometry, conditional copies, deletion and tuning passed")
print("Five-edge pool exponent between",float(cl*(4-10*cu)),float(cu*(4-10*cl)))
