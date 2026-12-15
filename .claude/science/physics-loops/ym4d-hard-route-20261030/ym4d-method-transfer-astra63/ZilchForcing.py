from ZilchSystem import *
def Kmat():
 A=np.zeros((6,6,4,4))
 A[:3,3:]=np.moveaxis(tmap,(2,3),(0,1))
 A[3:,:3]=A[:3,3:].swapaxes(0,1)
 return A
K0=Kmat()
def integral():
 A=K0
 x=np.einsum('pqdi,rsit->pqrsdt',A[:,:,:,1:],A[:,:,1:,:1])[...,0]
 return (x-x.transpose(2,3,0,1,4))/16
L=integral()
def out(Z):
 i,j,k=Z
 if sum(u<3 for u in Z)==1:
  return out([(u+3)%6 for u in Z]).reshape(3,3).T.ravel()
 res=np.zeros((3,3))
 if sum(u<3 for u in Z)!=2:return res.ravel()
 if k<3:return out([j,k,i])
 res[:,k-3]=E[:,i,j]/2
 return res.ravel()
def cubic():
 for a,b,c in it.product(range(3),repeat=3):
  for sign in (0,1):
   tup=[(a+3*sign)%6,(b+3*sign)%6,(c+3*(1-sign))%6]
   mat=np.einsum('i,mni->mn',E[:,a,b],tmap[:,:,:,c] if not sign else tmap[:,:,c,:])/2
   if np.max(abs(mat))>0:yield tup,mat
def bsingle():
 res=np.zeros((4,4,len(X),9))
 for i,ind in enumerate(X):
  for p,q in [pair[ind],pair[ind][::-1]]:
   for tup,mat in cubic():
    for h,r0 in enumerate(tup):
     if K0[p,r0,0,0]==0:continue
     z=tup.copy();z[h]=q
     res[:,:,i,:]-=mat[:,:,None]*out(z)[None,None,:]*K0[p,r0,0,0]
 return res
def bcross():
 A=np.zeros((4,4,4,len(Y),len(X),9))
 for i,ind in enumerate(Y):
  for p,q in [pair[ind],pair[ind][::-1]]:
   for j,jnd in enumerate(X):
    for u,w in [pair[jnd],pair[jnd][::-1]]:
     for tup,mat in cubic():
      for h,k in it.permutations(range(3),2):
       z=tup.copy();z[h]=q;z[k]=w
       if not np.any(out(z)):continue
       x=L[tup[h],p,tup[k],u]
       if not np.any(x):continue
       A[:,:,:,i,j,:]+=np.einsum('ab,d,z->abdz',mat,x,out(z))
 return A
def forces():
 R=bcross()
 A={}
 for i,j in [(1,2),(1,3),(2,3)]:
  G=rot(i,j)
  for v in range(4):
   A[str(v)+str(i)+str(j)]=-np.einsum('bd,bdijz->ijz',G,R[v])
 A.update(divT=np.zeros((4,len(X),9)),divZ=bsingle(),m=np.zeros(2))
 return A
def solve():
 A=homogeneous();F=forces()
 B=combine(A)
 w=np.concatenate([F[k].ravel() for k in A])
 x=np.linalg.lstsq(B.T,w,rcond=1.e-9)[0]
 from fractions import Fraction as Fr
 print({k:str(Fr(float(v)).limit_denominator(3000)) for k,v in zip(K,x)})
 for k,v in A.items():
  a=v.reshape(r,-1).T;b=F[k].ravel()
  print(k,np.max(abs(a@x-b)),np.linalg.norm(b))
 for e in ['012','112','312','012 112','012 112 312','012 112 divZ','012 112 divZ divT']:
  a=combine({k:A[k] for k in e.split()})
  w=np.concatenate([F[k].ravel() for k in e.split()])
  x=np.linalg.lstsq(a.T,w,rcond=1.e-9)[0]
  print(e,np.linalg.norm(a.T@x-w),x[-2:])
if __name__=='__main__':
 solve()
