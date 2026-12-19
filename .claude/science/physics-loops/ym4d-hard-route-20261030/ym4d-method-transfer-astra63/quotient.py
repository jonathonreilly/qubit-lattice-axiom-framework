# guides. Geometry reconstructed directly from the axis rule with basepoints
from itertools import product
from functools import reduce
import numpy as np,operator
def c(t,i):return reduce(operator.xor,([i]+[[0,2,3,1][i^j] for j in range(4) if t[j]&1]))
def add(t,i,x=1):return tuple(a+(x if k==i else 0) for k,a in enumerate(t))
def low(t):return tuple(a%2 for a in t)
def upper(t):return tuple(a//2 for a in t)
links=[(t,i) for t in product(range(2),repeat=4) for i in range(4)]
selected=[e for e in links if c(*e)<2]
other=[e for e in links if c(*e)>=2]
board=[]
for t,i in selected:
 row=[]
 for j in range(4):
  if i==j:continue
  for sign in (+1,-1):
   b=t if sign==1 else add(t,j,-1)
   l=[(add(t,j,sign),i),(b,j),(add(b,i),j)]
   k=[x for x in l if c(*x)<2]
   (s,d),=k
   assert len(k)==1 and d in (i,i^1,i^2)
   q=[(other.index((low(w),z)),upper(w)) for w,z in l if c(w,z)>=2]
   row.append((selected.index((low(s),d)),upper(s),q))
 board.append(row)
def reduce_basis(rows):
 B={}
 for v in rows:
  while v:
   k=v.bit_length()-1
   if k in B:v^=B[k]
   else:B[k]=v;break
 return B
def cycles(augment=True):
 seen={0:0}; stack=[0]
 while stack:
  v=stack.pop()
  for j,d,q in board[v]:
   b=sum(1<<u for u,_ in q) ^ (sum((a%2)<<(32+i) for i,a in enumerate(d)) if augment else 0)
   if j not in seen:seen[j]=seen[v]^b;stack.append(j)
   else: yield seen[v]^b^seen[j]
 assert len(seen)==32
def simulate(nbits,steps=50,N=257,weights=(1,7,19,43),labels=None,seed=45,st=0):
 roots=np.zeros(steps//2+1)
 data=np.random.default_rng(seed).integers(0,2**nbits,32) if labels is None else np.array(labels)
 a=np.arange(2**nbits)
 a0=np.array([1.-2*(i.bit_count()%2) for i in a])
 # batches vectorized
 offs=[(i,j,sum(v*w for v,w in zip(weights,d)),int(data[q[0][0]]^data[q[1][0]])) for i,row in enumerate(board) for j,d,q in row]
 for start in range(0,len(a),8):
  b=a[start:start+8]
  H=np.zeros((32,N,len(b))); H[st,0]=1.
  G=H*0.
  signs=[(i,j,d,a0[c&b])for i,j,d,c in offs]
  roots[0]+=len(b)
  for t in range(1,steps+1):
   U=G*(-(6 if t==2 else 5)/25)
   for i,j,d,s in signs:U[i]+=np.roll(H[j],-d,axis=0)*(s/5.)
   G,H=H,U
   if t%2==0:roots[t//2]+=sum(H[st,0])
 return roots/len(a)
if __name__=='__main__':
 for bit in (True,False):print(bit,len(reduce_basis(cycles(bit))),sorted(reduce_basis(cycles(bit))))
 print('rank',len(selected),len(other))
 for n in (0,4,6,8):
  a=simulate(n,48,191)
  print(n,' '.join('%.3g'%v for v in a))
