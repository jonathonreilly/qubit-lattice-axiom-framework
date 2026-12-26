"""Finite conditional row and tensor checks for RD199. Python 3 and NumPy."""
from itertools import product
from math import log
import numpy as np

def entropy(p):
    p = p[p>0]
    return -p @ np.log(p)

def info(p, u, y, given=()):
    def h(*axes):
        return entropy(p.sum(axis=tuple(i for i in range(p.ndim) if i not in axes)))
    return h(u,*given)+h(y,*given)-h(*given)-h(u,y,*given)

# X,V,U,Y,W. All kernels in row probability coordinates.
pi=np.array([.13,.32,.55])
rho=.91
r,t,a,b=4,3,2,1
j=r+t
def K(n):
    return 1 + rho**n*(np.diag(1/pi)-1)
def M(n):
    return K(n)*pi
Z=1+2*rho**(2*j)
P=np.einsum("xv,vu,uy,yx->xvuy",M(r-a),M(a),M(t),M(j))/Z
T=np.sqrt(pi[:,None]/pi[None,:])*M(1)
Q=np.einsum("xv,vu,uy,yx->xvuy",*(np.linalg.matrix_power(T,n)
                                  for n in (r-a,a,t,j)))/np.trace(np.linalg.matrix_power(T,2*j))
np.testing.assert_allclose(P,Q)
assert abs(P.sum()-1)<1e-12
def augmented(l):
    channel=M(l)[None,:,:]*M(j+t-l).T[:,None,:]/M(j+t).T[:,:,None]
    np.testing.assert_allclose(channel.sum(axis=-1),1.)
    return P[...,None]*channel[:,None,:,None,:]
def c(n):
    return (M(n)*M(2*j-n).T*np.log(K(n))).sum()/Z
Q0=info(P,2,3,(0,))
Qa=info(P,2,3,(0,1))
assert abs(Qa-c(t)+c(t+a)+c(t+j)-c(t+j+a))<1e-12
A=augmented(t)
R=info(A,2,3,(0,4))
assert abs(Q0-info(A,3,4,(0,))-R)<1e-12
B=augmented(b)
Rab=info(B,2,3,(0,1,4))
assert 0<Rab<min(R,Qa) and R<Q0
assert abs(Rab-Qa+info(B,3,4,(0,1)))<1e-12
# A nontrivial prefix. Compare the posterior mean after actual averaging
# with the projected residual on the enlarged experiment, term by term.
f=np.array([[.82,.21,-.34],[-.54,.06,.81]])
posterior_cost=0.
for i in range(2):
    field=np.zeros((3,3,3))
    proj=np.zeros((3,3))
    for pre in product((-1,1),repeat=i):
        w=np.prod([(1+f[k]*v)/2 for k,v in enumerate(pre)],axis=0) if i else np.ones(3)
        d=(A*(w*f[i])[None,None,:,None,None]).sum(axis=(1,2,3))/(A*w[None,None,:,None,None]).sum(axis=(1,2,3))
        g=w[None,None,:,None,None]*(f[i][None,None,:,None,None]-d[:,None,None,None,:])
        proj+=(A*g).sum(axis=(1,2,4))
        field+=(A*g).sum(axis=(3,4))/P.sum(axis=3)
    direct=(P*field[:,:,:,None]).sum(axis=(1,2))
    np.testing.assert_allclose(proj,direct,atol=1.e-15)
    posterior_cost+=(proj**2/P.sum(axis=(1,2))).sum()
assert 0<posterior_cost<2*R

N,p=100,.45
channel=np.zeros((N,N+1))
channel[:,0]=(1-p)/N
channel[:,1:]=np.eye(N)*p/N
def cost(L):
    replicas=L[:,:,None]*L[:,None,:]/L.sum(axis=1)[:,None,None]
    return info(replicas,0,1,(2,))
assert abs(cost(channel)-p*(1-p)*log(N))<1e-12
assert cost(channel.T)<=entropy(np.array([p,1-p]))
assert cost(channel)>1.5*cost(channel.T)
print("erasure costs",cost(channel),cost(channel.T))
print('RD199 redraw, two orientations, mixed prices and posterior residual passed')
