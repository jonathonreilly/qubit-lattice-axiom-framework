from ZilchForcing import *
A=homogeneous();F=forces()
for k in ['012','112','312','divZ']:
 V=A[k];f=F[k]
 q=np.argmax((np.linalg.norm(V,axis=0)<1.e-8)*abs(f))
 print(k,f.ravel()[q],np.unravel_index(q,f.shape))
 if k=='divZ':continue
 R=rot(1,2)
 def act(Q):return apply(Q,cRot(R)[Y][:,Y],-3)+apply(Q,cRot(R)[X][:,X],-2)+apply(Q,bRot(R),-1)
 dv=act(V);df=act(f)
 if k[0]=='1':
  dv+=A['212'];df+=F['212']
 print('rot',np.max(abs(dv)),np.max(abs(df)))
for k in ['012','112','312']:
 B=A[k].reshape(r,-1)
 y=F[k].ravel()
 z=np.linalg.lstsq(B.T,y,rcond=1.e-9)[0]
 dif=(B.T@z-y).reshape(F[k].shape)
 print(k,'solution',z[-2:])
 for idx in list(np.argwhere(abs(dif)>0.05))[:16]:
  e,i,b=idx;print(pair[Y[e]],pair[X[i]],(b//3,b%3),dif[tuple(idx)],F[k][tuple(idx)])
print('subs')
for k in ['012','112','312']:
 for i in X:
  B=A[k][:,:,X.index(i)].reshape(r,-1)
  y=F[k][:,X.index(i)].ravel()
  z=np.linalg.lstsq(B.T,y,rcond=1.e-9)[0]
  print(k,pair[i],np.linalg.norm(B.T@z-y),z[-2:])
