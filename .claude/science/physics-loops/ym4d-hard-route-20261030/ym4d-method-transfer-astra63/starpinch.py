# guide. Triangle plus a cycle through it with edge disjointness.
import itertools
from collections import Counter
T=(0,2,4)
def rec(l):
 for c in itertools.permutations(range(8),l):
  if c[0]!=min(c) or c[1]>c[-1]:continue
  n=len(set(T)&set(c))
  if n and all(a//2!=b//2 and not(a in T and b in T) for a,b in zip(c,c[1:]+c[:1])): yield n
counts={l: Counter(rec(l)) for l in range(3,9)}
print(counts)
def test(r,m):
 a=[2/m*sum((4,17,60,160,280,248)[i]*(r*m)**(i+2) for i in range(6)),.5/m**3*(1+4*sum((c[1]+2*c[2]+4*c[3]/3)*(r*m)**l for l,c in counts.items()))]
 return a
for beta in (.7,.75,.78,.79,.8,.81,.816,.822,.85):
 r=beta/(4+beta**2/6)
 print(beta,r,min((max(test(r,m*.001)),m*.001,test(r,m*.001)) for m in range(793,1550)))
