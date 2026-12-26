from math import gcd
from itertools import product
from heapq import nsmallest
def L(k):
 return [(a,b) for a in range(k+1) for b in range(-k,k+1) if gcd(a,b)==1 and (a or b>0)]
R=[(16,101,368),(10,46,400),(-20,-107,-320),(40,226,256)]
T=[(y-11*x,z-62*x) for (x,y,z) in R]
def solve(k):
 for (a,b),(c,d) in product(L(k),repeat=2):
  U1=(a*c,b*c,a*d,-b*d)
  U2=(-b*d,-a*d,-b*c,a*c)
  p,q,r,s=[sum(z*t[i] for z,t in zip(U,T)) for U in (U1,U2) for i in (0,1)]
  if p*s!=q*r: continue
  f,e=(p,-r) if p or r else (q,-s)
  g=gcd(e,f)
  if not g:print('any',a,b,c,d);continue
  e//=g;f//=g
  if e<0 or e==0 and f<0:e=-e;f=-f
  if max(e,abs(f))>k:continue
  x,y,z=[sum((e*t+f*u)*v[i] for t,u,v in zip(U1,U2,R)) for i in (0,1,2)]
  assert y==11*x and z==62*x
  if x:
   v=a,b,c,d,e,f
   yield sum(abs(t) for t in v),v,x
print(nsmallest(25,solve(24)))
