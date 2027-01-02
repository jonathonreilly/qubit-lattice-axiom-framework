# GUIDE ONLY. Vertex link costs for 4D hypercubic surfaces.
from itertools import combinations
from collections import Counter
N=range(8)
E={tuple(sorted((i,j))) for i,j in combinations(N,2) if i//2!=j//2}
def adjacent(i,j):return tuple(sorted((i,j))) in E
def counts(s,d,exclude=()):
 pool=frozenset(N)-{s}-set(exclude)
 res=Counter()
 def rec(v,rest,l):
  if v==d:res[l]+=1;return
  for i in rest:
   if adjacent(i,v):rec(i,rest-{i},l+1)
 rec(s,pool,0)
 return res
def price(c,x):return sum(n*x**l for l,n in c.items())
for d,xs in [(1,()),(2,()),(2,(4,)),(1,(4,))]:
 c=counts(0,d,xs)
 print(d,xs,c, [round(price(c,x),4) for x in [.2064,.21,.213,.216,.22,.23,.24]])
