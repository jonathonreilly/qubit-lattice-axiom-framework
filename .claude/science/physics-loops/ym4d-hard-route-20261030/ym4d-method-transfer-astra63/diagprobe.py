import os,sys
sys.path.insert(0,os.path.dirname(__file__))
from curlprobe import *
def elementary(i,k):
 # diagonal stress modulo trace/total Hessian
 if k==0:yield (-1,0,(i,),0,(i,))
 if k==1:
  yield (-2,i,(),(i,))
  yield (2,i,(i,),())
 if k==2:
  for l in range(4):
   if l!=i:
    yield (-1,l,(i,),l,(i,))
    yield (2,l,(i,),i,(l,))
    yield (-1,i,(l,),i,(l,))
def column(i,k):
 # cycled D_0ij
 a,b,c=0,i,i%3+1
 T=defaultdict(int)
 for perm in [(a,b,c),(b,c,a),(c,a,b)]:
  r,j,h=perm
  for f,sign in [(j,1),(h,-1)]:
   for s,*term in elementary(f,k):
    l,m,*left=term
    n=left[-1]
    for w in [0,1,2]:
     u,v=M(*m,*([r]*w)),M(*n,*([r]*(2-w)))
     key=(l,u,v) if k==1 else tuple(sorted([(l,u),(left[0],v)]))
     T[key]+=sign*s*(2 if w==1 else 1)
 return [(s,key[0][0],key[0][1],key[1][0],key[1][1]) if k!=1 else (s,*key) for key,s in T.items() if s]
def drow(a,k):
 return (boson if k!=1 else fermion)([column(i,k) for i in a])
def A(k,a,ds=(1,1)):
 return value(drow(a,k),*ds)
if __name__=='__main__':
 for j in [(1,1,2),(1,2,1),(1,2,3)]:
  a=[drow(j,k) for k in range(3)]
  print(j,[(x,y,[str(value(T,x,y)) for T in a]) for x,y in [(1,1),(1,2),(1,3),(2,1)]])
