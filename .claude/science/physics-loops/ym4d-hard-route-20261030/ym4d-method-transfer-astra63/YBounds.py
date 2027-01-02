from YRep import *
def narrow(block=1):
 KS,U=run(block,True)
 n=next(i for i,k in enumerate(KS) if k[0]=='O')
 m=len(KS)
 for kind in [1,2,3]:
  if kind==1:cols=np.array([not any(abs(u-v)==3 for u,v in product(a,b)) for a,b in product(pair,pair)])
  if kind==2:
   K=np.zeros((nc,nc,6,6))
   for i,(a,b) in enumerate(pair):
    for j,(c,d) in enumerate(pair):
     for p,q in [(a,b),(b,a)]:
      for r,s in [(c,d),(d,c)]:
       if abs(p-r)==3:K[i,j,q,s]+=1
   W,S,V=np.linalg.svd(K.reshape(nc*nc,-1),full_matrices=False)
   W=W[:,S>1.e-8]
  L=[]
  for k in ['w','w3']:
   B=U[k][:n].transpose(0,3,1,2).reshape(-1,nc*nc)
   if kind==1:B=B[:,cols]
   elif kind==2:B=B-B@W@W.T
   L.append(B.reshape(n,-1))
  L.extend([U[k][:n].reshape(n,-1) for k in ['z','t','t2']])
  X=np.concatenate(L,axis=1)
  V,S,W=np.linalg.svd(X[:,np.linalg.norm(X,axis=0)>1.e-8],full_matrices=False)
  rank=int((S>1.e-8).sum())
  print('block',block,'kind',kind,'n',n,'rank',rank,[(k,round(float(np.linalg.norm(V[i,rank:])),3)) for i,k in enumerate(KS[:n]) if np.linalg.norm(V[i,rank:])>1.e-8])
if __name__=='__main__':
 for b in [1,2,3]:narrow(b)
