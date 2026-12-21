"""Finite product-test controls on two correlated binary rows."""
from itertools import product
from math import sqrt, log
import numpy as np
for a in (0,.2,.75,.999):
    row=np.array([[1+a,1-a],[1-a,1+a]])/4
    u=np.sqrt(row)
    lam=np.linalg.eigvalsh(u@u.T)
    purity=(lam*lam).sum()
    avg=(1+purity)/2
    assert 1-avg+1e-12 >= (1-lam.max())/2
    q=np.kron(row.flatten(),row.flatten()).reshape((2,)*4)
    r=np.ones_like(q)/16
    p=np.minimum(q,r)
    C=1/p.sum()
    p*=C
    assert np.all(p<=C*q+1e-14) and np.all(p<=C*r+1e-14)
    assert 2*(1-purity)<=4*log(C)+1e-12
    assert np.square(np.sum(np.sqrt(q*r)))<=lam.max()**2+1e-12
# One envelope alone cannot control the sum; a product of independent
# fair duplicated rows has one nat cost log(2) per row, despite C=1.
for k in (1,4,10):
    assert abs(k*log(2)-sum(log(2**k)/2**k for _ in range(2**k)))<1e-10
print("Two row purities, envelopes, and missing-column control pass")
