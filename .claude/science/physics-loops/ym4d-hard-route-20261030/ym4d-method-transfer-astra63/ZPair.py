import ZEven as Be
import ZFix as Bo
from ZilchAng import *
def duos(x):
 if x:
  for i in range(1,len(x)):
   for y in duos(x[1:i]+x[i+1:]):yield (x[0],x[i])+y
 else:yield ()
def polys(l):
 if l==6:yield from duos(tuple(range(6)))
 else:
  for t in it.combinations(range(7),3):
   for y in duos(tuple(i for i in range(7) if i not in t)):yield t+y
def ty(c):
 a,b=pair[c]
 return (a//3)+(b//3)
def tp(i,j,k,z): # normal form for evaluating orbit polynomials
 a=zi[i] if z else pair[i]; b=pair[j]; c=divmod(k,3)
 ta,tb=None if z else ty(i),ty(j)
 s=1
 if z:
  if tb==2:c=c[::-1];s=1 if a[0]==0 else -1;tb=0
  q=('J' if a[0]==0 else 'K')+('m' if tb else 'a')
  a=tuple(x-1 for x in a if x)
 else:
  if ta>tb:a,b=b,a;ta,tb=tb,ta
  if ta==tb==2:c=c[::-1];s=-1;ta=tb=0
  if ta==1 and tb==2:a,b=b,a[::-1];c=c[::-1];s=-1;ta,tb=0,1
  q=['Eaa','Eat','Eab'][tb] if ta==0 else 'Ett'
  a=tuple(u%3 for u in a)
 return q,s,a,tuple(u%3 for u in b),c
def terms(q,a,b,c):
 for x in (it.permutations(a) if q!='Ett' else [a]):
  for y in (it.permutations(b) if q not in ['Ett','Eat','Jm','Km'] else [b]):
   yield 1,x+y+c
   if q in ['Eaa','Ett']:yield 1,y+x+c
   if q=='Eab':yield -1,y+x+c[::-1]
   if q=='Ett':
    yield -1,x[::-1]+y[::-1]+c[::-1]
    yield -1,y[::-1]+x[::-1]+c[::-1]
   if q in ['Jm','Km']:yield (1 if q=='Jm' else -1),x+y[::-1]+c[::-1]
def bmap(z):
 idxs={}
 res={}
 for i,j,k in np.ndindex((nz if z else nc,nc,9)):
  q,s,a,b,c=tp(i,j,k,z)
  if q not in idxs:
   idxs[q]=np.array(list(polys(len(a+b+c))))
   res[q]=np.zeros((len(idxs[q]),nz if z else nc,nc,9))
  pts=list(terms(q,a,b,c))
  sgn=np.array([u for u,v in pts])
  dat=np.array([v for u,v in pts])[:,idxs[q]]
  evt=(dat[:,:,-1]==dat[:,:,-2])*(dat[:,:,-3]==dat[:,:,-4])
  if dat.shape[-1]==7:evt=evt*E[tuple(dat[:,:,:3].transpose(2,0,1))]
  else:evt=evt*(dat[:,:,-5]==dat[:,:,-6])
  res[q][:,i,j,k]=s*(sgn@evt)
 Out={}
 for q,R in res.items():
  Y=R.reshape(len(R),-1);G=Y@Y.T
  iset=[]
  for i in range(len(Y)):
   u=iset+[i]
   if np.linalg.matrix_rank(G[u][:,u])>len(iset):iset.append(i)
  Out[q]=[(''.join(str(x) for x in idxs[q][i]),R[i]) for i in iset]
 return Out
def change():
 for z in [0,1]:
  M=bmap(z)
  V=np.array([v for q in M for p,v in M[q]])
  W=np.array(list((jMap if z else eMap).values()))
  print(z,{q:[k for k,v in M[q]] for q in M})
  U0=V.reshape(len(V),-1)
  U1=W.reshape(len(W),-1)
  print(len(U0),np.linalg.matrix_rank(U0),np.linalg.matrix_rank(np.vstack([U0,U1])))
def formMaps():
 eK=bmap(0);jK=bmap(1)
 for H,enames,jnames in [(Be,['Eaa','Eab','Ett'],['Jm','Km']),(Bo,['Eat'],['Ja','Ka'])]:
  ec=[(k,v) for q in enames for k,v in eK[q]];jc=[(k,v) for q in jnames for k,v in jK[q]]
  eA=H.Ek()[:len(ec)].reshape(len(ec),-1)
  jA=H.Jk()[len(ec):len(ec)+len(jc)].reshape(len(jc),-1)
  eB=np.array([v for k,v in ec]).reshape(len(ec),-1)
  jB=np.array([v for k,v in jc]).reshape(len(jc),-1)
  P=np.eye(H.r)
  P[:len(ec),:len(ec)]=eB@np.linalg.pinv(eA)
  P[len(ec):-2,len(ec):-2]=jB@np.linalg.pinv(jA)
  print('changes',max(np.max(abs(P[:len(ec),:len(ec)]@eA-eB)),np.max(abs(P[len(ec):-2,len(ec):-2]@jA-jB))))
  yield H,P,{q:[k for k,v in (eK if q in eK else jK)[q]] for q in enames+jnames}
if __name__=='__main__':
 change()
 for H,P,K in formMaps():print(K)
