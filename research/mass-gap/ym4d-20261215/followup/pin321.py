"""OP321. Finite spectral and adverse controls, not a Wilson simulation."""
from math import exp, log, sqrt, tanh, pi
import numpy as np

rng = np.random.default_rng(172931)
tau = .79
x = (1+sqrt(2*tau-1))/2
r = sqrt(tau)
d = (1-r)/(sqrt(x)+sqrt(1-x)-sqrt(r))
h = -x*log(x)-(1-x)*log(1-x)
assert .3653507 < h < .3653508 and 4*(1-r) > h
assert tanh(pi/2)**6 < .61
assert 1/(1+2*exp(-4)/(1+exp(-8))) > tau
assert (1+exp(-2e-5))/(1+exp(-1e-5))**2 < tau

def assess(W, labels):
    # Read diagonal blocks directly, then independently via spectral features.
    W = W / np.linalg.norm(W)
    v, U = np.linalg.eigh(W)
    assert min(v) > 0 and W.min() >= -1e-14
    p = v*v
    P = np.trace(np.linalg.matrix_power(W, 4))
    loss = inverse = cap = hinge = 0.
    for i in np.unique(labels):
        I = np.flatnonzero(labels == i)
        mu = np.sum(W[I]**2)
        D = np.sum(W[np.ix_(I,I)]**2)/mu**2
        assert D >= 1-1e-11
        B = U[I]*v
        S = B.T@B/mu
        assert np.isclose(np.sum(S*S/np.outer(v,v)),D)
        assert np.isclose(np.trace(W[np.ix_(I,I)])/mu, np.sum(np.diag(S)/v))
        J = p >= .04
        w = np.linalg.eigvalsh(S[np.ix_(J,J)])[-1]
        # Compare to the top singular direction in the observation fiber.
        assert np.isclose(w,np.linalg.norm(B[:,J],2)**2/mu)
        assert w**3/D <= np.diag(S)@p+1e-10
        loss += mu*(1-w)
        inverse += mu/D
        cap += mu*min(log(D),4)
        hinge += mu*max(1-d*sqrt(D),0)
    assert inverse <= P+3*loss+1e-10
    assert hinge <= np.maximum(p-d*v,0).sum()+loss+1e-10
    assert cap+6*loss >= p@np.minimum(-np.log(p),4)-1e-10
    if P <= tau-1e-10:
        assert cap+6*loss >= h-1e-10
    return P,inverse,loss,cap

for n in (4,8,16):
    for j in range(40):
        A = rng.random((n,n))**4
        T = A.T@A + (.1+j/5)*np.eye(n)
        W = T@T
        for labels in (np.arange(n),np.arange(n)//2,np.arange(n)%3):
            assess(W,labels)
# Hide the second coordinate despite an arbitrarily small raw stationary sign mass.
for z in (.5,1e-8):
    b = np.array([sqrt(1-z),sqrt(z)])
    T = .99999*np.eye(2)+.00001*np.outer(b,b)
    W = np.kron(.9999*np.ones((2,2))/2+.0001*np.eye(2), T@T)
    full = assess(W,np.arange(4))
    hidden = assess(W,np.array([0,0,1,1]))
    assert full[0] < .51 and full[1] < .51 and full[3] > h
    assert hidden[1] > .99 and hidden[2] > .49 and hidden[3] < .001
# A rare diffuse tail can fail the uncapped log yet pass the capped log.
p = np.r_[.92,np.full(100,.0008)]
assert np.sum(p*p) > tau and -p@np.log(p) > h
# With .92 the cap can still be too expensive. Increase the leading mass.
p = np.r_[.94,np.full(100,.0006)]
assert -p@np.log(p) > h > p@np.minimum(-np.log(p),4)
print("OP321 finite matrix, hidden sign and capped entropy controls passed")
