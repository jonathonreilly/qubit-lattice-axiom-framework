from FlipRep import *
from ZFix import force2
from math import factorial as ft
def be(a,b):return ft(a-1)*ft(b-1)/ft(a+b-1)
def tensor():
 # normalized divY integral with derivative on shifted edge, x_d x_e; A_{pq}, D_{ij}; Av=0 required
 Z=np.zeros((4,)*7)
 for m,i,j in product(range(2),range(3),range(3)):
  deg=m+i+j+2
  if deg%2:continue
  k=deg//2
  assert k>=j and k>=m+i
  coef=-180*be(2+k,5-k)*be(k-j+1,k-m-i+1)*(-1)**(3-m-i)*comb(2,i)*comb(2,j)
  L=[None,None]+[None]*m+[0]*(1-m)+[None]*i+[0]*(2-i)+[None]*j+[0]*(2-j)
  Z[tuple(slice(None) if x is None else x for x in L)]+=coef*({2:np.eye(4)/4,4:U4,6:U6}[deg])
 return Z
@lru_cache(None)
def integral4(h):
 # table for two contractions on H, derivative shifted leg at first C. x_d x_e f
 T=hf(h)*(1 if h==1 else 1j)
 assert np.max(abs(T.imag))<1.e-7
 L=tensor()
 # j,k other two bracket legs, p,q contracted indices at C,D
 return np.einsum('hdevijk,devabcr,ipab,jqcr->hkpq',T.real,L,K0,K0,optimize=True),np.einsum('hdevijk,devabcr,ipab,kqcr->hjpq',T.real,L,K0,K0,optimize=True)
def divint(typ,inds):
 A,B=integral4(typ)
 V=np.zeros((4,nc,nc,9))
 for i in inds:
  for j in inds:
   if any(abs(a-b)==3 for a,b in product(pair[i],pair[j])):continue
   for p,q in [pair[i],pair[i][::-1]]:
    for u,w in [pair[j],pair[j][::-1]]:
     for k in range(6):
      V[:,i,j]+=A[:,k,p,u,None]*out([q,w,k])[None,:]+B[:,k,p,u,None]*out([q,k,w])[None,:]
 return V-V.swapaxes(1,2)
@lru_cache(None)
def gval():
 A=homogeneous();F=force2()
 a=combine(A)
 w=np.concatenate([F[k].ravel() for k in A])
 coeff=np.linalg.lstsq(a.T,w,rcond=1.e-9)[0]
 return np.einsum('r,rijk->ijk',coeff,Ek()),np.einsum('r,rijk->ijk',coeff,Jk())
def act():
 E0,J0=gval()
 dE=grad(E0[None,...],2,cRot)[0]
 U=np.concatenate([dE.reshape((4*nc,nc,9)),J0],axis=0)
 M=np.zeros((4,6,16));M[:,3:,:]=qf().real
 Qs=np.stack([lift(m)@Rp for m in M])
 F=np.einsum('hij,jkl->hikl',Qs,U)
 return F-F.swapaxes(1,2)
if __name__=='__main__':
 print('integral',np.max(abs(tensor())),np.max(abs(tensor()*960-np.round(tensor()*960))))
 P=act()
 for h,ix in [(1,[i for i,(a,b) in enumerate(pair) if a>=3]),(2,dd)]:
  V=divint(h,ix)
  for fi in range(4):
   V0=V[fi];mask=np.zeros_like(V0)
   for i in ix:
    for j in ix:
     if not any(abs(a-b)==3 for a,b in product(pair[i],pair[j])):mask[i,j]=1
   F0=P[fi]*mask
   ratio=-np.sum(F0*V0)/max(1.e-8,np.sum(V0*V0))
   peak=np.unravel_index(np.argmax(abs(F0)+abs(V0)),V0.shape)
   print(h,fi,np.linalg.norm(F0),np.linalg.norm(V0),ratio,np.linalg.norm(F0+ratio*V0),tuple(int(a) for a in peak),F0[peak],V0[peak])
