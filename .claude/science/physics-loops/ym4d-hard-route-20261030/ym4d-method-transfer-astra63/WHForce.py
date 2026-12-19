from WardBlocks import *
from WHE import sol
from ZilchForcing import cubic,K0
from fractions import Fraction as Q
from functools import lru_cache
def rat(x):return str(Q(float(x)).limit_denominator(1000000))
def N(k,i,j):
 if i==0:return int(j==k+1)
 if j==0:return -int(i==k+1)
 return -E[i-1,j-1,k]
N4=np.array([[[N(k,i,j) for j in range(4)] for i in range(4)] for k in range(3)])
# derivative at slot h. spatial strength bases 0..5
@lru_cache(None)
def dh(z,h): # all derivative directions
 i,j,k=tuple(z[(h+p)%3] for p in range(3))
 O=np.zeros((2,4,12))
 if i>=3:return O
 if j>=3:
  if k>=3:return O
  j,k=k,j
  sign=-1
 else:sign=1
 if k<3:O[0]=np.einsum('dmi,i->md',HD[:,:,:,i],E[:,j,k])
 else:O[1]=-sign*np.einsum('mn,dn->md',N4[k-3],HD[:,:,i,j])/3
 return O
def divZsrc(Di):
 out=np.zeros((2,4,4,12))
 for p,q in [Di,Di[::-1]]:
  for tu,A in cubic():
   for h,r0 in enumerate(tu):
    v=K0[p,r0,0,0]
    if v==0:continue
    z=tu.copy();z[h]=q
    Y=dh(tuple(z),h)[:,0]
    out+=v*A[None,:,:,None]*Y[:,None,None,:]
 return out
nm=rot(1,2)[1:,1:]
@lru_cache(None)
def outer(v,C0,D0):
 # both a indices in D0
 m=np.zeros((2,12))
 # larger factor 2 * two permutations
 for u,c in product(range(3),range(3)):
  w=0
  for i,j in [D0,D0[::-1]]:
   a,b=C0[0],C0[1]-3
   kw=[i==j and a==b and u==c,i==j and a==u and b==c,i==j and a==c and b==u,i==a and j==b and u==c,i==a and j==u and b==c,i==a and j==c and b==u,i==b and j==u and a==c,i==b and j==c and a==u,i==u and j==c and a==b]
   w+=2*sum(float(r)*k for r,k in zip(sol,kw))
  if w==0:continue
  t=( (u+1)%3,(u+2)%3,c+3 )
  for h,x in enumerate(t):
   for p in range(3):
    y=nm[x%3,p]*(1 if x<3 else -1)
    if not y:continue
    z=list(t);z[h]=p+3*(x//3)
    m+=w*y*dh(tuple(z),h)[:,v]
 return m
# ∂ shift, acting after charge in 2nd slot
@lru_cache(None)
def hg(k,i,j):
 eps=0 if k==0 else H2[:,:,i]@E[k-1,j]+H2[:,:,j]@E[k-1,i]
 u=HD[:,k,i,j]*(7/12 if k==0 else -1/12)-eps/6
 return (-12/(7*7*2))*np.array([-35/12,-7/12])[:,None]*u[None,:]
def shift(v,C0,D0):
 r=(charge(v)*12)[ci(*D0)]
 U=np.zeros((2,12))
 for i in np.where(abs(r)>1.e-7)[0]:
  k=i//nc
  assert k<4
  q=pair[i%nc]
  for a,b in [q,q[::-1]]:
   if a!=C0[1]-3:continue
   U+=r[i]/12*hg(k,C0[0],b)
 return U
@lru_cache(None)
def quad(p,q,r,s):
 A=K0[p,q];B=K0[r,s];ab=A@B;ba=B@A
 I4=np.eye(4)
 # first moment x_d. second x_d x_k
 X=(ab[:,0]-ba[:,0]+2*A[0,0]*B[:,0]-2*B[0,0]*A[:,0])/16
 Y=(I4*np.trace(ab)+2*(ab+ba))/192
 Y+=(B[0,0]*A+A[0,0]*B-I4*ab[0,0]-np.outer(A[:,0],B[:,0])-np.outer(B[:,0],A[:,0])+I4*A[0,0]*B[0,0])/48
 Y[:,0]+=(2*ab[:,0]-ba[:,0]+2*A[0,0]*B[:,0]-4*B[0,0]*A[:,0])/48
 return X,Y
@lru_cache(None)
def volume(v,C0,D0):
 out=np.zeros((2,12))
 for p,q in [C0,C0[::-1]]:
  for r,s in [D0,D0[::-1]]:
   for tup,A in cubic():
    c=A[v]@rot(1,2)
    if not np.any(c):continue
    for h,k in it.permutations(range(3),2):
     if abs(tup[h]-p)<3 and ((tup[h]<3)==(p<3)):continue
     if (tup[h]<3)==(p<3) or (tup[k]<3)==(r<3):continue
     z=tup.copy();z[h]=q;z[k]=s
     M=3-h-k
     X,Y=quad(tup[h],p,tup[k],r)
     out+=np.einsum('a,sad->sd',c@Y,dh(tuple(z),M))
     out+=(c@X)*dh(tuple(z),h)[:,0]
 return out
def forces():
 M=np.zeros((2,4,4,nc,12))
 C=np.zeros((3,2,nc,nc,12))
 V={'zv':M}
 for j,D0 in enumerate(pair):
  if max(D0)<3:M[:,:,:,j,:]=divZsrc(D0)
 for v in [0,3]:
  Z=C.copy()
  for i in dd:
   for j,D0 in enumerate(pair):
    if max(D0)>=3 or not noc()[i,j]:continue
    for n,U in enumerate([outer,shift,volume]):
     Z[n,:,i,j]=U(v,pair[i],D0)
     Z[n,:,j,i]=Z[n,:,i,j]
  V['q'+str(v)]=Z
 return V
def tests():
 V=forces()
 pack=json.loads((FROOT/'WardBlocks.json').read_text())[1]
 a=next(x for x in pack if x['t']==51 and x['b']==1)
 rows=a['rows'];Z=np.array(a['M'],float)
 force=np.zeros((3,len(rows),2))
 for i,(k,*idx) in enumerate(rows):
  if k=='tv':continue
  if k=='zv':
   force[0,i]=V[k][(slice(None),)+tuple(idx)]*9
   continue
  force[:,i]=V[k][(slice(None),slice(None))+tuple(idx)]*108
 print('rows',[list(map(rat,r.ravel())) for r in force.transpose(1,0,2)])
 r=force[0]-force[1]-force[2]
 out=np.linalg.solve(Z,r)
 sigs,U,X,J=equations(51,1)
 for k,W in U.items():
  if k=='jv':continue
  resp=np.tensordot(out.T,W,axes=(1,0))
  exp=V[k] if k=='zv' else (V[k][0]-V[k][1]-V[k][2] if k[0]=='q' else 0)
  print(k,'max',np.max(abs(resp-exp)),'norm',np.linalg.norm(exp),'err',np.linalg.norm(resp-exp))
  if np.max(abs(resp-exp))>1.e-8:
   ind=np.unravel_index(np.argmax(abs(resp-exp)),resp.shape)
   print('bad',list(map(int,ind)),rat(resp[ind]),rat(exp[ind]) if k!='tv' else 0)
 for i in range(2):
  print('solution',i+1,list(map(rat,out[:,i])))
  # E(L11,P)=h_011 times constant, L at n
  A=np.einsum('i,ij,j->',out[:,i],X[:,ci(0,3),:,0],P[0])
  print('answer',rat(A))
if __name__=='__main__':tests()
