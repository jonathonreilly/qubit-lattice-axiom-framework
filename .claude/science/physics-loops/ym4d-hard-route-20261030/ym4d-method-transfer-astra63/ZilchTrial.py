import numpy as np
from itertools import product
I=np.eye(3)
E=np.array([np.cross(I[k],I) for k in range(3)])
assert E[0,1,2]==1
pairs=[(i,j) for i in range(3) for j in range(i,3)]
def build(s=1,k=2):
 def deriv(G):
  U= s*I*np.trace(G[0])/4-s*G[0]/2
  w=np.einsum("aik,ikb->ab",E,G[1:])
  U+=(w+w.T)/4+np.einsum("ilk,jjk->il",E,G[1:])/4
  X=G[1:]/2+np.einsum("abl,il->iab",E,U)
  out=X[:,k,:]+X[:,k,:].T-G[1+k]
  return out
 D=np.zeros([3,3,4,3,3])
 for j,i,l in product(range(4),range(3),range(3)):
  G=np.zeros((4,3,3))
  G[j,i,l]+=0.5
  G[j,l,i]+=0.5
  D[:,:,j,i,l]=deriv(G)
 return D
def evt(r,s,kind):
 t=r[0]
 x=r[1:]
 X=np.einsum('iaj,a->ij',E,x)
 B=t*t+x@x
 if kind=='K':return s*X/B**2
 if kind=='I':return I/B**2
 if kind=='free':return -((t*t-x@x)*I+2*np.outer(x,x)+2*s*t*X)/B**3
 raise ValueError()
def symmetrize(H):
 for i in (0,2,4):
  H=(H+H.swapaxes(i,i+1))/2
 return H
def read(pts,kind):
 m=evt(pts[0]-pts[1],1,kind)
 n=evt(pts[1]-pts[2],1,'free')
 p=evt(pts[2]-pts[0],-1,'free')
 return symmetrize(np.einsum('bc,de,fa->abcdef',m,n,p))
def differentiate(pts,fn=read,kind='K',k=2):
 G=0
 Y=[]
 for l in range(3):
  D=build(-1 if l==2 else 1,k)
  M=[]
  for j in range(4):
   delta=np.zeros(pts.shape,dtype=complex)
   delta[l,j]=1j*1e-6
   M.append(fn(pts+delta,kind).imag*1e6)
  Y.append(np.array(M))
  a,b=2*l,2*l+1
  B=np.tensordot(D,M,axes=([2,3,4],[0,1+a,1+b]))
  G=G+np.moveaxis(B,(0,1),(a,b))
 return G,np.array(Y)
if __name__=="__main__":
 for pts in [np.array([[0,0,0,0],[1,0,0,1],[0,0,0,1]]),np.array([[0,0,0,0],[2,0,0,1],[0,0,0,1]])]:
  for kind in ['K','I']:
   G,Y=differentiate(pts,kind=kind)
   print(kind,np.max(np.abs(G)),np.max(np.abs(Y)),np.max(np.abs(Y.sum(0))))
   for p in product(pairs,repeat=3):
    j=sum(p,())
    if np.abs(G[j])>.9*np.max(np.abs(G)):
     print(p,round(G[j],10))
