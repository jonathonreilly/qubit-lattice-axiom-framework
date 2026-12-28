"""SN237 / PS237 list. Python 3 and NumPy. Finite controls only."""
import numpy as np
from math import pi, sqrt


def angular(t,d,n):
    th = np.arange(1,n+1)*pi/(n+1)
    v = np.sin(d*th)/np.sin(th)
    wt = np.sin(th)**2*np.exp(-2*t*np.sin(th/2)**2)
    wt /= wt.sum()
    return ((v-v@wt)**2 @ wt)/(v**2 @ wt)


def test_angles():
    minimum = 1.
    for t in (0,1,7,60,1200):
        for d in (1,2,3,7,42,500):
            x,y = angular(t,d,1024),angular(t,d,2048)
            assert abs(x-y)<1e-11
            if d==1:
                assert x<1e-25
                continue
            minimum=min(minimum,x/min(1,d**4/(1+t)**2))
    assert minimum>1e-3
    for d in (2,3,5):
        t=30000.
        ratio=angular(t,d,4096)*t*t*6/(d*d-1)**2
        assert abs(ratio-1)<.001
        assert angular(t,d,4096)*t<.01
    print("minimum finite ratio",minimum)


def test_tensor():
    # Raw-normalized mean in the full tensor product of two fundamental entry
    # spaces. Integrate each of four components by quadrature and a 2-design.
    def fundamental(t):
        th = np.arange(1,61)*pi/61
        wt = np.sin(th)**2*np.exp(t*np.cos(th))
        wt /= wt.sum()
        dirs = np.concatenate((np.eye(3),-np.eye(3)))
        x = np.column_stack((np.repeat(np.cos(th),6),
                             (np.sin(th)[:,None,None]*dirs).reshape(-1,3)))
        return x, np.repeat(wt/6,6)
    a,w = fundamental(3.)
    b,v = fundamental(5.)
    M = np.einsum('ij,kl->ikjl',a,b).reshape(-1,16)
    p = np.outer(w,v).ravel()
    G = M.T @ (p[:,None]*M)
    q = p @ M
    y = float(q @ np.linalg.solve(G,q))
    assert abs(y-(1-angular(3.,2,200))*(1-angular(5.,2,200)))<1e-11
    # Sharing a link can restore an exact singlet.
    assert np.max(abs((a*a).sum(axis=1)-1))<1e-12 and y<.9


def test_lists():
    # A deterministic Haar truncation applies to both very different priors.
    K=np.array([[.9,.099,.001],[.899,.1,.001],[.4,.2,.4]])
    H=np.array([[.2,.5,.3],[.48,.43,.09],[.1,.21,.69]])
    B=np.array([[.3,.3,.4],[.1,.01,.89],[.2,.6,.2]])
    u,s,v=np.linalg.svd(K)
    trunc=(u[:,:2]*s[:2]) @ v[:2]
    assert np.linalg.matrix_rank(trunc)==2
    for mu in ([.999,.00099,.00001],[.001,.12,.879]):
        p = np.array(mu) @ B @ K @ H
        err = B @ (K-trunc) @ H
        assert np.max(abs(err)/p[None,:]) <= s[2]*np.linalg.norm(H,2)/p.min()+1e-13
        f = np.array([2.,-1.,.5])
        assert abs(mu @ (B @ K @ H @ f) - p @ f) < 1e-12
        assert (mu @ ((B @ K @ H @ f)**2)) <= p @ (f*f)
    # One threshold must account for sensitivity to small physical masses.
    wrong=np.diag([1.,.001])
    bad=np.diag([1.,0])
    h=np.array([0.,1000.])
    assert np.linalg.norm(wrong-bad,2)==.001
    assert np.linalg.norm((wrong-bad)@h)==1.


if __name__=='__main__':
    test_angles()
    test_tensor()
    test_lists()
    print('finite angular, tensor and list checks passed')
