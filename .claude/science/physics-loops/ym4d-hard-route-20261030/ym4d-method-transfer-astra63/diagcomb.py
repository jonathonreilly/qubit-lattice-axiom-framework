import os,sys
sys.path.insert(0,os.path.dirname(__file__))
from diagprobe import *
def det(x,y,z):
 return sum(x[i]*(y[(i+1)%3]*z[(i+2)%3]-y[(i+2)%3]*z[(i+1)%3]) for i in range(3))
def av(trip):
 a,b,c=map(V.get,trip)
 D=det(a,b,c)
 if D:
  us=det(goal,b,c),det(a,goal,c),det(a,b,goal)
  g=gcd(*us,D)
  return [*(x//g for x in us),D//g]
from math import gcd,lcm
from itertools import combinations
T=[[drow(j,k) for k in range(3)] for j in [(1,1,2),(1,2,1),(1,2,3)]]
V={};sizes={}
goal=(1,11,62)
def simp(a):
 den=lcm(*[Q(j).denominator for j in a])
 t=[int(den*j) for j in a];d=gcd(*t)
 if not d:return
 return tuple(j//d for j in t),Q(d,den)
for x,y in [(1,1),(1,2),(2,1),(1,3),(3,1)]:
 a,b,c=[[value(t,x,y) for t in row] for row in T]
 d=[-value(t,y,x) for t in T[0]]
 for i,us in enumerate([a,b,c,d,[u+v+w for u,v,w in zip(b,c,d)],[u+v for u,v in zip(b,d)]]):
  if not any(us):continue
  u,t=simp(us)
  key=(x,y,['112','121','123','122','12*','12+'][i])
  V[key]=u;sizes[key]=t
  print(key,u,t)
print(sorted([(c,t) for t in combinations(V,3) if (c:=av(t))],key=lambda p:max(abs(a) for a in p[0][:3]))[:10])
for key in [(1,1,'112'),(1,1,'121'),(1,2,'112'),(1,2,'121')]:
 print(key,av([(1,1,'12*'),key,(1,2,'123')]))
