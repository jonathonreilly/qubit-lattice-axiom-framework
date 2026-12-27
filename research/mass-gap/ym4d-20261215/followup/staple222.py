"""Deterministic geometry and posterior checks. Python 3 with NumPy."""
from math import fsum, sqrt
import numpy as np

def geometry():
    rng = np.random.default_rng(222)
    for beta in [1., 5., 25.]:
        for _ in range(250):
            v = rng.normal(size=(11, 4))
            v /= np.linalg.norm(v,axis=1)[:,None]
            x = beta*v[:6].sum(0)
            y = beta*(v[0]+v[6:].sum(0))
            d = np.linalg.norm(x-y)
            assert d <= 10*beta+1e-12
            a,b = map(np.linalg.norm,[x,y])
            t = np.linspace(0.,1.,201)
            cost = t*a+(1.-t)*b-np.linalg.norm(t[:,None]*x+(1-t[:,None])*y,axis=1)
            assert max(cost-2*t*(1-t)*d) <= 1e-12
            D = 6*beta-x@v[0]
            W = beta*(1.-v[:6]@v[-1])
            assert D <= 10*W[0]+2*W[1:].sum()+1e-12
            r = v[0]+.25*v[3]/sqrt(beta)
            r /= np.linalg.norm(r)
            assert a-x@r <= 2*D+6-(6*beta-a)+1e-12
    # Shared staple with opposite other five and unequal lengths.
    assert .4*6+.6*4-abs(.4*6-.6*4) <= 5
    assert .5*6+.5*4-abs(.5*6-.5*4)==4
    # Equal lengths, perpendicular common staple, endpoints (1,+/-5).
    assert sqrt(26)-1 < 5

def channel():
    # Label-conditioned probabilities of two hidden symbols and noisy channel.
    P = np.array([[.13,.87],[.28,.72]])
    Q = np.array([[.93,.07],[.09,.91]])
    out = P@Q
    p = P.mean(0)
    m = out.mean(0)
    r = (P[0]-P[1])/(2*p)
    h = (out[0]-out[1])/(2*m)
    S,B = p@(r*r),m@(h*h)
    J = 1.-np.sqrt(out[0]*out[1]).sum()
    assert J <= B <= 2*J
    loss = fsum(p[i]*p[j]*(r[i]-r[j])**2*np.minimum(Q[i],Q[j]).sum()/4
                for i in range(2) for j in range(2))
    assert S-B >= loss > 0.
    M = 2.
    # Density against probability Haar on two points is 2*Q.
    accepted = (P@(2*Q))/2/M
    post = accepted/accepted.sum(0)
    assert abs(m@(1/accepted.sum(0))-M) < 1e-12
    assert abs(m@((post[0]-post[1])**2)-B) < 1e-12 and B < 1.
    # Sharing the hidden bit across outputs defeats per-copy contraction.
    assert (2*sqrt(.1*.9))**31 < 1e-6
    print('posterior and overlap checks',S,B,loss)

if __name__=='__main__':
    geometry()
    channel()
