from itertools import combinations, product
from fractions import Fraction as Q
from functools import reduce
from math import gcd,lcm
V={'xxx':(16,101,368),'xxy':(40,226,256),'xyx':(-20,-107,-320),'yxx':(10,46,400),'ssb':(8,12,-96),'sbs':(-172,-960,-2688),'sbb':(-60,-360,288),'bbb':(28,128,-64),'pair':(1,6,12)}
goal=(1,11,62)
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def plus(x,y):return tuple(a+b for a,b in zip(x,y))
def scale(t,x):return tuple(t*a for a in x)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def det(x,y,z):
 return sum(x[i]*(y[(i+1)%3]*z[(i+2)%3]-y[(i+2)%3]*z[(i+1)%3]) for i in range(3))
def comb(trip):
 a,b,c=map(V.get,trip)
 D=det(a,b,c)
 if D:
  us=det(goal,b,c),det(a,goal,c),det(a,b,goal)
  g=gcd(*us,D)
  return [*(x//g for x in us),D//g]
print(sorted([(c,t) for t in combinations(V,3) if (c:=comb(t))],key=lambda p:max(abs(a) for a in p[0][:3]))[:14])
def find():
 for k in range(1,20):
  L=[(i,j) for i in range(k+1) for j in range(-k,k+1) if gcd(i,j)==1 and (i or j>0)]
  P=(V['xxx'],V['yxx'],V['xyx'],V['xxy'])
  for (a,b),(c,d),(e,f) in product(L,repeat=3):
   vec=(a*c*e-b*d*f,b*c*e-a*d*f,a*d*e-b*c*f,a*c*f-b*d*e)
   x,y,z=tuple(sum(r*t[i] for r,t in zip(vec,P)) for i in range(3))
   if x and 11*x==y and 62*x==z:
    print(k,a,b,c,d,e,f,x);return
  if k>5:break
find()
