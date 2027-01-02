from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import pivotmodel as m
from pivotmodel import *
@functools.lru_cache(None)
def adj(x,a):
 # a = max(h,sqrt(h*rho)), h=t^gamma; calculate t again. conditional C. 
 h=a*a/.687 if a<.687 else a
 b=1-2*x*x/(1+x**4)*(1-math.sqrt(h))
 M=np.array(matrix(a))
 M[1,:2]*=b;M[3,:2]*=b
 u=np.zeros((6,6));u[:5,:5]=M;u[5]=[2,2,0,0,0,1]
 f=np.linalg.solve(np.eye(6)-x*x*u@u,np.ones(6))
 return float(max(f)) if min(f)>0 else math.inf
def run(v):
 m.T=adj
 for z in v:
  print('Z',z)
  for x in [.201,.2015,.202,.2025,.2028,.203,.2034,.2038,.2042,.2046,.205]:
   print(x,min((v,s,R,w)for s in [t/100 for t in range(65,89)] for R in (36,40,44,48,52,56,60)for v,w in [rule(x,s,z,R=R)]))
if __name__=='__main__':
 m.T=adj
 rule(.203,.76,.004,R=53,verbose=True)
 run([-1,.008,.004,.002])
