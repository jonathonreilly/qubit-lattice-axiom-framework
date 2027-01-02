from ZilchForcing import *
A=homogeneous();F=forces()
def row(V,ax):return np.linalg.norm(V.reshape(r,-1),axis=1)
for k in ['012','112','312']:
 R=rot(1,2);V=A[k];f=F[k]
 def act(Q):return apply(Q,cRot(R)[Y][:,Y],-3)+apply(Q,cRot(R)[X][:,X],-2)+apply(Q,bRot(R),-1)
 dv=act(V)
 if k[0]=='1':dv+=A['212']
 print(k,{key:round(float(b),3) for b,key in zip(row(dv,None),K) if b>1.e-8})
 Dv=combine({'d':A['divT']})
 print('rem',np.linalg.norm((np.eye(r)-Dv@np.linalg.pinv(Dv))@dv.reshape(r,-1)))
for k in ['012','112','312','012 112 312']:
 BB=combine({a:A[a] for a in k.split()})
 dx=combine({'divT':A['divT']})
 y=np.concatenate([F[t].ravel() for t in k.split()])
 for div in [0,1]:
  B=np.c_[BB,div*dx]
  yy=np.r_[y,np.zeros(dx.shape[1])]
  z=np.linalg.lstsq(B.T,yy,rcond=1.e-9)[0]
  print(k,div,np.linalg.norm(B.T@z-yy),z[-2:])
print('is J m valid',np.sum(abs(mtests(Jk(),Mm)),axis=1))
for H0,rotor,AX in [(Z,Zext,zRot),(D1,None,None)]:
 if rotor is not None:
  for u,v in [(1,2),(0,1)]:
   G=rot(u,v)
   R=Frot(G)
   d=np.einsum('ia,ibk->abk',G,D)+np.einsum('bj,ajk->abk',R,D)
   dM=np.array([d[idx] for idx in id1])
   print('Max',np.max(abs(d-np.einsum('abj,jk->abk',D,dM))))
   RZ=np.kron(dM,np.eye(6))+np.kron(np.eye(16),R)
   print('Zrot',np.max(abs(Z@RZ-zRot(G)@Z)))
   print('D1rot',np.max(abs(D1@RZ-np.einsum('ia,ibk->abk',G,D1)-cRot(G)@D1)))
