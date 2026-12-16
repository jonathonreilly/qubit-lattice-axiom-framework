#!/usr/bin/env python3
"""Finite diagnostics of AG26 constants and conditional Markov comparison."""
import math
import numpy as np
b=.8
r=.5**.5
assert 3.9+2*(r-.05)-6/60>5
assert 3.9+r-.05-1-6/60>3
assert 2*(2/5)<=b and 2/3<b
assert math.asin(2/3.9)<math.pi/5
assert 2*(12/200)/3.9<.05
c1=1.9*(math.cos(math.pi/40)-math.cos(math.pi/20))
assert c1>0
for beta in (100,1000,10000):
 q=2+math.ceil(math.log(128*beta)/-math.log(b))
 m=2*q+1
 assert 8*beta*b**(q-1)<1/16
 # Discrete influence envelope with fixed end cost, no actual field approximation.
 d=np.full(m,2.)
 for _ in range(10*m):
  d[1:-1]=.4*(d[:-2]+d[2:])
 assert d[q]<=2*b**q+1e-12
 ell=m+1
 for logk in (math.log(2),3*beta):
  M=2*math.ceil(1+max(math.log(2),math.log(16*beta)+logk)/math.log(4))
  eps=8*beta*math.exp(logk-(M/2-1)*math.log(4))
  assert eps<=.5+1e-10
  print(f'beta={beta}, log k={logk:.3g}, run={ell}, L={M*ell}, message_eps={eps:.5g}')
# Algebra of Markov endpoint conditional mixture: two disparate right endpoint laws,
# but all fixed-endpoint center laws are close, and downstream conditional b|c is same.
rng=np.random.default_rng(26)
base=np.array([.2,.3,.5]); K=np.array([base,base+[.02,-.01,-.01],base+[-.01,.02,-.01]])
F=rng.random((3,5));F/=F.sum(1)[:,None]
# Future right endpoint weight, test exact factorization across arbitrary left rows.
for _ in range(8):
 w=np.exp(rng.normal(size=5)*2); P=K@(F*w); P/=P.sum(1)[:,None]
 H=K[:, :,None]*F[None,:,:]*w[None,None,:]
 H/=H.sum((1,2))[:,None,None]
 center=H.sum(2); down=F*w;down/=down.sum(1)[:,None]
 assert np.max(abs(P-center@down))<1e-12
 def diam(M): return max(abs(x-y).sum()/2 for x in M for y in M)
 assert diam(P)<=diam(center)+1e-12
print('AG26 convexity/marker constants, influence envelope and conditional mixture checks passed.')
