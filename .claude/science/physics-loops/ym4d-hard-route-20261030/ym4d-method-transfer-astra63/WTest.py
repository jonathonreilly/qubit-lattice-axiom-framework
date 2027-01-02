from SixRep import *
def noc():
 return np.array([not any(abs(u-v)==3 for u,v in product(a,b)) for a,b in product(pair,pair)]).reshape(nc,nc)
def trial(t):
 G,eK,jK=cups(t)
 for b in [1,2]:
  e,j=split(eK,jK,b)
  KS,out=gcol(G,e,j)
  r=len(KS)
  L=[t.reshape(r,-1) for t in out[:3]]
  U=[t[:,noc(),:].reshape(r,-1) for t in out[3:]]
  for l in range(3):
   M=np.concatenate(L+U[:l],axis=1)
   Q,S,V=np.linalg.svd(M[:,np.linalg.norm(M,axis=0)>1.e-8],full_matrices=False)
   rank=int((S>1.e-8).sum())
   print(t,b,l,r,rank)
   if l==2 and rank<r:print('null',[(k,round(float(np.linalg.norm(Q[i,rank:])),3)) for i,k in enumerate(KS) if np.linalg.norm(Q[i,rank:])>1.e-8])
if __name__=='__main__':
 for t in [1,3,22,42]:trial(t)
