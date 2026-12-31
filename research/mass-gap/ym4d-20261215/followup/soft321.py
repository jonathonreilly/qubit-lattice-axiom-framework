"""SP321. Finite checks for a noisy channel, spectral charges and constants."""
import numpy as np
from math import exp, log, sqrt

T = np.array([[7.,1.,1.],[1.,4.,.2],[1.,.2,2.]])
W = T@T
W /= np.linalg.norm(W)
v,U = np.linalg.eigh(W)
p = v**2
assert v.min() > 0
# Rows give likelihoods of three noisy outputs conditional on each input.
C = np.array([[.72,.19,.09],[.12,.80,.08],[.02,.04,.94]])
assert np.allclose(C.sum(axis=1),1.)
mu = C.T@np.diag(W@W)
joint = C.T@(W**2)@C
assert np.allclose(joint.sum(axis=1),mu)
D = np.diag(joint)/mu**2
assert np.min(D) >= 1-1e-12
S = np.zeros((3,3))
loss = 0.
for i in range(3):
    V = U*v
    B = V.T@(C[:,i,None]*V)/mu[i]
    assert abs(np.trace(B)-1) < 1e-12
    assert abs(np.sum(B**2/np.outer(v,v))-D[i]) < 1e-12
    assert np.isclose(np.diag(B)@(1/v),C[:,i]@np.diag(W)/mu[i])
    w = np.linalg.eigvalsh(B)[-1]
    assert w**3/D[i] <= np.diag(B)@p+1e-12
    loss += mu[i]*(1-w)
    S += mu[i]*B
assert np.allclose(S,np.diag(p))
assert mu@(1/D) <= p@p + 3*loss
# Reusing the same observation likelihood twice on the middle row breaks
# its normalization. Hard equality at both ends is not a single insertion.
assert np.linalg.norm((C*C).sum(axis=1)-1) > .1
assert not np.isclose(np.sum((C*C).T@np.diag(W@W)),1.)
assert sqrt(12)*(sqrt(12)+24) < 100
assert 192/2400 < 1 and 12*100/2400 == .5
for j in [2,4,8,16,32,64,128]:
    m = 2**j
    N = 3*(2*m)**3
    beta = 2+log(m)
    L = 1+24*(8+log(3))
    q = max(beta**2,2400*beta,1600*L*beta*(N+log(m))/log(m))
    price = 800*L*beta*(N+log(m))/q
    assert price <= (1+1e-12)*log(m)/2
    assert 432*beta**2*N/q < log(m)**3/2
    assert log(4*N)-q < -j
# At each fixed precision the soft parity is bounded by a power < 1.
# If |G|<=1 then |q+sqrt(q)G|<=q+sqrt(q). P(|G|<=1)>1/3.
for q in [1.,2.,4.]:
    r = 1 - (1-np.tanh(q+sqrt(q))**2)/3
    assert 0 < r < 1 and r**10000000 < 1e-10
print("SP321 finite channel, wrong likelihood, precision and parity controls passed")
