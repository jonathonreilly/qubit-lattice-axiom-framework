"""Alternate (guide only) check. Nonnegative real weights of directed paths,
with XOR bins explicit and direct geometry. Independent lineage for the 2186
heat arrays matched to the published SHA-256 in that row.
"""
from pathlib import Path
import sys, re, ast, hashlib, json, resource
S=Path(__file__).resolve().parent
sys.path.insert(0,str(S))
L=Path(sys.argv[1])
import quotient as Q
import numpy as np
def basis(name):
 s=(L/'ym4d-walk45-lean'/'Basis.lean').read_text()
 ns=ast.literal_eval(re.search('def '+name+r'[^=]*= #(.*)',s).group(1))
 def decode(x):
  d=[(x>>(i*4))%4 for i in range(4)]
  return tuple(j//2 for j in d),next(i for i,j in enumerate(d) if j%2)
 return list(map(decode,ns))
sel=basis('selected')
oth=basis('otherLinks')
assert sorted(sel)==Q.selected and sorted(oth)==Q.other
def transform(delta,c):
 if c==4:return sum(a*b for a,b in zip(delta,(1,17,149,751)))
 return delta[c]
def laneheat():
 sh=[];counts=[]
 for axis in range(5):
  N=2048 if axis==4 else 127
  shifts=[];h=[1]+[0]*31;g=[0]*32;coef=[]
  b=288; cap=(1<<(b*N))-1; mask=(1<<b)-1
  for i in sel:
   for v,d,marks in Q.board[Q.selected.index(i)]:shifts.append((sel.index(Q.selected[v]),b*((-transform(d,axis))%N)))
  sh.append([d for _,d in shifts])
  for n in range(119):
   if n%2==0:
    if axis==4:coef.append(h[0]&mask)
    else:
     r=[x for x in range(-n//2,n//2+1) if x!=0]
     coef.append(max([0]+[sum((h[0]>>(b*(x%N)))&mask for x in r if x%p==0) for p in range(13,n//2+1)]))
   a=[-(6 if n==1 else 5)*x for x in g]
   for i,(v,m) in enumerate(shifts):a[i//6]+=((h[v]<<m)&cap)+(h[v]>>(N*b-m))
   g,h=h,a
  counts.append(coef)
 ref=L/'ym4d-walk85c-repair-check-opus'
 r=json.loads((ref/'heat_tables.json').read_text())
 s=json.loads((ref/'theirs_tables.json').read_text())
 assert r['O'][:60]==s['folded'][:60]==counts[4]
 assert r['W'][:60]==s['wrap'][:60]==list(map(sum,zip(*counts[:4])))
 def array(a):return '#['+','.join(map(str,a))+']'
 full='namespace WalkRepair2186.Heat\ndef values : Array (Array Nat) := '+array(map(array,counts))+'\ndef shifts : Array (Array Nat) := '+array(map(array,sh))+'\nend WalkRepair2186.Heat\n'
 h=hashlib.sha256(full.encode()).hexdigest()
 print('HeatCounts.lean matches two cited tables plus receipts.txt line 7',h,flush=True)
 assert h==(L/'ym4d-walk85c-repair/receipts.txt').read_text().splitlines()[6].split()[-1]
def cross():
 totals=ast.literal_eval((S/'quotient8h.log').read_text())
 tags=ast.literal_eval(re.search(r'def tag : Array Nat := #(.*)',(S/'QheatMean.lean').read_text()).group(1))
 tags=[tags[oth.index(j)] for j in Q.other]
 root=Q.selected.index(sel[0])
 # f[i,k] counts walks arriving at i by the reverse of arc k, with no coding of signed paths.
 f=np.zeros((32,6,257,256))
 ks=[]
 for i,row in enumerate(Q.board):
  for k,(v,d,q) in enumerate(row):
   l,=[j for j,(a,e,r) in enumerate(Q.board[v]) if a==i and all(x==-y for x,y in zip(d,e))]
   mark=tags[q[0][0]]^tags[q[1][0]]
   ks.append((i,k,v,l,sum(x*y for x,y in zip(d,(1,7,19,43))),np.arange(256)^mark))
 g=np.empty_like(f); expected=[]
 for n in range(1,47):
  net=f.sum(axis=1)
  if n==1:net[root,0,0]=1
  for i,k,v,l,step,flip in ks:
   g[v,l]=np.roll((net[i]-f[i,k])[:,flip],step,axis=0)
  f,g=g,f
  if n%2==0:
   w=f[root,:,0,0].sum()
   exact=totals[n//2]; e=abs(w-exact)/max(1,exact)
   print(n,'%.15g'%w,'err',e,flush=True)
   expected.append(e)
 assert max(expected)<1e-13
 print('maxerr',max(expected),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
if __name__=='__main__':
 laneheat()
 cross()
