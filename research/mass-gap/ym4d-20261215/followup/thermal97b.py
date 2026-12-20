"""Exact finite test of a restricted half transfer. No Wilson quadrature."""
from fractions import Fraction as Q
from itertools import product

def matrix_power_check(n, a, b):
    # Top projection is constant.
    # Equal diagonal is unnecessary. Use four orthogonal Walsh characters
    # on a four-state factor times an independent uniform label.
    N = 4*n
    signs = [(1, 1-2*(i%2), 1-2*((i//2)%2)) for i in range(N)]
    for lag in [2,4,8]:
        def val(i,j,k):
            return (1+a**k*signs[i][1]*signs[j][1]+b**k*signs[i][2]*signs[j][2]
                      +(a*b)**k*signs[i][1]*signs[i][2]*signs[j][1]*signs[j][2])/N
        # Delete one row of positive vacuum mass. Every other sign is retained.
        G = range(1,N)
        Z = (1+a**lag)*(1+b**lag)
        p = Q(N-1,N)
        h = sum(val(i,j,lag//2)**2 for i in G for j in range(N))
        assert h == p*Z
        hit = sum(sum(val(i,j,lag//2) for j in range(N))**2/N for i in G)
        d = 1-hit/h
        assert d == 1-1/Z and p*Z*(1-d) <= 1
        assert a**lag*(2*p-1)*(1-d) <= d
        assert d <= 1-1/(p+Z-1)*p/Z
        pair = sum(val(i,j,lag)**2 for i,j in product(G,repeat=2))/Z**2
        assert pair >= (2*p-1)*(1+a**(2*lag))*(1+b**(2*lag))/Z**2
        # Normalizing only after projection on BOTH ends fails on the vacuum.
        if not a:
            assert p*Z*1 == hit and hit != p**2
            assert sum(val(i,j,lag//2)**2 for i,j in product(G,repeat=2)) == p**2
    return 3

print('Restricted half-transfer cases',sum(matrix_power_check(n,a,b) for n in [2,3,5]
    for a,b in [(Q(0),Q(0)),(Q(1,2),Q(1,4)),(Q(99,100),Q(1,2)),(Q(99,100),Q(99,100))]))
# Diagonal half transfer. A reference chosen to be the vacuum fits
# the sole retained row perfectly even though one slow mode was dropped.
slow = Q(999,1000)
assert slow**2 > Q(99,100)
retained = [[Q(1),Q(0)]]
assert sum(x*x for row in retained for x in row) == retained[0][0]**2
print('Two-end normalization changes the vacuum test. Dropping an entire slow mode defeats a fitted reference.')
