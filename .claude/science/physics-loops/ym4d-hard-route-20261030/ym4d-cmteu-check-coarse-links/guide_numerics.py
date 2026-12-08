# Floating-point guide only (row 2343). Not a proof step.
import numpy as np, itertools
rng = np.random.default_rng(2343)
def qmul(a,b):
    a0,a1,a2,a3 = np.moveaxis(a,-1,0); b0,b1,b2,b3 = np.moveaxis(b,-1,0)
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2,
                     a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0],-1)
def qinv(a): return a*np.array([1,-1,-1,-1])
def haar(shape):
    g = rng.normal(size=shape+(4,)); return g/np.linalg.norm(g,axis=-1,keepdims=True)
# (1) depth-zero lift: wilsonAction(V^up on side 2n) = 16 wilsonAction(V on side n)
def action(U):
    n = U.shape[0]; tot = 0.0
    for mu in range(4):
        for nu in range(mu+1,4):
            h = qmul(qmul(qmul(U[...,mu,:], np.roll(U[...,nu,:],-1,axis=mu)),
                     qinv(np.roll(U[...,mu,:],-1,axis=nu))), qinv(U[...,nu,:]))
            tot += np.sum(1-h[...,0])
    return tot
n=3; V = haar((n,n,n,n,4)); Vup = np.tile(V,(2,2,2,2,1,1))
print("lift ratio", action(Vup)/action(V))
# (2) bond kernel: integral over v of exp(s Re(w v^-1)) / Z(s|w|) equals 1; Z(s)=2 I1(s)/s
from scipy.special import iv
def Z(s): return 1.0 if s==0 else 2*iv(1,s)/s
N=400000; v = haar((N,))
for s in [0.5, 3.0, 20.0]:
    for r in [0.0, 0.3, 1.0]:
        w = haar((1,))[0]*r
        est = np.mean(np.exp(s*qmul(w[None,:], qinv(v))[:,0]))/Z(s*r)
        print(f"s={s} |w|={r} mean kernel={est:.4f}")
# (3) per-bond range of log(1/K(1)) = log Z(s r) - s rho  (BondKernelProperties at V = 1), compare [-s, 2s]
from scipy.special import ive
def logZ(u): return 0.0 if u==0 else np.log(2*ive(1,u)/u)+u
for s in [3.0, 20.0, 200.0]:
    rs = rng.uniform(0,1,20000); rho = rs*rng.uniform(-1,1,20000)
    vals = np.array([logZ(s*r) for r in rs]) - s*rho
    al = logZ(s)-s
    print(f"s={s}: sampled min {vals.min():.2f} max {vals.max():.2f}; bounds [{-s},{2*s}]; aligned unit mean value {al:.3f}; -1.5 log s + 0.5 log(2/pi) = {-1.5*np.log(s)+0.5*np.log(2/np.pi):.3f}")
