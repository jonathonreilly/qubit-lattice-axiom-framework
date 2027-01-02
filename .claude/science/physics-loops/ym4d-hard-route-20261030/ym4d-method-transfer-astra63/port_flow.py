"""Guide, one-thread dense response of the three-match system."""
import itertools
import numpy as np
from collections import Counter
P=list(itertools.product(range(8),repeat=3))
def near(p,i,d):return tuple((x+(d if j==i else 0))%8 for j,x in enumerate(p))
edges=[(p,near(p,i,d)) for p in P if sum(p)%2==0 for i in range(3) for d in [-1,1]]
def CD(p):return len(set(x%2 for x in p))==1
ind={p:i for i,p in enumerate(P)}
sel=[(p,q) for p,q in edges if not(CD(p) or CD(q))]
ids={frozenset(e):i for i,e in enumerate(sel)}
other=[(p,q) for p,q in edges if CD(p) or CD(q)]
faces=[]
for p in P:
 for i,j in itertools.combinations(range(3),2):
  a,b=near(p,i,1),near(p,j,1)
  c=near(a,j,1)
  pair=[ids[e] for e in [frozenset(x) for x in [(p,a),(p,b),(a,c),(b,c)]] if e in ids]
  assert len(pair)==2
  faces.append(pair)
M=len(sel)
G=np.zeros((M,M));B=np.zeros((len(P),len(P)))
for a,b in faces:G[a,b]=G[b,a]=1
for x,y in other:
 a,b=ind[x],ind[y]
 B[a,b]=B[b,a]=1
def green(A,h):
 return (1-h*h)*np.linalg.inv(np.diag(1+(A.sum(axis=1)-1)*h*h)-h*A)
def init(h,hh=None):
 gs=green(G,h)
 gb=green(B,h if hh is None else hh)
 R,T=[gb[np.ix_(a,a)]-np.eye(M) for a in zip(*[(ind[x],ind[y]) for x,y in sel])]
 return gs,R,T
def flop(A,B):
 return np.sum(A*B.T)
def guide(h,u,hh=None):
 H,R,T=init(h,hh)
 D=R*T
 D0=G*(h if hh is None else hh)**2
 D1=D-D0
 X=H@D
 X0=H@D0
 X1=H@D1
 print('h,u,hh',h,u,hh,'rows',H[0].sum(),R[0].sum(),T[0].sum(),D[0].sum(),X[0].sum())
 print('1copy k2','all, exc',*[2*u**2*flop(d,H) for d in [D,D1]])
 print('2copy k4 mixed regular',*[2*u**4*flop(A,A) for A in [D,X]])
 print('2copy k4 mixed squares xc',2*u**4*flop(X0,X0), 'through errors', 4*u**4*flop(X1,X0),'both errors',2*u**4*flop(X1,X1))
 N=H-np.eye(M)
 print('k2 exc types R=0',np.max(D1),np.sum(D1),np.max(D1/(1+D0)))
 F=(H+N)@(R+T)
 print('N+R rate',np.sqrt(F[0].sum()*.5)*u)
if __name__=='__main__':
 for h,u in [(.2063784701,)*2,(.2125,.20638),(.217,.216),(.224,.216),(.232,.218),(.24,.217)]:guide(h,u)
