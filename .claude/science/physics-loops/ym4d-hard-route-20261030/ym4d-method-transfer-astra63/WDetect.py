from math import factorial as fac, comb
import itertools as it,sympy as sp
def ff(n,p):return fac(n)//fac(n-p) if p<=n else 0
def con(a,i,b,j,u):
 return sum((-1)**k*comb(u,k)*ff(a-i,u-k)*ff(i,k)*ff(b-j,k)*ff(j,u-k) for k in range(u+1))
def trans(f,g,p,q):
 a,b,F=f;c,d,G=g
 M={}
 for (i,j),u in F.items():
  for (k,l),v in G.items():
   z=(i+k-p,j+l-q)
   M[z]=M.get(z,0)+u*v*con(a,i,c,k,p)*con(b,j,d,l,q)
 return a+c-2*p,b+d-2*q,{k:v for k,v in M.items() if v}
def mono(a,b,i,j):return a,b,{(i,j):1}
def tfield(n,a):
 X=(1,1,{(1,0):(-1 if n==0 else 1),(0,1):1})
 return trans(X,mono(2*a,2-2*a,a,1-a),0,0)
def mfirst(a,i):
 return trans((2,2,{(2,0):1,(1,1):-2,(0,2):1}),mono(2*a,2-2*a,a*i,(1-a)*i),0,0)
def opts(a,b):
 n,m=(2+2*a,4-2*a)
 for d in range(3):
  c=n+b*(2-2*d);e=m+(1-b)*(2-2*d)
  for f in [0,1]:
   u,v=1+2*f,3-2*f
   p=(c+u-5)//2;q=(e+v-1)//2
   if 0<=p<=min(c,u) and 0<=q<=min(e,v):yield d,f,p,q,c,e
def term(a,b,i,j,n,d,f,p,q):
 R=trans(mfirst(a,i),mono(2*b,2-2*b,b*j,(1-b)*j),d*b,d*(1-b))
 return trans(R,tfield(n,f),p,q)[2]
def trial(a,b):
 L=list(opts(a,b))
 m=[];ss=[]
 for i,j,n in it.product(range(3),range(3),[0,3]):
  H=[term(a,b,i,j,n,*k[:4]) for k in L]
  for x in range(6):
   for y in range(2):
    v=[h.get((x,y),0) for h in H]
    if any(v):
     m.append(v)
     ss.append((i,j,n,x,y))
 A=sp.Matrix(m)
 print(a,b,L,'rank',A.rank(),len(L),'null',A.nullspace())
 if not L:return
 sub=A.T.rref()[1]
 print('test',[ss[k] for k in sub])
 print(A[list(sub),:])
 return L,[ss[k] for k in sub],A[list(sub),:]
if __name__=='__main__':
 for a,b in it.product([0,1],repeat=2):trial(a,b)
