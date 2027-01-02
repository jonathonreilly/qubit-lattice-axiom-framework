# guide numerical pricing
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pivotcalc import *
def ramp(j):
 p=[.0048,.014655,.019225,.022417,.024653,.026315]
 Q,i=(1.023,3) if j<20 else (1.607,5)
 return math.prod((1-p[k]/(Q+1/.313))**(max(0,2*j-4-2*k) if k==i else min(2,max(0,2*j-4-2*k))) for k in range(i+1))
def get(x,N=180,R=44):
 ds=np.arange(N)
 ord=np.array([0. if j<2 else fo(j)*x**(2*j) if j<R else co(R)*x**(2*R)*(5*x)**(2*(j-R))*ramp(j-R) for j in range(N)])
 ord[3]-=24*x**6
 w=(5*x)**2
 mark=np.array([0. if j<2 else min(finite(1,j),fo(j))*x**(2*j) if j<24 else paired(1,24)*x**48*w**(j-24)*ramp(j-24) for j in range(N)])
 pre=np.array([0. if j<2 else min(finite(2,j),fo(j))*x**(2*j) if j<24 else paired(2,24)*x**48*w**(j-24)*ramp(j-24) for j in range(N)])
 pre[3]-=24*x**6
 hit=np.array([0. if j<4 else (coeff(j,1,True) if j<11 else paired(1,j))*x**(2*j) if j<24 else mark[j] for j in range(N)])
 jcap=np.array([0. if j<2 else min(paired(2,j)*x**(2*j),ord[j]) if j<24 else pre[j] for j in range(N)])
 return [2*ord,2*mark,2*pre,4*hit,2*jcap]
def test(beta,x,N=180):
 r=cap(beta,x)
 U,Z,C,H,J=[sum(v) for v in get(x,N)]
 P=Z+U*(H+32*x**6)/(1-2*U)+(4*x**4-32*x**6)*(C+2*U*J/(1-2*U))-.00009 if U<.5 else 10
 print('N',N,*(round(float(v),7) for v in [U,Z,H,C,J,P,r-P]))
if __name__=='__main__':
 for x in (.201,.2015,.202,.2025,.203):
  print('x',x,'beta .8223',cap(.8223,x))
  for n in (24,35,45,60,80,100,125,150,200,300,500):
   test(.8223,x,n)
