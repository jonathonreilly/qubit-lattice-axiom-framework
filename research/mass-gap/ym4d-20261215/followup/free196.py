"""Comparison controls for FM196. Python 3, NumPy, no Wilson estimates."""
import itertools
import math
import numpy as np

def compact():
    first = sum(sum(v*v for v in z)**-2 for z in itertools.product(range(-1,2),repeat=3) if any(z))
    high = first + 24*(math.pi**2/6-1) + 2*(math.pi**4/90-1)
    lo, hi = np.array([first,high])/(2*math.pi**3)
    assert .15 < lo < hi < .42
    assert .15*(1+math.log(12/.15)) > math.log(2)
    print('compact ratio bounded by', lo, hi)

def regression():
    # Continuum oscillator sampled on a circle. Invert its cyclic precision.
    n = 19
    ix = np.arange(1,n)
    for w in (.03,.45,3.):
        r = math.exp(-w)
        shift = np.roll(np.eye(n),1,axis=1)
        q = 2*w*((1+r*r)*np.eye(n)-r*(shift+shift.T))/(1-r*r)
        cov = np.linalg.inv(q)
        assert np.allclose(cov[0,ix],(r**ix+r**(n-ix))/(2*w*(1-r**n)),atol=1e-11,rtol=1e-12)
        pinned = cov[1:,1:] - np.outer(cov[1:,0],cov[0,1:])/cov[0,0]
        expected = np.linalg.inv(q[1:,1:])
        assert np.allclose(pinned,expected,atol=1e-11,rtol=1e-11)
        assert np.linalg.norm(cov[1:,1:]-expected) > 1e-6
    print('conditional covariance requires the pin subtraction')

def count():
    # A shared hidden sign, opposite sides independent conditional on it.
    n=4
    masks=np.array(list(itertools.product([-1.,1.],repeat=n)))
    hidden=np.array([-1.,1.])
    law=np.array([.37,.63])
    raw=np.prod((1+.68*hidden[:,None,None]*masks[None,:,:])/2,axis=2)
    p=law@raw
    means=np.empty_like(masks)
    for i in range(n):
        same=np.all(masks[None,:,:i]==masks[:,None,:i],axis=2)
        means[:,i]=(same@(p*masks[:,i]))/(same@p)
    residual=masks-means
    def private(m):
        return np.prod((1+m[:,None,:]*masks[None,:,:])/2,axis=2)
    prob=raw@private(residual/2)
    assert np.max(abs(law@prob - 2**(-n))) < 1e-13
    assert np.max(abs(p@private(masks/2) - 2**(-n))) > .001
    joint=prob.T@(law[:,None]*prob)
    matches=np.sum(masks[:,None,:]==masks[None,:,:],axis=2)
    pmf=np.array([joint[matches==i].sum() for i in range(n+1)])
    base=np.array([math.comb(n,i)*2.**-n for i in range(n+1)])
    b=(law@((raw@residual)**2)).mean()
    assert abs(pmf@np.arange(n+1)/n-.5-b/8)<1e-13
    assert 0 < n*b*b/32 <= pmf @ np.log(pmf/base)
    print('shared latent sign, exact enumeration of the private count, centering control')
if __name__=='__main__':
    compact()
    regression()
    count()
