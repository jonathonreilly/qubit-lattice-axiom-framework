"""Exact controls for tube308.md. Run with python3 tube308.py."""
from fractions import Fraction as F
from itertools import product

# A symmetric toy kernel on three transverse sites.
# Its row sums differ, while one probability balances all the drives.
K = [[5, 2, 1], [2, 6, 2], [1, 2, 5]]
alpha = [F(2,5), F(1,5), F(2,5)]
def pairing(v, a):
    return sum((K[v][z]-K[0][z])*a[z] for z in range(3))
assert all(pairing(v, alpha)==0 for v in range(3))
assert pairing(1, [F(1,3)]*3) != 0

# A drive on rail 1 and transverse paths changing along a finite window.
# Check the sign of the omitted left tail, and a bad independent midpoint.
def field(v, k):
    return (K[1][v]-K[0][v])*{1:2, -2:3}.get(k, 0)
def path(v, k):
    return (v*v+3*v)*{0:1, 1:1, -1:-2, 3:2}.get(k, 0)
def coeff(v, k):
    return field(v,k)-field(0,k)+path(v,k)-path(v,k+1)
def profile(k, a):
    return field(0,k)+sum(a[v]*coeff(v,k) for v in range(3))
assert sum(profile(k, alpha) for k in range(-5,6))==0
assert sum(profile(k, [F(1,2),F(1,2),0]) for k in range(-5,6))!=0
chi = -sum(profile(k, alpha) for k in range(-5,0))
assert chi != 0
for b in range(6):
    assert chi-sum(profile(k,alpha) for k in range(b)) == sum(
        profile(k,alpha) for k in range(b,6))

# A positive nearest-neighbor law on four private bits. Center each
# chosen field by the full single-link conditional law (discrete IBP).
states=list(product((-1,1), repeat=4))
def mass(x):
    z=1
    for a,b in zip(x,x[1:]):
        z *= 3+a*b
    return z
def score(x,i):
    y=list(x)
    y[i]*=-1
    return (2+sum(x[:i]))*x[i]*F(2*mass(y),mass(x)+mass(y))
def cross(i,j):
    return sum(mass(x)*score(x,i)*score(x,j) for x in states)
assert all(cross(i,j)==0 for i in range(4) for j in range(i+2,4))
assert cross(0,1)!=0

# Rare parity survives every proper read. Its final prediction has
# squared norm retention^2, not weighted by the rare stationary mass.
for p in [F(1,2), F(1,10**8)]:
    for h in [F(1,2), F(999,1000), F(1)]:
        def parity(x):
            return x[0]*x[1]*x[2]*x[3]==1
        def mu(x):
            return (p if parity(x) else 1-p)/8
        def mean(x):
            return h*(int(parity(x))-p)
        assert all(sum(mu(x)*mean(x) for x in states if x[:3]==t)==0
                   for t in product((-1,1), repeat=3))
        assert sum(mu(x)*mean(x)**2 for x in states)/(p*(1-p))==h**2
assert F(6,7)-F(5,42)==1-F(11,42)==F(31,42)
print("balanced all rails, detected two false balances and neighbor dependence, retained rare parity")
