from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from quotient import *
from collections import Counter
def through(n):
 C=Counter(); V=Counter()
 for s,row in enumerate(board):
  for a,(t,d,q) in enumerate(row):
   if 0 not in [k for k,r in q]:continue
   cell=tuple(-r for r in next(x for k,x in q if not k))
   def rec(dep,vertices,mark):
    (v,w)=vertices[-1]
    if dep==n:
     if (v,w)==(s,cell) and vertices[-2]!=vertices[1]:
      C[mark]+=1; V[frozenset(h for h in mark if type(h)==int)]+=1
     return
    for j,(u,e,f) in enumerate(board[v]):
     if not dep and j!=a:continue
     new=(u,tuple(p+b for p,b in zip(w,e)))
     if dep and new==vertices[-2]: continue
     delta=frozenset([l for l,h in f]+[(l,tuple(p+b for p,b in zip(w,h))) for l,h in f])
     rec(dep+1,vertices+[new],mark^delta)
   rec(0,[(s,cell)],frozenset())
 return C,V
for n in (4,6,8,10):
 C,V=through(n);print(n,'sum',sum(V.values()),'zero full / residue',C[frozenset()],V[frozenset()], 'maxes',max(v for k,v in C.items() if k),max([0]+[v for k,v in V.items() if k]),'most common residue',Counter(V.values()).most_common(6))
