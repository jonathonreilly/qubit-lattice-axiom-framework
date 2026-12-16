"""Deterministic finite controls for SI38. No Wilson simulation."""
from itertools import product
from math import exp, log, pi, sqrt
import numpy as np

x=np.asarray(list(product((-1.,1.),repeat=3)))
m=4
beta=1.7
M=np.exp(0.17*x[:,0]*x[:,1]-0.2*x[:,1]*x[:,2]+0.08*x[:,0])
T=M[:,None]*np.exp(beta*(x@x.T))*M[None,:]
rho,Q=np.linalg.eigh(T)
psi=np.abs(Q[:,-1])
mu=psi**2
R=T*(psi[None,:]/psi[:,None])/rho[-1]
assert np.allclose(R.sum(1),1) and np.allclose(mu@R,mu)
u=5
U=np.linalg.matrix_power(R,u)
Z=np.trace(U@U)
h=np.exp(1.1*x[:,0]+.6*x[:,1]-.3*x[:,2])
f=R@h
y=U@f
b=mu@h**2
s=mu@f**2
c=mu@y**2
J=mu[:,None]*f[:,None]*U*y[None,:]/c
muY=mu*y**2/c
ref=(mu*f**2/s)[:,None]*muY[None,:]
assert np.allclose(J.sum(0),muY)
assert abs((J**2/ref).sum()-s*Z/c)<1e-10
symmetric=mu[:,None]*f[:,None]*U*f[None,:]
symmetric/=symmetric.sum()
assert np.max(abs(symmetric.sum(0)-muY))>1e-8
eps=.52
k=.55
F=np.sin(k*x)*exp(-m*k*k/(2*beta))
signs=x.copy()
prob=np.prod((1+eps*F[:,None,:]*signs[None,:,:])/2,axis=-1)
joint=prob.T@J
info=np.sum(joint*np.log(joint/(joint.sum(1)[:,None]*muY[None,:])))
assert info<=log(s*Z/c)+1e-12
cost=0.
v=eps**2/(m*(1-eps**2))
for i in range(3):
    mask=np.all(signs[:,None,:i]==signs[None,:,:i],axis=2)
    pr=prob@mask.T
    coeff=((J.sum(1)*F[:,i])@pr)/(J.sum(1)@pr)
    P=prob@coeff
    A=F[:,i]-P
    residual=signs[:,i]-eps*coeff
    pinsker=np.sum((residual@joint)**2/muY)
    check=eps**2*mu@((U@(f*A))**2)/c
    assert abs(pinsker-check)<1e-12
    cost+=check
    z=P*f
    inv=(mu*z)@(np.linalg.solve(R,z)-z)
    assert inv<=b-s+b*v+1e-12

assert cost<=2*info+1e-12
# Constant predictor 1 has exactly zero estimator noise.
inv_const=(mu*f)@(np.linalg.solve(R,f)-f)
assert 1e-9<inv_const<=b-s+1e-10
print('finite crossing, asymmetric tilt, inverse charge and sign chain passed')
# A tiny lowest component overtakes all the others at long waits.
E=np.array([0.,.003,.01,.2])
g=np.array([1.e-10,1.e-5,.3,1.])
g/=np.linalg.norm(g)
waits=np.r_[0.,np.geomspace(.001,1.e5,501)]
V=np.exp(-np.outer(waits,E))*g
z=np.sum(V**2,axis=1)
V/=np.sqrt(z[:,None])
dist=2*(1-V@V.T)
assert np.all(dist<=abs(np.log(z[:,None]/z[None,:]))+1e-12)
assert V[0,0]**2<1.e-19 and V[-1,0]**2>.99
eta=.09
bins=np.floor(-4*np.log(z)/eta).astype(int)
for key in set(bins):
    a=np.flatnonzero(bins==key)
    assert np.max(dist[np.ix_(a,a)])<=eta/4+1e-12
assert len(set(bins))<=1+4*log(1/g[0]**2)/eta
print('wait cover and late takeover passed')
# Oscillators in a positive octant. Compare the same grid, excluding zero.
counts=[]
upper=[]
for L in (512.,1024.,2048.,4096.):
    p=np.arange(1,int(L)+1)*2*pi/L
    t=10*log(L)
    counts.append(int(np.count_nonzero(p<=1/(sqrt(3)*t)))**3)
    # sqrt(1+|p|^2)>=(1+|p|_1)/2 by Cauchy
    upper.append(exp(-t/2)/(exp(pi*t/L)-1)**3/(1-exp(-t)))
assert counts[-1]>counts[0] and upper[-1]<upper[0]
print('gapped and massless oscillator comparisons passed')
