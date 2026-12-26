from ZBdry import *
import ZilchForcing as ZF
def combo():
 A=homogeneous();F=forces()
 A0=K0
 u=np.einsum('pqd,rst->pqrsdt',A0[:,:,:,0],A0[:,:,0,:1])[...,0]
 v=u-u.transpose(2,3,0,1,4)
 ZF.L=v/16
 H=forces()
 B,T=bcoeff()
 for i,j in [(1,2),(1,3),(2,3)]:
  G=rot(i,j)
  for v in range(4):
   k=str(v)+str(i)+str(j)
   F[k]=np.stack([F[k],H[k],np.einsum('bd,bdijz->ijz',G,B[v]),-np.einsum('bd,bdijz->ijz',G,T[v]),np.zeros_like(F[k])])
 for k in ['divT','divZ','m']:
  F[k]=np.stack([np.zeros_like(F[k])]*4+[F[k]])
 return A,F
if __name__=='__main__':
 A,F=combo()
 for k in ['012','112','312','012 112 312','012 112 312 divT divZ m']:
  B=combine({a:A[a] for a in k.split()})
  y=np.concatenate([F[t].reshape(5,-1) for t in k.split()],axis=1).T
  z=np.linalg.lstsq(B.T,y,rcond=1.e-9)[0]
  D=B.T@z-y; U,S,V=np.linalg.svd(D,full_matrices=False)
  print(k,np.round(S,5))
  print('null',np.round(V[S<1.e-8],4))
  print('m',np.round(z[-2:],4))
