#!/usr/bin/env python3
import math
import numpy as np
rng=np.random.default_rng(26)
def norm(x):return x/x.sum()
def kl(p,q):return np.sum(p*np.log(p/q))
# Joint law of two records with correlated selected centers, compare shared reference.
W=norm(rng.random((3,3)))
rho=np.array([[.3,.7],[.45,.55],[.6,.4]])
eps=.15
J=np.empty((3,2,3,2))
for i in range(3):
 for j in range(3):
  base=np.outer(rho[i],rho[j])
  p=norm(base*np.exp(rng.uniform(-eps/2,eps/2,size=(2,2))))
  assert np.max(abs(np.log(p/base)))<=eps+1e-12
  J[i,:,j,:]=W[i,j]*p
U=J.sum((2,3))[:,:,None,None]*J.sum((0,1))[None,None,:,:]
UW=U.sum((1,3)); JW=J.sum((1,3))
total=kl(U,J); coarse=kl(UW,JW)
cond=sum(UW[i,j]*kl(U[i,:,j,:]/UW[i,j],J[i,:,j,:]/JW[i,j]) for i in range(3) for j in range(3))
assert abs(total-coarse-cond)<1e-12
assert 0<=cond<=4*eps+1e-12
assert kl(U.sum((0,2)),J.sum((0,2)))<=total+1e-12
print('conditional chain rule, likelihood ratio budget and endpoint data processing pass')
for x in [1e-2,1e-6,1e-12]:
 W=np.array([[1-x,x],[x,1-x]])/2
 S=np.ones((2,2))/4
 J=W[:,None,:,None]*np.ones((1,2,1,2))/4
 U=np.ones_like(J)/16
 assert abs(kl(U,J)-kl(S,W))<1e-12
 print(f'hidden phase switching={x:.0e}, residual KL={kl(S,W):.6g}, conditional loss=0')
for beta in [100,1000,10000]:
 logk=3*beta; Q=2
 M=2*math.ceil(1+(math.log(8*beta)+logk+Q*beta)/math.log(4))
 assert math.log(8*beta)+logk-(M/2-1)*math.log(4)<=-Q*beta+1e-10
 print(f'beta={beta}, log k={logk}, M={M}, log conditional epsilon≤{-Q*beta}')
print('AE26 finite diagnostics passed; no physical entropy bound inferred.')
