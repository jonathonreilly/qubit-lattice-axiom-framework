"""Small finite controls for MC23, not a Wilson proof or a simulation."""
import numpy as np
from scipy.special import ive
for t in [0.,.01,.1,1.,10.,100.,1000.]:
    if t==0: m=0.;vp=va=.25
    else:
        m=ive(2,t)/ive(1,t);vp=m/t;va=1-3*vp-m*m
    assert vp*(1+t)>.2
    assert va*(1+t)**2>.2
    cov=np.diag([va,vp,vp,vp]);A=np.array([.1,-.3,1.,-.6])
    assert A@cov@A >= .2*np.dot(A,A)/(1+t)**2-1e-13
    assert np.trace(cov)>=.6/(1+t)
print('MC23 axial and transverse finite covariance scale and affine trace: pass')
# Known positive Hessian lower on a finite normalized control.
x=np.array([-1.,2.,.5]);base=np.array([.7,.2,.1]);d=np.array([1.5,-2.,.2]);
def logz(t):return np.log(np.sum(base*np.exp(t*d)))
def p(t):return base*np.exp(t*d-logz(t))
def v(t):return np.dot(p(t),d*d)-np.dot(p(t),d)**2
M=min(v(t) for t in np.linspace(0,1,1001));A=np.sqrt(p(0)*p(1)).sum()
assert abs(np.log(A)-(logz(.5)-(logz(0)+logz(1))/2))<1e-12
assert -2*np.log(A)>=M/4-1e-12
for a,b in ((0,1),(1,0)):
    D2=np.log(np.dot(p(a)**2,1/p(b)))
    assert D2>=-2*np.log(A)-1e-12
assert .5*np.abs(p(0)-p(1)).sum()>=1-A-1e-12
print('MC23 normalized midpoint affinity, both likelihood moments and TV on signed control: pass')
