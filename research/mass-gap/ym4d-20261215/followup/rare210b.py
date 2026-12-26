"""RL210b. Run with Python 3 and NumPy. No empirical input."""
import numpy as np
from math import log

def kl(p, q):
    pos = p > 0
    return np.sum(p[pos] * np.log(p[pos] / q[pos]))

for mass in (1/5, 1e-6, 1e-12):
    pi = np.array([mass, .2, .3, .5-mass])
    P = .8 * np.eye(4) + .2 * pi[None, :]
    B = np.array([[2.,1.],[0.,-3.],[2.,2.],[1.,0.]])
    f = np.linalg.qr(B)[0]/np.sqrt(pi[:,None])
    r = f.shape[1]
    F = np.linalg.norm(f,axis=1)/np.sqrt(r)
    S = pi*F**2
    dvec = f/(np.sqrt(r)*F[:,None])
    w = np.abs(dvec @ dvec.T)
    assert abs(np.sum(S[:,None]*S*w*w)-1/r)<1e-12
    base = pi[:,None]*P
    tilt = F[:,None]*F*w*base
    Z = tilt.sum()
    Q = tilt/Z
    q = Q.sum(axis=1)
    e = kl(Q,base) - kl(q,pi)
    d = kl(q,S)
    mask = w>0
    loss = -np.sum(Q[mask]*np.log(w[mask]))
    assert abs(e+d+loss+log(Z))<1e-11
    info = kl(Q,q[:,None]*q)
    assert info+2*d+2*loss >= log(r)-1e-11
    # The initial marginal cost can grow even while the edge cost is zero.
    assert abs(kl(np.array([1.,0.,0.,0.]),pi)+log(mass))<1e-12
    print("rare mass, initial cost of fixed rare color, edge cost of tilted pair",
          mass, -log(mass), round(e,9))
for l in (0,1,2,100,1000):
    for width in (1,2,10,100):
        x = np.arange(1001)/1000
        assert np.all(x**(2*l)*(1-x**width) <= width/(2*l+1)+1e-14)
assert np.trace(np.eye(2)**4) == 2
print("endpoint bound and static two-color threshold passed")
