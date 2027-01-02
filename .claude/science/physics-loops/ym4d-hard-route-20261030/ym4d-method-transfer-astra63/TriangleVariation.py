# exploration only
from ZilchTrial import *
def build_problem(pts):
 G,Y=differentiate(pts)
 b=np.array([G[j+k+l] for j,k,l in product(pairs,repeat=3)]).ravel()
 n=evt(pts[1]-pts[2],1,'free');p=evt(pts[2]-pts[0],-1,'free')
 f=evt(pts[0]-pts[1],-1,'free');g=evt(pts[0]-pts[1],1,'free')
 pred=np.zeros((216,6,3,3))
 tests=np.array([(np.outer(I[a],I[b])+np.outer(I[b],I[a]))/2 for a,b in pairs])
 for row,(i,j,k) in enumerate(product(range(6),repeat=3)):
  pred[row,i]+=(f@tests[j]@n@tests[k]@p).T
  pred[row,j]+=n@tests[k]@p@tests[i]@g
 norm=np.prod([np.linalg.norm(pts[q]-pts[q-1])**4 for q in range(3)])
 return pred.reshape((216,54))*norm,b*norm
if __name__=='__main__':
 data=[np.array([[0,0,0,0],[1,0,0,1],[0,0,0,1]]),np.array([[0,0,0,0],[2,0,0,1],[0,0,0,1]]),np.array([[0,0,0,0],[1,0,0,1],[0,0,0,3]]),np.array([[0,0,0,0],[1,0,0,0],[2,0,0,0]])]
 items=[build_problem(c) for c in data]
 for c in range(1,len(items)+1):
  A=np.concatenate([m for m,b in items[:c]],axis=0)
  b=np.concatenate([b for m,b in items[:c]])
  v,_,rank,_=np.linalg.lstsq(A,b,rcond=1.e-9)
  d=b-A@v
  print(rank,np.linalg.norm(d),np.max(abs(d)))
  if c==1 or c==len(items):
   print(np.round(v.reshape((6,3,3)),4))
   for row in np.argsort(-np.abs(d))[:5]:
    r=row%216; print(row,row//216,[pairs[k] for k in [r//36,r//6%6,r%6]],b[row],d[row],np.count_nonzero(A[row]))
