from ZilchForcing import *
from ZQTest import U4
def bcoeff():
 # Average n_k f(n) π_B B(n)C(0)
 L=np.einsum('pquv,kduv->pqkd',-K0,U4)
 A=np.zeros((4,4,4,4,nc,9))
 # B current ab; n_k; x_d
 for i,ind in enumerate(range(nc)):
  for p,q in [pair[ind],pair[ind][::-1]]:
   for tup,mat in cubic():
    for h,r0 in enumerate(tup):
     if not np.any(K0[p,r0]):continue
     z=tup.copy();z[h]=q
     A[:,:,:,:,i,:]+=np.einsum('ab,kd,z->abkdz',mat,L[r0,p],out(z))
 T=np.zeros((4,4,4,len(Y),len(X),9))
 for i,ind in enumerate(Y):
  for j,jnd in enumerate(X):
   for p,q in [pair[ind],pair[ind][::-1]]:
    for u,s in [pair[jnd],pair[jnd][::-1]]:
     if not K0[p,u,0,0]:continue
     for tup,mat in cubic():
      for h,r0 in enumerate(tup):
       z=tup.copy();z[h]=s
       # \int f(x) K(x-e) = - n_0 \int ... at infinity
       T[:,:,:,i,j,:]-=np.einsum('ab,d,z->abdz',mat,L[r0,q,0]*(-K0[p,u,0,0]),out(z))
 A5=OPE5()[Y][:,X]
 B=-np.einsum('ijt,abtdz->abdijz',A5[:,:,:84],A.transpose(0,1,2,4,3,5).reshape(4,4,84,4,9))
 return B,T
def force2():
 F=forces()
 B,T=bcoeff()
 for i,j in [(1,2),(1,3),(2,3)]:
  G=rot(i,j)
  for v in range(4):
   F[str(v)+str(i)+str(j)]+=np.einsum('bd,bdijz->ijz',G,B[v]-T[v])
 return F
def test(A,F):
 from fractions import Fraction as Fr
 for k in ['012','112','312','012 112 312','012 112 312 divT divZ m']:
  B=combine({a:A[a] for a in k.split()})
  y=np.concatenate([F[t].ravel() for t in k.split()])
  z=np.linalg.lstsq(B.T,y,rcond=1.e-9)[0]
  print(k,np.linalg.norm(B.T@z-y),z[-2:])
 print({k:str(Fr(float(v)).limit_denominator(300)) for k,v in zip(K,z)})
if __name__=='__main__':
 test(homogeneous(),force2())
