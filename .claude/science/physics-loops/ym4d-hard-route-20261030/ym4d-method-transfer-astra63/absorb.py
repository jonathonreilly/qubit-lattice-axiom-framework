from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pricetest import *
def firsthit(x=.2036,s=.74):
 _,d,a,b,_=par(x,s)
 wa=(x+x**3)/(1-x**4)*b
 wo=2*x*x/(1-x**4)*a
 wr=2*x**4/(1-x**4)
 u=2*wa+wo+wr
 # minimal state upper bounds
 sp=ss=0
 # if one or more terminal direction inside square, use exact
 def term(sp,ss,emit=False):
  out=[]
  for v in range(8):
   tot=0.
   for sign in (1,-1):
    for j in range(1,4):
     if v&(1<<((j*sign)%4-1)):tot+=x**j;break
   curr=tot+(wr+wa*(2-v%2-v//4)+wo*(1-(v//2)%2))*ss
   out.append(curr)
  q=max(out)
  if emit:print('cases',out)
  return q
 for j in range(5000):
  p=x*max(1,sp)
  q=term(sp,ss)
  sp,ss=p+2*q,2*p+q
 q=term(sp,ss,True)
 def start(ss):return 2*(x+x**3+x**2)*ss+2*x**4
 p=x*max(1,sp)
 z=2*(p+start(ss))
 broad=max(x/(1-x-4*x*u/(1-u)),0)
 # arbitrary terminal
 q0=2*(x+x*x+x**3+x**4)/(1-x**4)
 # total finish anytime in square at least one arc q0
 # at parallel start could also end now.
 # p=x*(1+p+2*q); q=q0+u*(2*p+q)
 p1,q1=np.linalg.solve([[1-x,-2*x],[-2*u,1-u]],[x,q0])
 openCost=2*p1+2*q0*(1+2*p1+q1)
 for k,v in locals().copy().items():
  if isinstance(v,(float,int)):print(k,round(float(v),8))
if __name__=='__main__':
 for x in [.2035,.204,.2045,.205]:
  firsthit(x)
