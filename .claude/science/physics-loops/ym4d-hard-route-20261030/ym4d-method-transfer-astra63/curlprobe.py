from itertools import product, permutations
from collections import defaultdict
from math import factorial
from fractions import Fraction as Q
from functools import lru_cache as cache
import sys
def M(*a): return tuple(sorted(a))
def curl0(c,b,a):
 return [(-1,0,M(c,a),0,M(b)),(1,0,M(b,a),0,M(c))]
def curl2(c,b,a):
 def F(x,y):return [(1,y,x),(-1,x,y)] if x!=y else []
 parts=defaultdict(int)
 for cc,bb,t in [(c,b,-1),(b,c,1)]:
  for d in range(4):
   for (u,i,p),(v,j,q) in product(F(a,d),F(bb,d)):
    for m,n in [(M(cc,p),M(q)),(M(p),M(cc,q))]:
     parts[tuple(sorted([(i,m),(j,n)]))]+=u*v*t
 return [(s,i,m,j,n) for ((i,m),(j,n)),s in parts.items() if s]
def curl1(c,b,a):
 parts=defaultdict(int)
 for cc,bb,t in [(c,b,-1),(b,c,1)]:
  for i,j in [(a,bb),(bb,a)]:
   for u,m,n in [(1,(),(j,)),(-1,(j,),())]:
    parts[i,M(cc,*m),M(*n)]+=u*t
    parts[i,M(*m),M(cc,*n)]+=u*t
 return [(s,i,m,n) for (i,m,n),s in parts.items() if s]
@cache(None)
def edge(m):
 if any(m.count(a)%2 for a in (1,2,3)):return 0
 u,v,w=[m.count(i)//2 for i in (1,2,3)]
 d=u+v+w
 t=m.count(0)
 r=(-1)**(d+t)*factorial(d)*factorial(1+2*d+t)
 for x in (u,v,w):
  r*=factorial(2*x)//factorial(x)
 return r//factorial(1+2*d)
@cache(None)
def spin(m):
 for a in range(4):
  g=-edge(M(*m,a))
  if g:return (g,a)
 return (0,0)
@cache(None)
def gam(indices):
 s=1
 mask=0
 for i in indices:
  if (mask>>(i+1)).bit_count()%2:s=-s
  mask^=1<<i
 return 0 if mask else 4*s
def oriented(terms):
 for s,i,m,j,n in terms:
  yield s,i,m,j,n
  yield s,j,n,i,m
def boson(xs):
 A,B,C=[list(oriented(t)) for t in xs]
 tab=defaultdict(int)
 for x,i,m,j,n in A:
  for y,k,p,l,q in B:
   if j!=k:continue
   a=edge(M(*n,*p))
   if not a:continue
   for z,r,t,s,u in C:
    if l!=r or s!=i:continue
    b=edge(M(*q,*t))
    c=edge(M(*u,*m))
    tab[2+len(n+p),2+len(q+t),2+len(u+m)]+=x*y*z*a*b*c*(-1)**(len(p+t+m))
 return {k:v for k,v in tab.items() if v}
def fermion(xs):
 tab=defaultdict(int)
 A,B,C=xs
 for x,i,m,n in A:
  for y,k,p,q in B:
   a,h=spin(M(*n,*p))
   if not a:continue
   for z,r,t,u in C:
    b,j=spin(M(*q,*t))
    c,l=spin(M(*u,*m))
    if b and c:tab[3+len(n+p),3+len(q+t),3+len(u+m)]+=-2*x*y*z*a*b*c*gam((i,h,k,j,r,l))*(-1)**len(p+t+m)
 return {k:Q(v,4**3) for k,v in tab.items() if v}
def row(k,pol):
 fields=(curl0,curl1,curl2)[k]
 at=[]
 for p,(a,b) in zip(pol,[(1,2),(2,3),(3,1)]):
  us=[]
  for (c,d,e,sgn) in ([(0,a,b,1)] if p=='x' else [(0,b,a,1)] if p=='y' else [(a,b,0,1)] if p=='b' else [(0,a,b,1),(0,b,a,1)]):
   for coeff,*ys in fields(c,d,e): us.append((coeff*sgn,*ys))
  at.append(us)
 return (boson if k!=1 else fermion)(at)
def value(T,x=1,y=1):
 return sum(Q(v,(-x)**a*(-y)**b*(x+y)**c) for (a,b,c),v in T.items())
if __name__=='__main__':
 for letters in ['xy','sb']:
  for pol in product(letters,repeat=3):
   forms=[row(k,pol) for k in range(3)]
   print(''.join(pol),[str(value(T)) for T in forms],[str(value(T,1,2)) for T in forms])
   if 'x' in pol and '--tab' in sys.argv:print(forms)
