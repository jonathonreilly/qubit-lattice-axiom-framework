from WDetect import *
from ZKGen import emit,check,D
def six(t):
 a,b=t
 L=[]
 for f in [0,1]:
  m,n=1+2*f,3-2*f
  p=(m+3-a)//2;q=(n+3-b)//2
  if 0<=p<=min(m,3) and 0<=q<=min(n,3):L.append((f,p,q))
 rows=[];A=[]
 for i,j,v in it.product(range(3),range(3),[0,3]):
  H=trans(mono(2,2,i,j),(1,1,{(0,1):1,(1,0):-1}),0,0)
  C=[trans(H,tfield(v,f),p,q)[2] for f,p,q in L]
  for x,y in it.product(range(a+1),range(b+1)):
   r=[z.get((x,y),0) for z in C]
   if any(r):
    rows.append((i,j,v,x,y));A.append(r)
 M=sp.Matrix(A)
 J=list(M.T.rref()[1])
 print('six',t,L,[rows[j] for j in J],M[J,:])
 return L,[rows[j] for j in J],M[J,:]
if __name__=='__main__':
 for t in [(2,0),(6,0),(2,2),(4,2)]:six(t)
