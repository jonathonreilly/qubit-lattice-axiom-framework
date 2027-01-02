from ZilchAng import *
import ZilchSystem as X0
from ZQTest import qflux
def contract(X,Y,Z):
 a,s,XX=X;b,t,YY=Y;c,r,ZZ=Z
 if s*t*r!=1 or 2*max(a,b,c)>a+b+c:return None
 o=(a+b+c)%2
 d=(a+b-c-o)//2;e=(b+c-a-o)//2;f=(c+a-b-o)//2
 x='ijh'[:d];y='klg'[:e];v='mnf'[:f]
 seq=f'p{x}{v}'+('a' if o else '')+f',q{x}{y}'+('b' if o else '')+f',r{y}{v}'+('c' if o else '')+(',abc' if o else '')+'->pqr'
 return np.einsum(seq,XX,YY,ZZ,*([E] if o else []),optimize=True)
def spatial(m):
 ix=list(it.combinations_with_replacement(range(3),m))
 sub=[i for i in ix if i.count(2)<2]
 v=np.zeros((12,)+(3,)*m)
 h=0 if m==2 else 5
 for k,i in enumerate(sub):
  for z in it.permutations(i):v[(h+k,)+z]=1
 for i in ix:
  if i not in sub:
   a=i[:-2]
   for z in it.permutations(i):
    v[(slice(None),)+z]=-sum(v[(slice(None),)+a+(j,j)] for j in [0,1])
 return sub,v
i2,H2=spatial(2);i3,H3=spatial(3)
Ht=[(2,1,H2),(3,1,H3)]
HD=np.zeros((12,4,3,3))
HD[:,0]=H2
for k,i,j in product(range(3),repeat=3):
 HD[:,1+k,i,j]=H3[:,k,i,j]+(H2[:,:,i]@E[k,j]+H2[:,:,j]@E[k,i])/3
def do(G): # H_unnamed independent coordinate D: K(H) = H G
 V=Frot(G)[:3,:3]
 T=apply(HD,G.T,1)+apply(HD,V,2)+apply(HD,V,3)
 t=[T[:,0,i,j] for i,j in i2]+[(T[:,i+1,j,k]+T[:,j+1,i,k]+T[:,k+1,i,j])/3 for i,j,k in i3]
 M=np.stack(t,1)
 assert np.max(abs(np.einsum('ij,jabc->iabc',M,HD)-T))<1.e-8
 return M
def Hinv(T,G,AX):
 return (apply(T,AX(G),T.ndim-3)+apply(T,cRot(G),T.ndim-2)-apply(T,do(G),T.ndim-1))
def grad(T,l,AX):
 return np.stack([-l*T]+[-Hinv(T,rot(0,i),AX) for i in range(1,4)],1)
def divT(k):
 return np.einsum('vbc,rvcdz->rbdz',stress,k)
def divZ(k):
 return np.einsum('vbcx,rvxdz->rbcdz',Zext,k)
def tdiv(k):
 return np.einsum('vbc,rvdcz->rbdz',stress,k)
A2=[]
for P0 in [ap,am]:A2+=[(l,1,P0[l]) for l in [0,2]]
A2+=[(l,1,U) for l,_,U in A[4:]]
H0=[(a,1,X) for a,_,X in H]
def generateMaps():
 eK={};jK={}
 for i,j,k in product(range(7),range(7),range(2)):
  if i>j:continue
  D=contract(A2[i],A2[j],Ht[k])
  if D is None:continue
  D=D-D.swapaxes(0,1)
  if np.linalg.norm(D)<1.e-8:continue
  eK['E'+str(i)+str(j)+str(k)]=D
 for i,j,k in product(range(4),range(7),range(2)):
  D=contract(H0[i],A2[j],Ht[k])
  if D is None:continue
  jK['J'+str(i)+str(j)+str(k)]=D
 return eK,jK
def pairing(z): # output symmetric part from shift, unit coeff if W=(∂_0² a_i) a_j; unscaled 1/2 Taylor
 n=np.zeros((nc,nc,12))
 for i,(a,b) in enumerate(pair):
  for j,(d,e) in enumerate(pair):
   for p,q in [(a,b),(b,a)]:
    for r,s in [(d,e),(e,d)]:
     if abs(p-r)!=3 or q>=3 or s>=3:continue
     n[i,j]-=H2[:,q,s]/2
 return n
def outMap(w=1):
 # Q1 of raw second derivative on first at OPE6 leading. Vector R normal along spatial axis3.
 T1=np.einsum('nab,kab->nk',np.eye(9).reshape(9,3,3),E)/2
 T2=spin(np.eye(9).reshape(9,3,3))[2]
 ens={}
 for a,P0 in [(0,np.eye(3).ravel()),(1,T1),(2,T2)]:
  for l,Hf in enumerate(Ht):
   Z0=contract((a,1,P0),((1,1,np.eye(3)[2:3]) if w==1 else (2,1,(np.diag([-1,-1,2])/3)[None,:,:])),Hf)
   if Z0 is None:continue
   for t in range(4):
    V=np.zeros((nc,nc,12))
    for i,(b,c) in enumerate(pair):
     for j,(d,e) in enumerate(pair):
      for p,q in [(b,c),(c,b)]:
       for r,s in [(d,e),(e,d)]:
        if abs(p-r)!=3 or 2*(q//3)+(s//3)!=t:continue
        V[i,j]-=Z0[3*(q%3)+(s%3),0]/2
    ens[('O' if w==1 else 'Q')+str(t)+str(a)+str(l)]=V
 return ens
eH,jH=generateMaps(); eH.update(shift=pairing(None)/2);oH=outMap()
oH.update(outMap(2))
def doQ(fact=True,v=0):
 g=rot(1,2)
 q=Q1(v,g)
 return q if not fact else lift(qflux(v,g))@Rp
def run(block=1,save=False):
 # 1 mixed positive; 2 mixed negative; 3 even; 0 full. restrict first input according to charge.
 if block==1:
  ex=lambda k: k=='shift' or k[1]<='1' and k[2]>='4'
  jx=lambda k: k[2]<='1'
  ox=lambda k: k[1]=='0'
 elif block==2:
  ex=lambda k: k!='shift' and '2'<=k[1]<='3' and k[2]>='4'
  jx=lambda k: '2'<=k[2]<='3'
  ox=lambda k: k[1]=='3'
 elif block==3:
  ex=lambda k: k!='shift' and ((k[1]<'4')==(k[2]<'4'))
  jx=lambda k: k[2]>='4'
  ox=lambda k: k[1] in '12'
 else:
  ex=jx=ox=lambda k:True
 eK=[k for k in eH if ex(k)];jK=[k for k in jH if jx(k)];oK=[k for k in oH if ox(k)]
 KS=eK+jK+oK
 r=len(KS)
 def fill(sel,M):
  n=np.zeros((r,)+M[sel[0]].shape)
  for k in sel:n[KS.index(k)]=M[k]
  return n
 VE=fill(eK,eH); VJ=fill(jK,jH);VO=fill([i for i in oK if i[0]=='O'],oH)
 dE=grad(VE,1,cRot); dJ=grad(VJ,2,zRot)
 K=np.concatenate([dE.reshape(r,4*nc,nc,12),VJ],axis=1)
 TQ=np.einsum('ij,rjkn->rikn',doQ(),K,optimize=True)
 # second input term sign plus by 4-inversion. Must translate packet back; add terms involving shift of Q1(C) D at grade6.
 VQ=TQ+TQ.swapaxes(1,2)-VO
 T3=np.einsum('ij,rjkn->rikn',doQ(v=3),K,optimize=True)
 V3=T3+T3.swapaxes(1,2)-fill([i for i in oK if i[0]=='Q'],oH)
 if save:return KS,dict(z=divZ(dJ),t=divT(dE),t2=tdiv(dJ),w=VQ,w3=V3)
 print('dims',block,len(eK),len(jK),len(oK),r,KS)
 for W in [VQ]:
  D0=[W,V3,divZ(dJ),divT(dE),tdiv(dJ)]
  for k in [2,3,5]:
   X=np.concatenate([M.reshape(r,-1) for M in D0[:k]],axis=1)
   X=X[:,np.linalg.norm(X,axis=0)>1.e-8]
   U,S,V=np.linalg.svd(X,full_matrices=False)
   rank=int((S>1.e-8).sum())
   print(k,rank,r-rank,'shift null',np.linalg.norm(U[KS.index('shift'),rank:]) if 'shift'in KS else None)
   if k==5 and rank<r:
    print([s for s,t in zip(KS,U[:,rank:]) if np.linalg.norm(t)>1.e-8])
if __name__=='__main__':
 for block in [1,2,3]:run(block)
