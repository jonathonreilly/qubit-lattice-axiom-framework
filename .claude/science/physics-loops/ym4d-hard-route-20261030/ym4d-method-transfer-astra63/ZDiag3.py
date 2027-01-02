import ZilchForcing as L0
from ZilchForcing import *
A=homogeneous()
A0=K0
u=np.einsum('pqd,rst->pqrsdt',A0[:,:,:,0],A0[:,:,0,:1])[...,0]
v=u-u.transpose(2,3,0,1,4)
FF=[]
for Lu in [L,v/16]:
 L0.L=Lu
 FF.append(forces())
def fa(ks,sgn=1):
 B=combine({a:A[a] for a in ks.split()})
 F2=np.zeros((3,B.shape[1]))
 for i,x in enumerate(FF):F2[i]=np.concatenate([x[t].ravel() if t!='divZ' else np.zeros_like(x[t].ravel()) for t in ks.split()])
 F2[2]=np.concatenate([FF[0][t].ravel() if t=='divZ' else np.zeros_like(FF[0][t].ravel()) for t in ks.split()])
 J=np.linalg.lstsq(B.T,F2.T,rcond=1.e-9)[0]
 print(ks,'m solutions',J[-2:,:]);print('remainder Gram',np.round((B.T@J-F2.T).T@(B.T@J-F2.T),6))
for k in ['012','012 divT','012 divT divZ m','012 112 312 divZ divT m']:fa(k)
