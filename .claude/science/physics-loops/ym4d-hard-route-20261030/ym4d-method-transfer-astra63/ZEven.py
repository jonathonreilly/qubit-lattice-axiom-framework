from ZilchSystem import *
from ZilchSystem import eK as eKx,jK as jKx, K as Kx
eK=[k for k in eMap if k not in eKx]
jK=[k for k in jMap if k not in jKx]
mK=['t','z']
K=eK+jK+mK
r=len(K)
def assemble(m,cols): 
 q=np.zeros((r,)+m.shape[1:]);q[[K.index(i) for i in cols]]=m;return q
def Ek():
 return assemble(np.array([eMap[k] for k in eK]),eK)
def Jk():
 return assemble(np.array([jMap[k] for k in jK]),jK)
def Mm(v,w):
 return assemble(M(v,w)[2:],['t'])
def Mzm(v,G):
 return assemble(MZ(v,G)[None,:,:],['z'])
def rep(EE,JJ,mm):
 A5=OPE5()
 R=np.concatenate([EE.reshape((r,4*nc,nc,9)),JJ],axis=1)
 Cset={}
 for i,j in [(1,2),(1,3),(2,3)]:
  G=rot(i,j)
  for v in range(4):
   Q=Q1(v,G)
   O=np.stack([sum(G[k,u]*mm(v,k) for k in range(4)) for u in range(4)],1)
   O=np.concatenate([O.reshape(r,84,9),Mzm(v,G)],axis=1)
   L=np.einsum('pq,rqtz->rptz',Q,R)
   L=L-L.swapaxes(1,2)
   W=L-np.einsum('pth,rhz->rptz',A5,O)
   Cset[str(v)+str(i)+str(j)]=W
 return Cset
def mtests(J,mm):
 w=np.array([(1. if i==j else 2.) for i,j in pair])
 G=np.zeros(r)
 for v,y in product(range(4),repeat=2):
  ZG=np.einsum('i,ripz->rpz',Zext[0,v,y],J)
  G+=np.einsum('pz,p,rpz->r',M(v,y)[2],w,ZG-mm(v,y))
 return G
def homogeneous(): 
 ET=Ek();JT=Jk()
 dE=grad(ET,2,cRot)
 dJ=grad(JT,3,zRot)
 A=rep(dE,JT,Mm)
 A.update(dict(divT=np.einsum('vbc,rvcdz->rbdz',stress,dE),divZ=np.einsum('vbcx,rvxdz->rbcdz',Zext,dJ),tdiv=np.einsum('vbc,rvdcz->rbdz',stress,dJ),m=mtests(JT,Mm),t=np.eye(r)[-2]))
 return A
def combine(A):
 return np.concatenate([W.reshape(r,-1) for W in A.values()],axis=1)
def report(A,n=True):
 B=combine(A)
 B=B[:,np.linalg.norm(B,axis=0)>1.e-8]
 U,S,V=np.linalg.svd(B,full_matrices=False)
 m=(S>1.e-8).sum().item()
 print(B.shape,m,'m null',np.linalg.norm(U[-2:,m:],axis=1))
 if n:
  print('smallest',S[-4:])
  for i,k in enumerate(K):
   z=U[i,m:]
   if np.linalg.norm(z)>1.e-8:print(k,np.round(z,4))
if __name__=='__main__':
 print(K)
 A=homogeneous()
 for k in ["012","112","312","012 112","012 112 312","012 divT divZ tdiv m t","012 112 312 divT divZ tdiv m t"]:
  print(k)
  report({s:A[s] for s in k.split()},'m' in k)
 report(A)
