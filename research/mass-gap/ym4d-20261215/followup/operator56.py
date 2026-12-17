"""OP56. Finite positive kernels and genuine vs copied order checks.
Run with Python 3 and NumPy, OPENBLAS_NUM_THREADS=1.
"""
import numpy as np
from numpy.linalg import eigh, eigvalsh, norm, svd
from itertools import product

rng = np.random.default_rng(56912)


def gram_test():
    n = 6
    # Two oriented pairs of Gram factors, with a rank-one conditional
    # approximation and a small entrywise perturbation. Counting measures.
    T0 = rng.uniform(.3,1.,(n,n)) + np.eye(n)
    T = T0@T0.T
    left = rng.uniform(.2,2.,(n,2))
    true = np.zeros((n,n))
    features = []
    maxosc = 0
    for w in range(2):
        a = left[:,w:w+1]
        for sign in (1,-1):
            b = a + sign*.002*rng.uniform(-1,1,(n,1))
            # Include A and A.T with common data over the pair.
            A = a@b.T + .00018*np.eye(n)
            log = np.log(A)
            osc = max(np.ptp(u-v) for u in log for v in log)
            maxosc = max(maxosc,osc)
            amt = np.exp(-osc/2)/np.sqrt(A.sum())
            f, g = amt*A.sum(axis=1), amt*A.sum(axis=0)
            B = np.outer(f,g)
            assert np.min(B/A) >= np.exp(-2*osc)-1.e-13
            assert np.max(B/A) <= 1+1.e-13
            true += T@(A+A.T)@T
            features.extend([T@f,T@g])
    if eigvalsh(true)[0] < 0:
        raise AssertionError("PSD test premise")
    F = np.array(features).T
    J = np.eye(F.shape[1])[np.arange(F.shape[1])^1]
    C = F.T@F
    B = F@J@F.T
    ev, vec = eigh(B)
    phi = vec[:,-1]
    if phi[0]<0:
        phi = -phi
    assert np.all(phi>0)
    s, t = ev[-1], eigvalsh(true)[-1]
    eta = 1-np.exp(-2*maxosc)
    assert norm(true/t-B/s,2) <= 2*eta
    assert np.max(B/true)<=1+1.e-12
    assert norm(J@C-C@J)>.01
    assert norm(J@(C@J)@J-(C@J).T) < 1.e-8
    alpha = F.T@phi
    mu, nu = phi**2, alpha*(J@alpha)/s
    assert abs(nu.sum()-1) < 1.e-12
    U = F.T*phi[None,:]/alpha[:,None]
    adj = U.T*nu[None,:]/mu[:,None]
    assert np.max(abs(adj@J@U-B*phi[None,:]/phi[:,None]/s)) < 1.e-12
    S = (U@adj)/nu[None,:]
    assert np.max(abs(S-C/np.outer(alpha,alpha))) < 1.e-11
    assert np.max(abs(S-s*C/np.outer(alpha,alpha))) > 1
    assert np.max(abs(S@nu-1)) < 1.e-11
    # Weighted Hilbert spaces in orthonormal coordinates.
    V = U*np.sqrt(nu[:,None]/mu[None,:])
    Q = (np.eye(len(nu))+J)/2
    P = Q@V@V.T@Q
    gap = 1-eigvalsh(P)[-2]
    assert gap-2*eta <= 1-eigvalsh(true)[-2]/t <= 2*gap+2*eta
    A = V.T@Q@V
    assert eigvalsh(A-B/s)[0] > -1.e-12
    assert eigvalsh(np.eye(n)+B/s-2*A)[0]>-1.e-12
    for p in (2,4,6,12):
        def schatten(X):
            return norm(svd(X,compute_uv=False),p)
        assert schatten(true-B) <= eta*schatten(true)
        x = norm(svd(true/t,compute_uv=False)[1:],p)
        y = norm(svd(B/s,compute_uv=False)[1:],p)
        assert abs(x-(s/t)*y)<=eta*(1+x**p)**(1/p)
        assert abs(np.trace(np.linalg.matrix_power(C@J/s,p))-1-y**p)<1.e-11
    print('wall normalization, two deficits, signed cyclic trace, p = 2,4,6,12 passed')
    print('positive surrogate gap, true gap, eta',
          *(format(x,'.7g') for x in (gap,1-eigvalsh(true)[-2]/t,eta)))


def shared():
    # Distinct thermal exceptions are a hypothesis to prove, not a sampling convention.
    xi = .01
    iid = np.full((2,2),[1-xi,xi])
    sticky = .999*np.eye(2)+.001*iid
    for p in (2,4,8):
        assert abs(np.linalg.matrix_power(iid,p)[1,1]-xi)<1.e-14
        assert (sticky[1,1]**p) > xi**p
        assert xi**(1/p)>xi
    print('one cheap event reused for eight blocks, eighth root',
          format(xi**(1/8),'.8f'))


def adversarial():
    d,t = 9,.8
    labels = list(product(range(d),repeat=2))
    U = np.array([t*np.eye(d)[i]+(1-t)/d for i,j in labels])
    J = np.eye(d*d)[[j*d+i for i,j in labels]]
    V = U/np.sqrt(d)
    assert norm(V.T@J@V-np.ones((d,d))/d)<1.e-12
    assert norm(eigvalsh(V.T@((np.eye(d*d)+J)/2)@V)[:-1]-t*t/2)<1.e-12
    # Pointwise product normalization omitted on a true rank-one matrix.
    a = np.outer(np.arange(1.,5.),np.arange(3.,7.))
    assert np.allclose(np.outer(a.sum(1),a.sum(0))/a.sum(),a)
    assert not np.allclose(np.outer(a.sum(1),a.sum(0)),a)
    for m in (8,64,512):
        p = 2*m
        fixed = np.exp(-.5)
        falling = np.exp(-1/m)
        massless = np.exp(-1/(4*m))
        assert fixed < falling < massless < 1
        assert abs(massless**p-np.exp(-.5))<1.e-12
        print('m, excited p-root for fixed, falling, massless first',
              m,*(format(y,'.7f') for y in (fixed,falling,massless)))
    print('fresh independent wall sides give projection, copying gives identity')


gram_test()
shared()
adversarial()
