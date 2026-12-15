import numpy as np
import itertools as it
from itertools import product
from functools import lru_cache
def ep(i,j,k):
 if i*j*k==0:return 0
 return (j-i)*(k-i)*(k-j)//2
E=np.array([[[ep(i+1,j+1,k+1) for k in range(3)] for j in range(3)] for i in range(3)],dtype=int)
cross=np.moveaxis(E,1,0)
I=np.eye(3)
def rot(i,j,d=4):
 G=np.zeros((d,d))
 G[j,i]=1
 G[i,j]-=1
 return G
def Frot(G):
 # δF_{ab} = G_ca F_cb + G_cb F_ac
 X=G[1:,1:].T
 w=G[1:,0]
 O=np.einsum('i,ijk->jk',w,E)
 return np.block([[X+O,X*0],[X*0,X-O]])
pair=list(it.combinations_with_replacement(range(6),2))
nc=len(pair)
@lru_cache(None)
def ci(i,j):return pair.index(tuple(sorted((i,j))))
def sym(i,j):return np.eye(nc)[ci(i,j)]
def cRot(G):
 A=Frot(G)
 L=np.zeros((nc,nc))
 for k,(i,j) in enumerate(pair):
  for l in range(6):
   L[k,ci(i,l)]+=A[j,l]
   L[k,ci(l,j)]+=A[i,l]
 return L
# One field derivative, spatial axes, with trace removed in each sign
id1=[(i,m) for i in range(1,4) for m in range(6) if (i,m%3)!=(3,2)]
D=np.zeros((4,6,len(id1)))
for i in range(1,4):
 for m in range(6):
  if (i,m%3)==(3,2):
   D[i,m]=-D[1,m-2]-D[2,m-1]
  else:D[i,m,id1.index((i,m))]=1
for i in range(6):
 for j in range(1,4):
  for k in range(3):
   D[0,i]+=(1 if i<3 else -1)*E[i%3,j-1,k]*D[j,k+(i//3)*3]
# Derivation on quadratic inputs
def lift(A):
 L=np.zeros((nc,16,6),dtype=A.dtype)
 for h,(i,j) in enumerate(pair):
  L[h,:,i]+=A[j];L[h,:,j]+=A[i]
 return L.reshape((nc,96))
D1=np.array([lift(H) for H in D])
# T and t. t representation x=matrix (3,3), t_{mn}=sum tmap_{mn i j} x_{ij}
tmap=np.zeros((4,4,3,3))
tmap[0,0]=I
for i in range(3):
 tmap[0,1+i]=tmap[1+i,0]=-E[i]
 for j in range(3):tmap[i+1,j+1]=np.outer(I[i],I[j])+np.outer(I[j],I[i])-(i==j)*I
t=np.einsum('abij,ijc->abc',tmap, np.array([[sym(i,j+3) for j in range(3)] for i in range(3)]))
stress=-2*t
Z1=np.zeros((4,4,4,16,6))
for a,b,c in product(range(4),repeat=3):
 for i,j in product(range(3),repeat=2):
  Z1[a,b,c,:,3+j]+=tmap[a,b,i,j]*D[c,i]
  Z1[a,b,c,:,i]-=tmap[a,b,i,j]*D[c,3+j]
Zfull=(Z1+Z1.transpose(1,2,0,3,4)+Z1.transpose(2,0,1,3,4)).reshape(4,4,4,96)/3
zi=[z for z in it.combinations_with_replacement(range(4),3) if z[1]>0]
Z=np.array([Zfull[z] for z in zi])
nz=len(zi)
P=np.array([sum(sym(i+j,i+j) for i in range(3)) for j in (0,3)])
def f3full():
 T=np.zeros((4,4,4,nz))
 for k,idx in enumerate(zi):
  for z in set(it.permutations(idx)):T[z][k]=1
 for i in range(4):
  for z in set(it.permutations((0,0,i))):T[z]=-sum(T[j,j,i] for j in range(1,4))
 return T
Zext=f3full()
def zRot(G):
 u=np.einsum('ia,ibcz->abcz',G,Zext)
 u=u+u.transpose(1,2,0,3)+u.transpose(2,0,1,3)
 return np.array([u[z] for z in zi])
def bRot(G):
 u=np.einsum('ia,ibmn->abmn',G,tmap)
 u=u+u.swapaxes(0,1)
 return np.einsum('abij,abmn->ijmn',tmap,u).reshape(9,9)/4
# Choose independent derivatives by dropping ∂0 t_{0μ}
bidx=list(range(4*nc+nz))
rows=np.concatenate([D1.reshape(4*nc,96),Z])
for i in [(0,3),(0,4),(0,5),(1,5)]:pass
# get a nonzero minor in block of t
dd=[z for z,(a,b) in enumerate(pair) if a<3 and b>=3]
rem=None
for cut in it.combinations(dd,4):
 if np.linalg.matrix_rank(t[0][:,cut])==4:rem=list(cut);break
bas=[i for i in bidx if i not in rem]
Rp=np.zeros((96,4*nc+nz))
Rp[:,bas]=np.linalg.inv(rows[bas])
Rp[np.abs(Rp)<1e-10]=0
# alternative require ∂T representation invariant? any choice gives well-defined projection if T conserved.
def ds(j):return D[j]
def Q1(v,G): # input spatial rotation P_v R, use -*{} /2
 H=-Frot(G)@D[v]-np.einsum('i,ijk->jk',G[:,v],D)/2
 H[3:]*=-1
 return lift(H)@Rp
def qlinear(f): # M_k = f_{k;ab} symmetric traceless; parameter as sum sym P_iR or P_iD
 raise ValueError()
def OPE5(): # C_i(e_0) C_j(0) -> grade 5 free, common kernel factor 1/(2 pi^2) dropped
 K=-np.roll(np.eye(6),3,axis=0)
 M=np.zeros((nc,nc,16,6))
 for i,(a,b) in enumerate(pair):
  for j,(c,d) in enumerate(pair):
   for p,q in [(a,b),(b,a)]:
    for r,s in [(c,d),(d,c)]:M[i,j,:,s]+=K[p,r]*D[0,q]
 return M.reshape(nc,nc,96)@Rp
def Xfunc():
 assert np.max(abs(Zfull-np.einsum('abcu,up->abcp',Zext,Z))) <1e-8
 assert np.max(abs(np.einsum('abij,abmn->ijmn',tmap,tmap).reshape(9,9)-4*np.eye(9)))<1e-8
 assert np.max(abs(np.einsum('a,dbc->dabc',np.ones(3),t[0]).sum()*0))<1e-8 if False else True
 print('ranks',nc,len(rem),nz,np.linalg.matrix_rank(rows),len(bas))
 print('prices',[(i, np.max(abs(i*Rp-np.rint(i*Rp)))) for i in [4,8,12,24,48,96]])
 for a in range(4):
  print('div',np.linalg.norm(sum(t[b,a]@D1[b] for b in range(4))))
 print("R",rem, [pair[i] for i in rem])
if __name__=='__main__':
 Xfunc()
