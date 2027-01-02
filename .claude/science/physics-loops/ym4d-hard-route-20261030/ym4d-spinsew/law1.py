# Guide only. Law 1: plaquette y0=(1,1),y1=(2,1),y2=(2,2),y3=(1,2) in {0..3}^2,
# internal strength 1/4 (units of b), each y_i has two pins at eps_i*e, eps=(+,-,+,-), strength 1.
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(2)
eps=np.array([1,-1,1,-1.])
def un(z): X=z.reshape(4,4); return X/np.linalg.norm(X,axis=1,keepdims=True)
def t(x): return x[0]@x[1], x[1]@x[2], x[2]@x[3], x[3]@x[0]
def G(x): return 0.25*sum(t(x)) + 2*sum(eps*x[:,0])
best=None
for k in range(300):
    r=minimize(lambda z:-G(un(z)),rng.normal(size=16),method='BFGS')
    if best is None or r.fun<best.fun: best=r
x=un(best.x); print('law1 sup G',G(x),'t',t(x))
# max of G on {s_h>=1/2} or {s_v>=1/2}, by penalty
for name,idx in (('h',(0,2)),('v',(1,3))):
    bb=None
    for k in range(300):
        def f(z):
            x=un(z); tt=t(x); s=(tt[idx[0]]+tt[idx[1]])/2
            return -G(x)+1e4*max(0,0.5-s)**2
        r=minimize(f,rng.normal(size=16),method='BFGS')
        if bb is None or r.fun<bb.fun: bb=r
    x=un(bb.x); tt=t(x); print('dir',name,'max G on s>=1/2 approx',G(x),'s',(tt[idx[0]]+tt[idx[1]])/2)
