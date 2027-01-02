from ZilchAng import *
def WT(G):
 R=Frot(G)[:3,:3]
 return np.kron(I,R)+np.kron(R,I)
def invW(T,G):
 return apply(T,zRot(G),T.ndim-3)+apply(T,bRot(G),T.ndim-2)+apply(T,WT(G),T.ndim-1)
def spaces(c):
 p=(c,1,spin(np.eye(9).reshape(9,3,3))[c])
 return {str(a)+str(b):contract((a,1,X0),(b,1,Y0),p) for a,_,X0 in H for b,_,Y0 in B if max(a,b,c)*2<=a+b+c}
def divT(k):
 return np.einsum('vbij,rvzijp->rzbp',tmap,k.reshape(len(k),4,nz,3,3,9))
def divZ(k):
 return np.einsum('vbcx,rvxdz->rbcdz',Zext,k)
def get(c,d=5):
 M=spaces(c)
 V=np.stack(list(M.values()))
 dc=np.stack([-d*V]+[-invW(V,rot(0,i)) for i in range(1,4)],1)
 return list(M),dc,divT(dc).reshape(len(V),-1),divZ(dc).reshape(len(V),-1)
def rank(c,d):
 L,K,U,V=get(c,d)
 rank=lambda u:np.linalg.matrix_rank(u)
 W=np.c_[U,V]
 print(c,d,L,rank(U),rank(V),rank(W),'left independent',rank(U)+rank(V)-rank(W))
 if d==5:
  print(np.round(np.linalg.svd(W,full_matrices=False)[0][:,rank(W):].T,5))
if __name__=='__main__':
 for c,d in product([0,2],[3,4,5,6,7]):rank(c,d)
