from quotient import *
from collections import defaultdict,Counter
import itertools,functools
root=selected[0]
def shift(e,d):return (tuple(a+2*b for a,b in zip(e[0],d)),e[1])
@functools.lru_cache(None)
def row(u):
 r,dx=selected.index((low(u[0]),u[1])),upper(u[0])
 forder=lambda t:tuple(v+w for v,w in zip(dx,t))
 return tuple((shift(selected[v],forder(d)),frozenset(shift(other[j],forder(b)) for j,b in q))for v,d,q in board[r])
def paths(u,n,no=None):
 if not n:yield (u,),frozenset();return
 for v,m in row(u):
  if v==no:continue
  for t,k in paths(v,n-1,u):yield (u,)+t,m^k
def sym(u,v):
 return '-' if u[1]==v[1] else str(u[1]^v[1])
def word(t):
 return ''.join(sym(u,v)for u,v in zip(t,t[1:]))
def cycled(t):
 return ''.join(sym(u,v) for u,v in zip(t,t[1:]))
def key(t):
 s=word(t); return min(a[i:]+a[:i] for i in range(len(s))for a in(s,s[::-1]))
def extent(t):
 return sorted(max(u[0][j]for u in t)-min(u[0][j]for u in t) for j in range(4))
def marked(m):
 return tuple(sorted((low(t),j)for t,j in m))
def simple(t):return len(set(t))==len(t)
def tag(t):
 return ''.join('%s%s'%(u[1],','.join(map(str,u[0]))+' ')for u in t)
def rnk(a):return len(reduce_basis(a))
if __name__=='__main__':
 print('root',root,'neighbors',row(root))
 for n in (4,6,8):
  D=defaultdict(set); H=Counter(); R=[]
  for t,m in paths(root,n):
   if t[-1]!=root or t[1]==t[-2]:continue
   i=(key(t),len(m),simple(t[:-1]))
   H[i]+=1
   D[i].add(m)
   R.append(reduce(operator.xor,(1<<other.index(e)for e in marked(m)),0))
  print(n,len(H),sum(H.values()),rnk(R))
  for i,v in H.most_common(28):
   print(i,v,len(D[i]))
  if n==6:
   for i in H:
    for t,m in paths(root,6):
     if t[-1]==root and t[1]!=t[-2] and i==(key(t),len(m),simple(t[:-1])):print(i,tag(t),'mark',tag(sorted(m)));break
 for n in range(2,7):
  D=defaultdict(list)
  for t,m in paths(root,n):D[t[-1]].append((t,m))
  print('paths',n,sum(map(len,D.values())),len(D),Counter(map(len,D.values())).most_common(12))
  print('single',sum(len(u)==1 for u in D.values()),'full',sum(len(u)==len(set(m for _,m in u))for u in D.values()),'totalmarks',sum(len(set(m for _,m in u)) for u in D.values()))
  d=Counter()
  if n<=4:
   for z,values in D.items():
    for (t,m),(u,g)in itertools.combinations(values,2):
     if len(set(t[1:-1])&set(u[1:-1])):continue
     d[(key(t+u[::-1][1:]),len(g^m))]+=1
   print(d.most_common(14))
