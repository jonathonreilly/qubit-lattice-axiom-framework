from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from priceguide2 import *
def radi(x,t,v=0):
 _,d,a,b,_=par(x,t)
 if v:
  a=t**(12/13); b=1-2*x**2/(1+x**4)*(1-a)
 T=np.array([[1,4,0,0,0],[2*b,2*b,1,0,0],[2*a,2*a,0,1,0],[2*b,2*b,0,0,1],[2,3,0,0,0]])
 return max(np.abs(np.linalg.eigvals(T)))*x
def ideal(x,s,mode=0):
 u=x/radi(x,s,mode)
 return sum(2*ret(0,j)*x**(2*j)*radi(u,s,mode)**max(0,2*j-3) for j in range(2,58))-48*x**6
if __name__=='__main__':
 for x in [.2033,.204,.205,.206,.207,.208,.209,.210]:
  print('price',x,'cap at endpoints',*(round(cap(k,x),5)for k in [.8245,.83,.84,.85]))
  for s in [.50,.55,.60,.65,.70,.75]:
   r=radi(x,s)
   v=radi(x,s,1)
   def su(z):
    a=2*sum(ret(0,j)*x**(2*j)*z**max(0,2*j-3)for j in range(2,58))-48*x**6
    return round(a,4)
   print(s,round(r,4),round(v,4),su(r/(5*x)),su(v/(5*x)))
