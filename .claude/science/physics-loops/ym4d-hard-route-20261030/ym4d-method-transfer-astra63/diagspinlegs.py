import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from diagprobe import *
def terms(i):
 j=i%3+1
 for r,l,s in [(0,i,1),(0,j,-1),(i,j,1),(i,0,-1),(j,0,1),(j,i,-1)]:
  cols=[]
  for u in range(3):
   h=(r,)*u;t=(r,)*(2-u)
   a=2*s*(2 if u==1 else 1)
   cols.append((a,l,M(l,*h),M(*t)))
   cols.append((-a,l,M(*h),M(l,*t)))
  yield cols
def vol(a,b,c,R):
 x=2**0*(R*(1+R))**9*64*value(fermion([a,b,c]),1,R)
 assert x.denominator==1
 return int(x)
for b,c,r in [(1,2,1),(2,1,1),(2,3,2)]:
 u=[vol(t,sum(terms(b),[]),sum(terms(c),[]),r) for t in terms(1)]
 print(b,c,r,u,sum(u))
