# Floating point guides only. K2222 star derivatives by Gaussian decoupling.
from scipy.special import iv, roots_genlaguerre,roots_chebyu
import numpy as np
from functools import lru_cache
def h(z,n=0): return (n+1)*2*iv(n+1,z)/z
def tests(b,k=1):
 x,w=roots_genlaguerre(64,1.)
 r=np.sqrt(2*b*x); t,v=roots_chebyu(64); v=v*2/np.pi
 l=np.sqrt(2+2*t); y=r[:,None]*l[None,:]
 N=16
 A=np.array([h(r,n)*np.exp(-b/2) for n in range(N)])
 B=np.array([(h(y,n)*np.exp(-b*l**2/2)*v*np.sin((n+1)*np.arccos(l/2))/np.sqrt(1-(l/2)**2)).sum(axis=1)/(n+1) for n in range(N)])
 C=np.array([(-1.)**(n+k)*h(b)*sum(h(b,j) for j in range(abs(n-k),n+k+1,2))/(n+1) for n in range(N)])
 def parts(M):
  return [((M>>i)&3).bit_count() for i in [0,2,4,6]]
 def calc(M,mark=False):
  a=parts(M); q=sum(a)
  edges=q*(q-1)//2-a.count(2)
  factors=[(B if e==2 else A) for e in a if e]
  if not mark:
   return np.dot(w,np.prod([f[0] for f in factors],axis=0) * np.ones_like(w))/h(b)**edges
  return np.dot(w,np.sum(C[:,None]*factors[0]*factors[1],axis=0)*np.prod([f[0] for f in factors[2:]],axis=0))/h(b)**edges
 @lru_cache(None)
 def z(M):return calc(M)
 @lru_cache(None)
 def connected(M):
  return calc(M, True)-sum(connected(m)*z(M^m) for m in range(M) if (m&M)==m and (m&5)==5)
 ac=sum(connected(m) for m in range(256) if m&5==5)
 print('%.4f n%d Z%.6f all %.6f connected %.6f simple %.6f m(85)%.6f'%(b,k,z(255),calc(255,True),ac,2*sum(d*(h(b,1)/h(b)/2)**(i+2) for i,d in enumerate((4,17,60,160,280,248))),h(b,k)*h(.85)/h(b)/h(.85,k)))
for b in (.55,.60,.64,.65,.66,.67,.68,.70,.72,.74,.78,.8):
 tests(b)
for k in (2,3,4): tests(.68,k)
