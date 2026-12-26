from WTest import *
import sys,math,json,functools
from pathlib import Path
import sympy as sp
FROOT=Path(__file__).resolve().parent
# SO(3) intertwiners by permutations. uses literal slots for each spatial index.
# represent an output tensor by X[p,i...] over a dual list of independent components.
def outputs(t):
 if t==1:return dict(A=np.eye(3))
 if t==3:return dict(A=H3[5:])
 if t==22:return dict(A=np.eye(9).reshape((9,3,3)))
 if t==42:
  U=np.zeros((15,3,3,3))
  for u,i in product(range(5),range(3)):U[3*u+i,:,:,i]=H2[u]
  return dict(A=U)
 if t==51:return dict(A=H2,B=H3)
 raise ValueError()
def dmatrix(t):
 if t==51:return do
 return hdual(t)[1]
def counts(t,grp):
 if t==51:ht=Ht;ree=-1
 else:ht=hdual(t)[0];ree=1
 x,y=grp[1:]
 d={'A':[0,2],'B':[0,2],'L':[0,1,2],'U':[0,2],'V':[1,3]}
 return sum(1 for i,j,(k,_,_) in product(d[x],d[y],ht) if abs(i-j)<=k<=i+j and (x!=y or i<j or i==j and (-1)**k==ree))
def matchings(l):
 if not l:
  yield []
  return
 for i in range(1,len(l)):
  for h in matchings(l[1:i]+l[i+1:]):yield [l[0],l[i]]+h
def wit(n):
 s=list(range(n))
 if n%2:
  for X in it.combinations(s,3):
   for h in matchings([i for i in s if i not in X]):yield list(X)+h
 else:yield from matchings(s)
@lru_cache(maxsize=32)
def ids0(g):
 if g=='A':c=[i for i,(a,b) in enumerate(pair) if b<3]
 if g=='B':c=[i for i,(a,b) in enumerate(pair) if a>=3]
 if g=='L':c=dd
 if g=='U':c=[i for i,z in enumerate(zi) if z[0]==0]
 if g=='V':c=[i for i,z in enumerate(zi) if z[0]!=0]
 return c
@lru_cache(maxsize=32)
def iten(g):
 if g in 'ABL':
  P=np.zeros((nc,3,3))
  for h in ids0(g):
   i,j=pair[h]
   P[h,i%3,j%3]=1
  return P if g=='L' else P+P.swapaxes(1,2)
 if g=='U':P=np.zeros((nz,3,3))
 if g=='V':P=np.zeros((nz,3,3,3))
 for l in ids0(g):
  seq=tuple(k-1 for k in zi[l] if k)
  for u in it.permutations(seq):P[(l,)+u]+=1.
 return P
def invariant(A,B,C,mi):
 m=len(mi)
 syms='abcdefghijk'
 seq=[None]*m
 ops=[A,B,C]
 if m%2:
  for i,z in enumerate(mi[:3]):seq[z]=syms[i]
  mi=mi[3:]
  ops.append(E)
 for i,z in enumerate(mi):seq[z]=syms[3+i//2]
 n=A.ndim-1;l=n+B.ndim-1
 pre='x'+''.join(seq[:n])+',y'+''.join(seq[n:l])+',z'+''.join(seq[l:])+(',abc' if m%2 else '')+'->xyz'
 return np.einsum(pre,*ops,optimize=True)
@lru_cache(maxsize=None)
def findbasis(t,grp):
 n=counts(t,grp)
 print('basis',t,grp,n,flush=True)
 if not n:return []
 x,y=grp[1:]
 symm=1 if t!=51 else -1
 A=iten(x);B=iten(y)
 va=[];q=[]
 for key,C in outputs(t).items():
  nidx=sum(r.ndim-1 for r in (A,B,C))
  for mi in wit(nidx):
   v=invariant(A,B,C,mi)
   if x==y:v=v+symm*v.swapaxes(0,1)
   l=v.ravel()
   for z in q:l=l-z*(z@l)
   if np.linalg.norm(l)<1.e-6:continue
   q.append(l/np.linalg.norm(l))
   va.append(((grp,key,mi),v))
   if len(q)==n:return va
 raise ValueError((t,grp,n,len(q)))
def groups(t,b):
 if b==0:return ['EAA','EAB','EBB','ELL','JUL','JVL']
 return (['EAL','JUA','JVA'] if b in [1,3] else [])+(['EBL','JUB','JVB'] if b in [2,3] else [])
def charge(i):return Q1(i,rot(1,2))
def equations(t,b=1):
 s=1 if t!=51 else -1
 d0=2 if s==1 else 1
 sigs=[];keep=[]
 for k in groups(t,b):keep+=findbasis(t,k)
 r=len(keep)
 hh=next(iter(outputs(t).values())).shape[0]
 X=np.zeros((r,nc,nc,hh));J=np.zeros((r,nz,nc,hh))
 for i,(k,v) in enumerate(keep):
  g=k[0]
  sigs.append(k)
  if g[0]=='J':J[i]=v
  else:X[i]=v+s*v.swapaxes(0,1) if g[1]!=g[2] else v
 G=dmatrix(t)
 DX=ddOP(X,d0,cRot,G);DJ=ddOP(J,d0+1,zRot,G)
 Z=np.concatenate([DX.reshape(r,nc*4,nc,hh),J],axis=1)
 out={'tv':divT(DX),'zv':divZ(DJ),'jv':tdiv(DJ)}
 for u in [0,3]:
  P=np.einsum('ij,rjkn->rikn',charge(u),Z,optimize=True)
  W=P-s*P.swapaxes(1,2)
  W[:,~noc(),:]=0
  out['q'+str(u)]=W
 return sigs,out,X,J
def pick(t,b,extra=None):
 sigs,U,X,J=equations(t,b)
 if extra is not None:extra(U,X,J)
 # choose low weight rows. v0 multiplier 3 all in H, 12 for charges.
 rows=[]
 n=len(sigs)
 for k,M in U.items():
  v=(12 if k[0]=='q' else 1)*(9 if t==51 else 1)
  N=M*v
  assert np.max(abs(N-np.rint(N)))<1.e-7, (t,b,k,N[abs(N-np.rint(N))>1.e-7][:10])
  L=np.rint(N).astype(np.int64)
  nz1=np.argwhere(np.any(L,axis=0))
  for z in nz1:
   if k=='jv':
    # z index is Z first, t second. sum -∂_k J with t? homogeneous only
    if t==51 and b!=0:continue
   if k[0]=='q' and b in (1,2) and z[0] not in dd:continue
   v=L[(slice(None),)+tuple(z)]
   high=(k[0]=='q')
   costs={'zv':1,'tv':2,'jv':4,'q0':3,'q3':3}
   cost=31*high+np.count_nonzero(v)*5+np.linalg.norm(v)**.5+costs[k]*.01
   rows.append((float(cost),[k,*map(int,z)],v))
 Q=[];M=[];terms=[]
 for _,row,v in sorted(rows,key=lambda h:h[0]):
  l=v.astype(float)
  for z in Q:l-=z*(z@l)
  if np.linalg.norm(l)<1.e-6:continue
  Q.append(l/np.linalg.norm(l))
  M.append(v.tolist())
  terms.append(row)
  if len(M)==n:break
 print('pick',t,b,n,len(M),{k:sum(z[0]==k for z in terms) for k in U},flush=True)
 if len(M)!=n:raise ValueError((t,b,n,len(M)))
 R=sp.Matrix(M).inv()
 inv=[]
 for i in range(n):
  r=R[i,:]
  den=int(sp.ilcm(*[int(z.q) for z in r]))
  inv.append([den,[int(z*den) for z in r]])
 print('bounds',np.max(np.abs(M)),max(i[0] for i in inv),max(max(map(abs,i[1])) for i in inv),flush=True)
 return dict(t=t,b=b,sigs=sigs,rows=terms,M=M,inv=inv)
def chargeData():
 res={}
 for u in [0,3]:
  Q=charge(u)*12
  assert np.max(abs(Q-np.rint(Q)))<1.e-6
  res[str(u)]=[[[int(i),int(round(v))] for i,v in enumerate(row) if abs(v)>1.e-6] for row in Q]
 return res
if __name__=='__main__':
 d=[]
 for t in [1,3,22,42,51]:
  for b in ([0,1,2] if t==51 else [0,3]):d.append(pick(t,b))
 with (FROOT/'WardBlocks.json').open('w') as f:json.dump([chargeData(),d],f)
