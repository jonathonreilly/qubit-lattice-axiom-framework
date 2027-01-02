# Guide only, independently choose witness. No old rational pricing code.
from pathlib import Path
import ast,math,functools,re,sys,json
import numpy as np
L=Path(sys.argv[1]);S=Path(__file__).resolve().parent
table=(L/'ym4d-walk45-lean'/'Tables.lean').read_text()
column=lambda i:ast.literal_eval(re.search('def counts%d '%i+r'.*?:= #(.*)',table).group(1))
counts=list(map(column,range(4)))
def value(k,j,peak=0):return 4*counts[2*k][j-1][peak]+2*counts[2*k+1][j-1][peak]
N=ast.literal_eval((S/'quotient8h.log').read_text())
def readold():
 f=(L/'ym4d-e85'/'returns.tsv').read_text().splitlines()[1:]
 return [[int(q)for q in t if q!='NA']for t in list(zip(*(l.split() for l in f)))[1:3]]
old,M=readold()
opt=json.loads((L/'ym4d-walk85c-repair-check-opus'/'heat_tables.json').read_text())
O=opt['O'][:60];W=opt['W'][:60]
rho=.687
def pop(k,j):return (int(j%(4 if k==1 else 2)==0)*4+int(j%3==0)*(168 if not k or j%6==0 else 24))
@functools.lru_cache(None)
def spot(k,j):
 v=[O,M,N][k][j]-4*sum(5**(j-i-1)*pop(k,i)for i in range(2,j))
 if k==0 and j<=11:v=min(v,value(0,j))
 if k==1 and j<=10:v=min(v,value(1,j))
 if k!=0:v=min(v,spot(0,j))
 assert v>=0
 return v
@functools.lru_cache(None)
def col(k,r):
 if k and r>24:return col(k,24)*25**(r-24)
 n=r-1
 return 6*5**r+16*sum((r-i)*5**(r-i-1)*spot(k,i) for i in range(2,r))+30*(W[n]+4*sum(5**(i-1)*W[n-i]for i in range(1,n)))
@functools.lru_cache(None)
def ret(k,j):
 if k and j>23:return min(col(k,j),ret(0,j))
 v=min(spot(k,j)+6*W[j],col(k,j))
 if k:v=min(v,ret(0,j))
 return v
@functools.lru_cache(None)
def par(x,t,rounding=1e8):
 up=lambda v:math.ceil(v*rounding)/rounding
 delta=up(t**(6/13))
 h=delta**2
 a=up(max(h,delta*rho**.5))
 b=up(1-x**2/(1+x**4)*(1+delta-2*h))
 mat=np.array([[1,4,0,0,0,0],[2*b,2*b,1,0,0,0],[2*a,2*a,0,1,0,0],[2*b,2*b,0,0,1,0],[2,3,0,0,0,0],[2,2,0,0,0,1]])
 w=np.linalg.solve(np.eye(6)-x*x*mat@mat,np.ones(6))
 if min(w)<0:return 1e30,delta,a,b,w
 z=[up(q*(1.00001))for q in w]
 return max(z[0],z[5]),delta,a,b,z
def cap(b,x):
 q=b/12
 for i in (4,3,2,1):q=b/(2*(i+1)+b*q)
 h=4*(b/(4+b*b/6))**6
 y=math.log(x/q)
 return (y+4.9*(h+rho*4*x**6)+3.85*(h+4*x**6))/(2+.7*(1+rho))
@functools.lru_cache(None)
def short(x,R):
 U=2*sum(ret(0,i)*x**(2*i)for i in range(2,R))-48*x**6
 C=2*sum(ret(2,i)*x**(2*i)for i in range(2,R))-48*x**6
 J=2*sum(min(ret(0,i),col(2,i))*x**(2*i)for i in range(2,R)if i!=3)
 Z=2*sum(min(ret(1,i),ret(2,i))*x**(2*i)for i in range(2,24))
 F=[4*min(value(1,i,1) if i<=10 else col(1,i),col(2,i))*x**(2*i)for i in range(4,24)]
 G=[4*col(2,i)*x**(2*i)for i in range(4,24)]
 Q=2*col(2,24)*x**48
 return U,C,J,Z,F,G,Q
def model(x=.2029,s=.77,R=42,beta=.823,verbose=0,refund=0):
 Us,Cs,Js,Z0,F,G,Q=short(x,R)
 def terminal(d,zero):
  fac=(2*s)**(-d)
  return fac*(sum(min(p*2**d,g)for p,g in zip(F,G))+
              (4*min(d+1,4)*x**4 if zero else min(2**d,2)*32*x**6))
 tse=par(x,s)[0];tps=par(x,.5)[0];tta=par(x,1/(2*s))[0]
 Ul=2*col(0,R)*x**(2*R)*tse
 Cl=Jl=2*min(col(2,R),col(0,R))*x**(2*R)*tse
 Z=Z0+Q*tps
 Dp=terminal(0,0)+2*Q*tps
 Mp=terminal(0,1)+2*Q*tps
 D=max(terminal(d,0)for d in range(13))+2*Q*tta
 Mt=max(terminal(d,1)for d in range(13))+2*Q*tta
 td=12
 tail=(sum(G)+16*x**4)/(2*s)**td+2*Q*tta
 free=2*s-1-2*(Us+Ul)
 if free<=0:return 1,1
 b=(Mt-D)/(2*s-1)
 bp=Mp-Dp
 B=(D+2*(Js+Jl)*b)/free
 Bp=(Dp+2*(Js*bp+Jl*b+Ul*B))/(1-2*Us)
 P=Z+Us*Bp+Cs*bp+Ul*B+Cl*b-refund*(40*(1-rho**4)*x**8+(1488*(1-rho**6)+2240)*x**12)
 room=cap(beta,x)
 if verbose:
  for k,v in locals().copy().items():
   if isinstance(v,(float,int)):print(k,'%.10g'%v)
  for a in (s,.5,1/(2*s)):print(a,par(x,a))
  print('G total',sum(G),'F',sum(F),'Glast',G[-1])
  for d in range(12):print('terminal',d,terminal(d,0),terminal(d,1))
 return P-room,P
if __name__=='__main__':
 for x in np.arange(2026,2041,2)/1e4:
  val=min((*(model(x,t/100,r,.824)),t,r)for t in range(70,85)for r in range(28,55,1))
  print(x,val)
 model(verbose=1)
