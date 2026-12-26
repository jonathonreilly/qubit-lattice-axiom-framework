"""HR195 finite algebra and adverse controls. Python 3 and NumPy."""
import numpy as np
from math import ceil, log, cosh

def pair():
    rng = np.random.default_rng(569)
    for _ in range(31):
        x, y = rng.normal(size=(2,4))
        x /= np.linalg.norm(x)
        y /= np.linalg.norm(y)
        a = -y + x/13
        b = 5*y
        z = np.linalg.svd(np.stack([x,y]))[2][-1]
        def potential(t):
            X = x*np.cos(t)+z*np.sin(t)
            Y = y*np.cos(t/6)+z*np.sin(t/6)
            return -X@Y-a@X-b@Y
        step = .001
        diff = (potential(step)+potential(-step)-2*potential(0))/step**2
        exact = x@(y+a)+y@(x+b)/36-1/3
        assert abs(diff-exact)<2e-6 and diff < -1/12
        # A sign change of the mixed term destroys this estimate.
        assert exact + 2/3 > 0.
        vec = rng.normal(size=(2,2))
        t = rng.random()
        z0,z1 = rng.normal(size=(2,2))
        z0 /= max(1,np.linalg.norm(z0))
        z1 /= max(1,np.linalg.norm(z1))
        def value(u):
            return u@vec[0]+np.sqrt(max(0,1+vec[1]@vec[1]+2*vec[1]@u))
        assert value(t*z0+(1-t)*z1)+1.e-12 >= t*value(z0)+(1-t)*value(z1)
    for k in [128.,512.,1024.]:
        x = np.linspace(-1.,1-32/k,7001)
        assert np.min(k*(1-x*x)/4-1.5*x)>=.75
        # Haar coordinate test, x_0 has variance 1/4 and gradient norm squared 3/4.
        assert .25 > .75/k

def sweep():
    # Exact conditional projections on a positive dependent law.
    bits = ((np.arange(32)[:,None] >> np.arange(5)) & 1)*2-1
    law = np.exp(.51*(bits*np.roll(bits,1,axis=1)).sum(1)+.23*bits[:,1])
    law /= law.sum()
    ps = []
    for i in range(5):
        mask = np.all(np.delete(bits[:,None,:]-bits[None,:,:],i,axis=2)==0,axis=2)
        p = mask*law[None,:]
        p = p/p.sum(1)[:,None]
        p = p*np.sqrt(law[:,None]/law[None,:])
        assert np.linalg.norm(p-p.T)+np.linalg.norm(p@p-p) < 1e-12
        ps.append(p)
    assert np.linalg.norm(ps[0]@ps[1]-ps[1]@ps[0])>.1
    eye = np.eye(32)
    for order in [list(range(5)),[4,0,1,3,2],[0,3,1,4,2]*4]:
        prod = eye.copy()
        cost = np.zeros_like(eye)
        for i in order:
            prod = prod@ps[i]
            cost += eye-ps[i]
        if len(order) == 5:
            check = 4*(eye-prod.T@prod)-prod.T@cost@prod
            assert np.linalg.eigvalsh(check)[0]>-1.e-11
        assert np.linalg.eigvalsh(4*cost-2*eye+prod+prod.T)[0]>-1.e-11
        assert np.linalg.eigvalsh(cost-2*eye+prod+prod.T)[0]<-.01 or len(order)>5

def scales():
    for beta in [1.e25,1.e40,1.e60]:
        L = log(2+beta)
        t0 = (1.e5*L**4/beta)**(1/3)
        alpha = L**2/t0**2
        t, bound = t0,0.
        while t<=1.:
            R = ceil(10*L/np.sqrt(t))
            eps = alpha*R**2/beta
            assert eps<=t0/t and alpha/(beta*t)<=eps
            bound += t*eps
            t*=4
        assert bound <= L*t0
    for m in [20.,100.,500.]:
        assert .49 < m*m*(1-1/cosh(1/m)) < .51
        assert m*m*(1-1/cosh(1/m**2)) < 1/m**2

pair()
sweep()
scales()
print("HR195 pair, cap, conditional products, repeated sweeps and massless controls passed")

def gauge():
    rng = np.random.default_rng(88)
    for beta in (1.,3.,80.,1900.):
        v = rng.normal(size=(4,3))
        t = beta**(-.5)
        d = 0.
        for u in np.eye(3):
            w = np.cos(2*t)*v + np.sin(2*t)*np.cross(u,v)+(1-np.cos(2*t))*(v@u)[:,None]*u
            d += np.sum((v-w)**2)
        assert abs(d-8*np.sin(t)**2*np.sum(v*v))<1.e-12
    slopes = np.array([3.,-.5,-2.,-1.,1.,-1.,0.,.5])
    assert np.cumsum(np.sort(slopes)).max()==0 and np.cumsum(slopes).max()>0
gauge()
print("HR195 gauge response and order controls passed")
