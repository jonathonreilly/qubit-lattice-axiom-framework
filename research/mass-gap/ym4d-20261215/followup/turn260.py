"""Finite tests of ER260. Python 3 and NumPy."""
import numpy as np
nu = np.array([.1,.5,.002,.397999,.000001])
root = np.sqrt(nu)
basis = np.column_stack((root,np.eye(5)[:,:4]))
Q,_ = np.linalg.qr(basis)
K = .67*np.diag(1/nu)+.33
for j in range(1,6):
    E = Q[:,:j]/root[:,None]
    h = np.sqrt((E*E).sum(axis=1)/j)
    hh = np.outer(h,h)
    c = E@E.T/j/hh
    p = np.outer(nu,nu)
    assert abs((p*c**2*hh**2).sum()-1/j)<1e-10
    for d in (8,16):
        F = np.abs(c)*hh**(2/d)
        v = h**(1-2/d)
        assert (p*F**d).sum() <= 1/j+1e-11
        assert (nu*v**2).sum() <= 1+1e-12
        avg = (1+(j-1)*.67)/j
        assert (K*F*p*np.outer(v,v)).sum()+1e-11 >= avg
# A hidden parity can be independent of each single component.
bits = np.array([[0,0],[0,1],[1,0],[1,1]])
parity = (-1)**bits.sum(axis=1)
for k in (0,1):
    assert np.mean(parity[bits[:,k]==0])==0
assert np.mean(parity*parity)==1
print('Orthonormal tests, tilted powers and hidden parity passed')
