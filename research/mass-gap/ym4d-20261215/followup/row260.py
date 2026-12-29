"""Controls for RR260. Run with Python 3 and NumPy. No Wilson extrapolation."""
from math import log, sqrt
import numpy as np

pi = np.array([.6,.3,.09999,.00001])
r = .71
v = np.sqrt(pi)
R = r*np.eye(4)+(1-r)*np.outer(v,v)
index = np.array([0,0,1,2])
J = np.eye(3)[index]
p = pi@J
P = J.T@(R*np.outer(v,v))@J
Z = np.trace(R)
nu = np.diag(R)@J/Z
K = P / np.sqrt(np.outer(p*nu,p*nu))
sqrtmass = np.sqrt(np.outer(nu,nu))
A = P/np.sqrt(np.outer(p,p))
assert np.allclose(K*sqrtmass,A)
assert not np.allclose(P/np.outer(p,p)*sqrtmass,A)
assert np.isclose(np.linalg.eigvalsh(A)[1],r)
for F in (np.eye(3), np.ones((3,3))-np.eye(3),
          np.array([[.1,.6,2],[.6,0,.8],[2,.8,.7]])):
    full = R*F[np.ix_(index,index)]
    assert np.linalg.norm(A*F,2) <= np.linalg.norm(full,2)+1e-13
    for n in (1,2,5):
        z = np.trace(np.linalg.matrix_power(full,2*n))
        bound = Z**(2*n)*np.trace(np.linalg.matrix_power(F*sqrtmass,2*n))
        assert z <= bound+1e-9
    assert np.linalg.norm(full,2) <= Z*np.linalg.norm(F*sqrtmass, 'fro')+1e-12
    assert np.linalg.norm(F*sqrtmass,'fro') <= (nu@F**16@nu)**(1/16)+1e-12

# Spatial trace and reflection step for a positive Ising transfer,
# noncommuting marked slab, including nondivisible lengths.
T = np.array([[2.,.6],[.6,1.2]])
U = np.diag([.2,1.1])
V = np.diag([1.8,.4])
W = T@U@T@V@T
assert not np.allclose(W,W.T)
for s in range(6,94,2):
    b,d = 3,6
    k = 1 << ((s//b).bit_length()-1)
    assert s/k <= d and k >= 2
    Zs = np.trace(np.linalg.matrix_power(T,s))
    Zd = np.trace(np.linalg.matrix_power(T,d))
    one = np.trace(W@np.linalg.matrix_power(T,s-b))/Zs
    tiled = np.trace(np.linalg.matrix_power(W@W.T,k//2)@
                     np.linalg.matrix_power(T,s-k*b))
    assert one**k <= tiled/Zs + 1e-10
    assert log(tiled) <= k/2*log(np.trace(W@W.T))+(s/d-k/2)*log(Zd)+1e-11
    assert np.trace(W@W.T) > np.trace(W@W)

for j in (1,5,17,10000):
    B = j**(15/16)
    assert np.isclose(B**(-1/15),j**(-1/16))
    assert np.isclose(B**(7/15)/sqrt(j),j**(-1/16))

# Information can vanish while m copies of r survive in the spectrum.
for m in (8,64,512):
    p0 = 1-1/m
    entropy = -p0*log(p0)+2*log(m)/m
    assert 1+m*r > 5
assert entropy < .03
print("RR260 conjugation, edge cycles, nondivisible tiling, tail and rare controls passed")
