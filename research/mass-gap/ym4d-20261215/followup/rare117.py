"""Exact scalar and two-point checks for RG117. No continuum test."""
from fractions import Fraction as F

for q in [F(1, 4), F(1, 2), F(9, 10)]:
    mu2 = 1/q + q - 2
    theta = F(1, 23)
    lam = theta*q/(1-q*q)
    for r in [q, q/2, q/8]:
        D2 = (1-q*q)*r*r / (q*q*(1-r*r))
        assert 0 < D2 <= 1
        if q == r:
            assert D2 == 1
        amp = mu2/(1/r-r)
        assert (1/r+r-2*r)*amp == mu2
        for k in range(1, 7):
            assert lam*(1-q)**2*D2*r**(k-1) == theta*amp*r**k
            if r < q:
                assert lam*(1-q)**2*r**(k-1) != theta*amp*r**k
        for L in (4, 6, 12):
            K = [amp*(r**k+r**(L-k))/(1-r**L) for k in range(L)]
            for k in range(L):
                assert (r+1/r)*K[k]-K[(k-1)%L]-K[(k+1)%L] == mu2*(k==0)
            if r == q:
                assert sum(K) == 1
            # Opposite sides of a half-integer cut.
            for i in range(L//2):
                for j in range(L//2):
                    assert K[2*i+1]*K[2*j+1] >= K[i+j+1]**2
print("RG117 displacements, missing factors, winding and reflection minors pass")
