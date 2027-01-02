from YRep import *
# output spaces. dual st4 above for [4,2] is tensor STF matrix times one vector.
def hdual(target):
 if target==0: # scalar
  return [(0,1,np.ones(1))],lambda G:np.zeros((1,1))
 if target in [1,3]: # [2,0], [6,0]
  if target==3:S=H3[5:];sub=i3
  else:S=np.eye(3);sub=[(i,) for i in range(3)]
  def rotP(G):
   M=sum(apply(S,Frot(G)[:3,:3],l) for l in range(1,target+1))
   return np.stack([M[(slice(None),)+i] for i in sub],1)
  return [(target,1,S)],rotP
 if target==22: # [2,2]
  Hx=spin(np.eye(9).reshape(9,3,3))
  return [(l,1,V) for l,V in enumerate(Hx)],lambda G:-bRot(G)
 if target==42: # [4,2] components
  S=np.zeros((15,3,3,3))
  for i in range(5):
   for j in range(3):S[3*i+j,:,:,j]=H2[i]
  def rotP(G):
   M=apply(S,Frot(G)[:3,:3],1)+apply(S,Frot(G)[:3,:3],2)+apply(S,Frot(G)[3:,3:],3)
   return np.stack([M[:,i,j,k] for i,j in i2 for k in range(3)],1)
  T=np.einsum('piji->pj',S)
  U=np.einsum('ijk,pilk->pjl',E,S)
  U=(U+U.swapaxes(1,2))/2
  V=(S+S.transpose(0,2,3,1)+S.transpose(0,3,1,2))/3
  Z0=np.einsum('ij,pnnk->pijk',I,V)
  V=V-(Z0+Z0.transpose(0,2,3,1)+Z0.transpose(0,3,1,2))/5
  return [(1,1,T),(2,1,U),(3,1,V)],rotP
def cups(target):
 Ht,G=hdual(target)
 eK={};jK={}
 for i,j,k in product(range(7),range(7),range(len(Ht))):
  if i>j:continue
  D=contract(A2[i],A2[j],Ht[k])
  if D is None:continue
  D=D+D.swapaxes(0,1)
  if np.linalg.norm(D)<1.e-8:continue
  eK['E'+str(i)+str(j)+str(k)]=D
 for i,j,k in product(range(4),range(7),range(len(Ht))):
  D=contract(H0[i],A2[j],Ht[k])
  if D is None:continue
  jK['J'+str(i)+str(j)+str(k)]=D
 return G,eK,jK
def ddOP(T,l,AX,G):
 def d(R):
  return -(apply(T,AX(R),T.ndim-3)+apply(T,cRot(R),T.ndim-2)-apply(T,G(R),T.ndim-1))
 return np.stack([-l*T]+[d(rot(0,i)) for i in range(1,4)],1)
def gcol(G,ek,jk,O=0):
 K=list(ek)+list(jk)
 p=len(K)+O;h=next(iter(jk.values())).shape[-1]
 X=np.zeros((p,nc,nc,h));X[:len(ek)]=np.stack(list(ek.values()))
 J=np.zeros((p,nz,nc,h));J[len(ek):len(K)]=np.stack(list(jk.values()))
 DX=ddOP(X,2,cRot,G);DJ=ddOP(J,3,zRot,G)
 Z=np.concatenate([DX.reshape(p,nc*4,nc,h),J],axis=1)
 out=[divT(DX),divZ(DJ),tdiv(DJ)]
 for v in [0,3]:
  P=np.einsum('ij,rjkn->rikn',doQ(v=v),Z,optimize=True)
  out.append(P-P.swapaxes(1,2))
 return K,out
def split(eK,jK,block):
 if block==1:
  ex=lambda k: k[1]<'4' and k[2]>='4'
  jx=lambda k: k[2]<'4'
 else:
  ex=lambda k:(k[1]<'4')==(k[2]<'4')
  jx=lambda k:k[2]>='4'
 return {k:v for k,v in eK.items() if ex(k)},{k:v for k,v in jK.items() if jx(k)}
def gproj(B,A):
 # B unknowns, x n^2 x outputs. remove arbitrary A5 contribution
 r=B.shape[0]
 A=A.reshape(nc*nc,-1)
 V,S,U=np.linalg.svd(A,full_matrices=False)
 W=V[:,S>1.e-8]
 X=B.transpose(0,3,1,2).reshape(-1,nc*nc)
 Y=X-X@W@W.T
 return Y.reshape(r,-1)
def test(target):
 G,eK,jK=cups(target)
 A5=OPE5()
 T=A5-A5.transpose(1,0,2)
 for b in [1,2]:
  e,j=split(eK,jK,b)
  KS,out=gcol(G,e,j)
  r=len(KS)
  L=[t.reshape(r,-1) for t in out[:3]]
  U=[gproj(t,T) for t in out[3:]]
  M=np.concatenate(L+U,axis=1)
  Q,S,V=np.linalg.svd(M[:,np.linalg.norm(M,axis=0)>1.e-8],full_matrices=False)
  rank=int((S>1.e-8).sum())
  print('target',target,'block',b,'len',r,'rank',rank)
  if rank<r:print('null',[(k,round(float(np.linalg.norm(Q[i,rank:])),3)) for i,k in enumerate(KS) if np.linalg.norm(Q[i,rank:])>1.e-8])
if __name__=='__main__':
 for t in [0,1,3,22,42]:test(t)
