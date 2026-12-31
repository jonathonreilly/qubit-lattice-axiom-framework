"""Exact controls for GP309. No statistical samples or Wilson estimates."""
from fractions import Fraction as Q
from itertools import product

# Logarithmic coefficients on (M,V), including a sign and factor failure.
def expo(c):
    return (c, -c*c)

def mix(a, f, g):
    return tuple(a*x + (1-a)*y for x, y in zip(f, g))

J = (-Q(1,2), -Q(1,2))
tilt = (0, -Q(3,8))
assert mix(Q(1,2), J, expo(Q(1,2))) == tilt
assert mix(Q(2,3), expo(-Q(3,4)), tilt) == J
assert mix(Q(2,3), expo(Q(3,4)), tilt) != J
assert mix(Q(1,2), J, (Q(1,2),-Q(1,8))) != tilt
# At fixed V, M is centered normal with variance 2V for a constant drift.
assert J[1]+J[0]**2 == -Q(1,4)
assert 2*tilt[1] <= -Q(1,4) <= tilt[1]/3

# Exact rank-two kernel with nonuniform Perron weights. Compute affinities
# via direct products and squaring bounds when a root is irrational.
def check(a, b, rho):
    # Orthogonal unit columns (a,b) and (b,-a).
    assert a*a+b*b == 1
    K = [[a*a+rho*b*b, a*b*(1-rho)], [a*b*(1-rho), b*b+rho*a*a]]
    z = 1+rho*rho
    weights = [sum(v*v for v in row)/z for row in K]
    assert sum(weights) == 1
    assert all(w*z >= v*v for w,v in zip(weights,(a,b)))
    # sqrt(z)*Aff = diagonal + cross, cross nonnegative.
    diag = sum(K[i][i]*weights[i] for i in (0,1))
    cross_sq = 4*K[0][1]**2*weights[0]*weights[1]
    assert 1 >= diag and (1-diag)**2 >= cross_sq
    assert diag >= 1/z or cross_sq >= (1/z-diag)**2
    affinity = sum(K[i][j]*K[k][l]*K[i][l]*K[k][j]
                   for i,j,k,l in product((0,1), repeat=4))/z**2
    assert affinity == (1+rho**4)/z**2
    assert 1/z**2 <= affinity <= 1/z

for rho in (Q(0),Q(1,2**196),Q(3,7),1-Q(1,2**128),Q(1)):
    check(Q(3,5),Q(4,5),rho)
    check(Q(5,13),Q(12,13),rho)
# A true scalar sign pair has the same before-last law in both parities.
for n in range(2,8):
    labels = list(product((0,1), repeat=n))
    parity = lambda bits: sum(bits)%2
    for k in range(n):
        assert all(sum(parity(prefix+tail) for tail in product((0,1), repeat=n-k))
                   == 2**(n-k-1) for prefix in product((0,1), repeat=k))
    assert all(parity(x[:-1]+(0,)) != parity(x[:-1]+(1,)) for x in labels)
# The Laplace cost can stay bounded for an unbounded mean.
p = Q(1,4)
assert all(p+(1-p)*Q(1,2)**j >= p for j in (1,100,10000))
assert (1-p)*10000 > 1000
# Central signs model transitivity on a rooted forest, but not a cycle.
tree = [(0,1), (1,2), (1,3), (4,5)]
for edges, predicted in ((tree, 2**4), (tree+[(2,0)],2**4)):
    orbits = {tuple(g[i]*g[j] for i,j in edges) for g in product((-1,1), repeat=6)}
    assert len(orbits) == predicted
    assert (len(orbits) == 2**len(edges)) == (edges == tree)
for radius in (Q(0), Q(3,4), Q(7,4), Q(2)):
    face = (4-radius**2)/2
    assert 0 <= 2-radius <= face
print("GP309 exact controls passed")

# GP309 (10). Log density, nearest unit point and Gaussian moment constants.
from fractions import Fraction as Q
from math import factorial

for side in range(4,30):
    n = side**3
    assert 3*n-(n-1)==2*n+1
half_dlog = Q(6+6,2)
assert half_dlog == 6 and 2*half_dlog == 12
assert 2*12**2==288
# Check the coefficient comparison for cosh and the chi-square moment
# series in four dimensions with the two-coordinate perturbation.
for k in range(16):
    gaussian_coeff = Q(2**k * factorial(k+1), factorial(2*k))
    assert gaussian_coeff <= Q(2**k, factorial(k))
    if k == 1:
        assert gaussian_coeff > Q(1, factorial(k))
# Exact multiplicative affinity comparison via AM-GM on unequal densities.
for a,b in ((Q(1,5),Q(1,7)),(Q(5,9),Q(91,18)),(Q(1),Q(1))):
    for r in (Q(1,2),Q(1),Q(13,4),a/b):
        assert (a*a/r+b*b*r)/2-a*b == (a-b*r)**2/(2*r)
# An observation very near zero and opposed to the true direction
# requires the factor two in nearest-point rounding.
assert 2 > Q(101,100) and 2 <= 2*Q(101,100)
print("GP309 finite-precision controls passed")

# Two independent draws and two copies of a common draw differ.
m, p = Q(1,4), Q(1,3)
avg = p+(1-p)*m
assert avg**2 < p+(1-p)*m**2
for n in (1,2,3,41):
    assert sum((Q(i,n)-Q(i-1,n))**2 for i in range(1,n+1)) == Q(1,n)
assert Q(9,10)**2+Q(1,10)**2 == Q(41,50)
print("GP309 joint coupling controls passed")
