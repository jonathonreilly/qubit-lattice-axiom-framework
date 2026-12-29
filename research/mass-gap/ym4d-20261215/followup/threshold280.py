"""Small deterministic RT280 controls. Python 3 with NumPy. No Wilson simulation."""
import numpy as np
from fractions import Fraction as Q

assert Q(3,160)>Q(4,240)
assert Q(1,40)-Q(1,160)>Q(4,240)
assert Q(3,160)+Q(1,10)<Q(16,100)
assert Q(3,40)<Q(1,10)
for t in (2,3,5):
    H, n = 12, 4
    a = (H-t)//2
    p = np.array([a,a+1,a+t])
    inds = np.concatenate([i*H+(p if i%2==0 else H-p) for i in range(n)])
    B = n*H
    D = np.diff(np.eye(B),axis=0)
    for w in (0.02,0.1,0.5,1.0,2.0):
        r = np.exp(-w)
        mat = np.linalg.inv((2*np.cosh(w)-2)*np.eye(B)+D.T@D)
        v = 1/(2*np.sinh(w))
        grid = np.arange(B)
        i,j=grid[:,None],grid[None,:]
        def images(diff):
            return (r**abs(diff)+r**(2*B-abs(diff)))/(1-r**(2*B))
        np.testing.assert_allclose(mat, v*(images(i-j)+images(i+j+1)),rtol=2e-11,atol=1e-13)
        C=v*r**abs(p[:,None]-p[None,:])
        delta=2/np.expm1(H*w/3)
        Cn=np.kron(np.eye(n),C)
        assert np.linalg.eigvalsh((1+delta)*Cn-mat[np.ix_(inds,inds)]).min()>-1e-12
        pair=C[1:,1:]-np.outer(C[1:,0],C[0,1:])/C[0,0]
        I=0.5*np.log(np.prod(np.diag(pair))/np.linalg.det(pair))
        np.testing.assert_allclose(I,0.5*np.log((1-r**(2*t))/(1-r**(2*t-2))),atol=1e-13)
# Master list has q spatial transverse coordinates in an open cell, per color.
for a,b,c in ((2,2,2),(3,5,7),(10,11,14)):
    count=sum(max(0,int(i>0)+int(j>0)+int(k>0)-1)
              for i in range(a) for j in range(b) for k in range(c))
    assert count==(a-1)*b*c+a*(b-1)*c+a*b*(c-1)-a*b*c+1
# A time-asymmetric real positive kernel must be paired with its transpose.
D=np.array([[1.,4.],[0.,2.]])
assert np.trace(np.linalg.matrix_power(D.T@D,2))>np.trace(np.linalg.matrix_power(D,4))
print("RT280 image sums, alternating triples, conditional determinant and mode counts passed")

