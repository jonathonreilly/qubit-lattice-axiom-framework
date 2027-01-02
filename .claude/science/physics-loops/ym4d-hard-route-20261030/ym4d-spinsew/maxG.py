import numpy as np, sys
from scipy.optimize import minimize
rng=np.random.default_rng(1)
lam=float(sys.argv[1]) if len(sys.argv)>1 else 2.0
e=np.array([1.,0,0,0])
def unpack(z):
    X=z.reshape(4,4); return X/np.linalg.norm(X,axis=1,keepdims=True)
def G(z):
    x=unpack(z); F=x[1]@(x[0]+x[2])+x[3]@(x[2]-x[0]); return -(F+lam*sum(x[:,0]))
best=None
for t in range(300):
    r=minimize(G,rng.normal(size=16),method='BFGS')
    if best is None or r.fun<best.fun: best=r
x=unpack(best.x)
print('lam',lam,'maxG',-best.fun)
t01=x[0]@x[1]; t12=x[1]@x[2]; t23=x[2]@x[3]; t30=-x[3]@x[0]
print('t01 t12 t23 t30',t01,t12,t23,t30,'horiz avg',(t01+t23)/2,'vert avg',(t12+t30)/2)
print('Re x',x[:,0])
