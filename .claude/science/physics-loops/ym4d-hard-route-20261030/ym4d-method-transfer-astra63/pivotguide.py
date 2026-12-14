# Floating guides for new pivot & collision bounds; old tables not proofs.
from pathlib import Path
import sys,math,ast,re
L=Path.home()/".ym-placeholder" if False else Path(sys.argv[1])
src=(L/'ym4d-walk85c/Walk85c.lean').read_text()
def arr(name):return ast.literal_eval(re.search(r'def '+name+r'.*?:= #(.+)',src).group(1))
P=[arr('paths'+c)[::2] for c in 'OMC']
C=[arr('counts%d'%k) for k in range(4)]
def coeff(i,k,p=False):
 return 4*C[2*k][i-1][int(p)]+2*C[2*k+1][i-1][int(p)]
def cyl(k,i):return 4*(i%(4 if k==1 else 2)==0)+(0 if i%3 else (168 if not k or i%6==0 else 24))
def ray(k,i):
 v=P[k][i]-4*sum(5**(i-j-1)*cyl(k,j) for j in range(2,i))
 if not k and i<=11:v=min(v,coeff(i,0))
 if k==1 and i<=10:v=min(v,coeff(i,k))
 return v if k==0 else min(v,ray(0,i))
def wind(i):return 240*8**(2*i)*(.16)**26 if i>=13 else 0
def paired(k,r):
 return (6*5**r+5*wind(r)+16*sum((r-i)*5**(r-i-1)*ray(k,i) for i in range(2,r)))
def finite(k,i):return min(ray(k,i)+wind(i),paired(k,i))
def vals(x):
 print('x',x)
 for k in range(3):
  print(k,[(r,round(2*sum(finite(k,i)*x**(2*i) for i in range(2,r))-(48*x**6 if k!=1 else 0),8),'%.2g'%(2*paired(k,r)*x**(2*r))) for r in (8,12,16,20,22,24,*([] if k else [26,29]))])
 print('H',4*(sum(coeff(i,1,True)*x**(2*i) for i in range(4,11))+sum(paired(1,i)*x**(2*i) for i in range(11,24))))
def patched(x,t=.75,g=12/13,ad=True):
 a=max(t**g,math.sqrt(t**g*.687))
 p=(1+x**6)/((1+x*x)*(1+x**4))
 b=((1-2*(1-p)*(1-t))**g if ad else 1.)
 Q=(2*b*(x+x**3)+2*a*x*x+2*x**4)/(1-x**4)
 R=Q*(1+4*x/(1-x))
 J=1+2*x/(1-x)
 return (a,b,1-R,J+2*J**2*Q/(1-R) if R<1 else 1e80)
if __name__=='__main__':
 for x in (.2,.201,.202,.203,.204,.205,.206,.2087):
  vals(x)
  print('Green',[(t,*(round(i,4) if i<1e5 else -1 for i in patched(x,t))) for t in (.5,.6,.65,.7,.75,.8,.85,.9)])
