from ZilchRep import *
def tf(X):
 return X-np.einsum('pii,ab->pab',X,I)/3
def spin(X,t=0):
 return [np.trace(X,axis1=1,axis2=2),np.einsum("iab,pab->pi",E,X)/2,tf((X+X.swapaxes(1,2))/2)]
def gen():
 X=np.zeros((nc,3,3));Y=X.copy();M=X.copy()
 for h,(i,j) in enumerate(pair):
  if i<3<=j:M[h,i,j-3]=1
  elif j<3:X[h,i,j]=1
  else:Y[h,i-3,j-3]=1
 def features(S,p,ix):
  return [(l*(-1)**0,p[l] if type(p)==list else p,S[l]) for l in ix]
 def fs(X,Y,M):
  A=features(spin(X+Y),1,[0,2])+features(spin(X-Y),-1,[0,2])
  return A+features(spin(M),[1,-1,1],[0,1,2])
 A=fs(X,Y,M)
 B=features(spin(np.eye(9).reshape(9,3,3)),[-1,1,-1],[0,1,2])
 z=np.zeros((nz,4,4,4))
 for h,tr in enumerate(zi):
  for k in it.permutations(tr):z[(h,)+k]+=1/6
 def st(X):
  n=X.shape[1]; v=np.einsum('paai->pi',X);L=np.einsum('ab,pc->pabc',np.eye(n),v)
  return X-(L+L.transpose(0,2,3,1)+L.transpose(0,3,1,2))/(n+2)
 z=st(z)
 H=[(0,-1,z[:,0,0,0]),(1,1,z[:,0,0,1:]),(2,-1,tf(z[:,0,1:,1:])),(3,1,st(z[:,1:,1:,1:]))]
 return A,B,H,spin(X),spin(Y),M,z
A,B,H,ap,am,mix,zTensor=gen()
def contract(X,Y,Z):
 a,s,XX=X;b,t,YY=Y;c,r,ZZ=Z
 if s*t*r!=1 or 2*max(a,b,c)>a+b+c:return None
 o=(a+b+c)%2
 d=(a+b-c-o)//2;e=(b+c-a-o)//2;f=(c+a-b-o)//2
 x='ij'[:d];y='kl'[:e];v='mn'[:f]
 seq=f'p{x}{v}'+('a' if o else '')+f',q{x}{y}'+('b' if o else '')+f',r{y}{v}'+('c' if o else '')+(',abc' if o else '')+'->pqr'
 return np.einsum(seq,XX,YY,ZZ,*([E] if o else []),optimize=True)
def tensor(X,Y,Z,eq):
 res={}
 for i,j,k in product(range(len(X)),range(len(Y)),range(len(Z))):
  if eq and i>j:continue
  T=contract(X[i],Y[j],Z[k])
  if T is None:continue
  if eq:T=T+T.swapaxes(0,1)
  if np.linalg.norm(T)<1e-8:continue
  res['%s%d%d%d'%('E' if eq else 'J',i,j,k)]=T
 return res
eMap=tensor(A,A,B,True)
jMap=tensor(H,A,B,False)
def M(v,y):
 f=tmap[v,y]/4
 tr=(ap[0]+am[0])[:,None,None]*f[None,:,:]
 W=np.einsum('iab,bc->iac',ap[2],f)+np.einsum('ab,ibc->iac',f,am[2])
 T=np.einsum('iap,jbq,kab,pq->kij',E,E,mix,f)
 return np.stack([tr,W,T],axis=0).reshape((3,nc,9))
em=np.zeros((4,4,4,4))
for p in it.permutations(range(4)):em[p]=(-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
def MZ(v,G):
 L=np.einsum('a,bk->kab',np.eye(4)[v],G)
 L=(L+L.swapaxes(1,2))/2
 return np.einsum('iakc,kab,zbcj,ijmn->zmn',em,L,zTensor,tmap,optimize=True).reshape(nz,9)
def apply(T,G,axis):
 return np.moveaxis(np.tensordot(G,T,axes=([1],[axis])),0,axis)
def inv(T,G,AX):
 return apply(T,AX(G),T.ndim-3)+apply(T,cRot(G),T.ndim-2)+apply(T,bRot(G),T.ndim-1)
if __name__=='__main__':
 for TT,AX in [(eMap,cRot),(jMap,zRot)]:
  T=np.array(list(TT.values()))
  print(len(TT),list(TT))
  print(np.linalg.matrix_rank(T.reshape(len(T),-1)),[np.max(np.abs(inv(T,rot(i,j),AX))) for i,j in [(1,2),(1,3),(2,3)]])
 print(np.max(np.abs(MZ(0,rot(1,2)))))
 print('check rot')
 for i,j in [(0,1),(1,2)]:
  G=rot(i,j)
  print(np.max(np.abs(cRot(G)[dd][:,dd]-bRot(G))))
  def trans(g):
   return np.einsum('iab,abj->ij',g[:0],g[:0])
  print(max(np.max(abs(apply(M(a,b),cRot(G),1)+apply(M(a,b),bRot(G),2)+sum(G[k,a]*M(k,b)+G[k,b]*M(a,k) for k in range(4)))) for a,b in product(range(4),repeat=2)))
