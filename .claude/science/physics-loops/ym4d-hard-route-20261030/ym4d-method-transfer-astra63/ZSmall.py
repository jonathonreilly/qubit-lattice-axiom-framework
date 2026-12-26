from ZPair import *
import scipy.optimize as op
from math import gcd
def find(k='012',policy=1):
 H=Bo
 A=H.homogeneous()
 x=np.concatenate([A[l].reshape(H.r,-1) for l in k.split()],axis=1)
 target=np.eye(H.r)[-2]
 z=np.abs(x).sum(axis=0)
 active=np.nonzero(z>1.e-8)[0]
 y=x[:,active]
 y0=y/(np.maximum(1.e-10,np.abs(y).max(axis=0)))
 if policy>0:y1=y0
 else:y1=y
 obj=np.ones(len(active))
 sol=op.linprog(np.tile(obj,2),A_eq=np.c_[y1,-y1],b_eq=target,method='highs',options={'threads':1})
 if not sol.success:print('fail');return
 v=sol.x[:len(active)]-sol.x[len(active):]
 if policy>0:v/=np.abs(y).max(axis=0)
 inds=np.nonzero(abs(v)>1.e-6)[0]
 print(k,policy,len(inds))
 for i in inds:
  j=active[i]
  for ll in k.split():
   dim=A[ll].shape[1:]
   if j<np.prod(dim):
    u=[int(a) for a in np.unravel_index(j,dim)]
    print(ll,u,round(v[i],6))
    break
   j-=np.prod(dim)
if __name__=='__main__':
 for k in ['012','012 divZ','012 112 312']:
  find(k);find(k,0)
