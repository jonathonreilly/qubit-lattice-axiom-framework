"""Diagnostics for IR195. Python 3 with NumPy, finite controls only."""
import math
import numpy as np

def localized_gaussian():
    # Weighted 1-form identity for a tridiagonal Gaussian and a nonlinear mask.
    n = 11
    h = np.diag([3.]*n)-np.diag([1.]*(n-1),1)-np.diag([1.]*(n-1),-1)
    c = np.linalg.inv(h)
    rng = np.random.default_rng(298)
    g = rng.normal(size=n)
    alpha = 2.
    v = np.linalg.solve(h+alpha*np.eye(n),alpha*g)
    p = np.array([0.,1.,.5,0.,0.,0.,1.,.5,0.,0.,0.])
    # w_i(x)=p_i (0.3+0.1 x_0). The identity (6) needs no size restriction.
    a,b = .3,.1
    ew2 = a*a + b*b*c[0,0]
    z = p*v
    q = b*b*(z@z)+ew2*(z@h@z)
    cross = ew2*((p*p*v) @ (h@v))
    err = -.5*ew2*np.sum(h*(p[:,None]-p[None,:])**2*v[:,None]*v[None,:])
    assert abs(q-cross-b*b*(z@z)-err)<1.e-13
    assert abs(q-cross-b*b*(z@z)+err)>1.e-6  # reversed sign
    # delta(w^2 v) = (a+b x_0)^2*(h x . p^2 v), disjoint from component 0.
    z2 = p*p*v
    ev = np.array([1.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.])
    assert abs(ev@c@h@z2)<1.e-13
    # Integration by parts and the external projection via Gaussian regression.
    active = np.flatnonzero(p)
    ix = np.ix_(active,active)
    var = g[active] @ np.linalg.solve(h[ix],g[active])
    ew4 = a**4+6*a*a*b*b*c[0,0]+3*b**4*c[0,0]**2
    pairing = ew2*g@z2
    assert pairing**2 <= var*ew4*(z2@h@z2)+1.e-13
    assert abs((q+alpha*ew2*(z@z))-alpha*pairing-b*b*(z@z)-err)<1.e-13
    assert abs(z2@h@z2-sum((z2[k:k+2]@h[k:k+2,k:k+2]@z2[k:k+2]) for k in (1,6)))<1.e-13

def slab():
    for b in (8,17,43,90):
        for R in (1,3,7):
            for e in (1.e-6,.002,.03,.1,1.):
                r = math.exp(-e)
                loss = -math.expm1(-2*b*e)
                k = b//2
                one = r**(2*k+1)*(1-r)
                assert one <= loss/(2*b)+1.e-13
                # Stationary linear midpoint with endpoint prediction r^(k+1) X.
                scale = r**(k+1)/(1+r)
                cost = 0.
                for start in range(-6*R,b+6*R,R):
                    left,right = start-5*R,start+6*R-1
                    idx = [j for j in range(b) if left-1<=j<=right]
                    if not idx:
                        continue
                    w = np.zeros(11*R+2)
                    for j in idx:
                        w[j-left+1:j-left+3] += scale/b
                    w[0] -= r**(k+1)*len(idx)/b
                    steps = np.arange(len(w))
                    cost += w@(r**np.abs(steps[:,None]-steps[None,:]))@w
                assert cost <= 10000.*R*R*loss/b**2+1.e-12

def scale():
    for beta in (1.e30,1.e60,1.e100):
        t = beta**(-.15)
        L = math.log(beta+2)
        R = math.ceil(100.*L/math.sqrt(t))
        alpha = 100.*L*L/(t*t)
        eps = alpha*R*R/beta
        assert eps < 1 and alpha/(beta*t) <= eps
        assert (2+beta)**(-4.) <= eps
        assert math.floor((R//2)/math.ceil(2./math.sqrt(t))) >= 12*L/math.log(2)
    for m in (100.,1.e4,1.e7):
        assert 4*m*m*math.sinh(1./(2*m))**2 >= .99
        assert 4*m*m*math.sinh(1./(2*m*m))**2 <= 1.01/m**2
        assert math.exp(-2*m/m**2) > .97 > math.exp(-2*m/m)
localized_gaussian()
slab()
scale()
print("IR195 localization, divergence, disjoint supports, slab costs, scales and both rates passed")
