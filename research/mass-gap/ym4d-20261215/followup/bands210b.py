"""PB210b: masked path and directed exits. Python 3 and NumPy."""
import numpy as np
from math import exp, log, sqrt
from itertools import product

def kl(x, y):
    mask=x>0
    return (x[mask]*np.log(x[mask]/y[mask])).sum()

pi=np.array([.2,.3,.5])
P=.5*(np.eye(3)+pi[None,:])
seq=list(product(range(3),repeat=2))
base=np.array([[pi[b]*P[b,a]*P[a,c]*P[c,d] for c,d in seq] for a,b in seq])
assert abs(base.sum()-1)<1e-12 and np.allclose(base,base.T)
m=base.sum(axis=1)
z=np.array([[(a==0)/sqrt(.2),(a==1 and b==2)/sqrt(.3*.25)] for a,b in seq])/sqrt(2)
assert np.allclose(z.T@(m[:,None]*z),np.eye(2)/2)
F=np.linalg.norm(z,axis=1)
mask=np.array([b!=0 for a,b in seq])
L=1/sqrt(.15)
assert np.all(F*mask<=L+1e-12)
num=base*abs(z@z.T)*mask[None,:]*mask[:,None]
Z=num.sum()
Q=num/Z
q=Q.sum(axis=1)
outer=q.reshape(3,3).sum(axis=0)
cost=kl(Q,base)-kl(outer,pi)
assert 0<=cost<=log(L*L/Z)
S=m*F**2
info=kl(Q,np.outer(q,q))
assert info < log(2) <= info+2*kl(q,S)
assert kl(outer,pi)>.3 and abs(Z-.12925)<1e-12
print("mask mass, initial cost, edge cost, observed information",Z,kl(outer,pi),cost,info)
for r in [3,30,300]:
    a=1/r**2
    p=np.array([1-a]+[a/r]*r)
    rate=.8
    P=exp(-rate)*np.eye(len(p))+(1-exp(-rate))*p[None,:]
    z=np.zeros((len(p),len(p)))
    z[1:,0]=1/np.sqrt(r*p[1:]*P[1:,0])
    A=z*P
    C=z*P.T
    u=P[1,1]*P[1,0]
    assert abs(sum(p[i]*P[i,i]*A[i,0]**2 for i in range(1,len(p)))-u)<1e-10
    assert abs(p[0]*P[0,0]*np.sum(C[1:,0]**2)-P[0,0]*P[0,1])<1e-10
    print("rank, radial norm on exits, forward return",r,z[1,0],u)
