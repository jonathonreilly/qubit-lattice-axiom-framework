from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pivotpair import *
import functools
for f in ['ray','paired','finite','ramp']:
 globals()[f]=functools.lru_cache(None)(globals()[f])
def vertpi(r,shrink=.002):
 if r<2:return 0
 # guides . pi use 8 bit estimator table
 a=[1,0,.0064,.00256,.00103,.000398,.000177,.0000837,.0000441,.0000248,.0000151,.00000989,.00000696,.00000521,.00000412,.00000342,.00000295,.00000262,.00000238,.00000221,.00000208,.00000198,.0000019,.00000184,.00000179]
 # adjust difference approx 2e-6 alias
 return (max((min(24,r)/r)**2*(a[min(24,r)]-1.6e-6),0)+shrink*lo(r)/25**r)*25**r
def Vpi(r,z):
 return (finite(2,r) if r<24 else paired(2,r)) if z==-1 else vertpi(r,z)-4*sum(5**(r-j-1)*cyl(2,j) for j in range(2,r))
@functools.lru_cache(None)
def Dpi(r,z):
 if z==-1:return paired(2,r)
 n=r-1
 return 6*5**r+16*sum((r-j)*5**(r-j-1)*Vpi(j,z) for j in range(2,r))+30*(ref['W'][n]+4*sum(5**(i-1)*ref['W'][n-i] for i in range(1,n)))
def a(t):return patched(.2,t)[0]
def rule(x=.203,s=.75,z=.002,beta=.8223,R=40,Lm=24,rl=24,Tfix=1,verbose=False):
 A=T(x,a(s))*Tfix
 U=np.array([0. if j<2 else fo(j)*x**(2*j) for j in range(R)])
 U[3]-=24*x**6
 Us=2*U.sum();Ul=2*co(R)*x**(2*R)*A
 X=Us+Ul
 pm=[0. if j<2 else Dpi(j,z) if j<=rl else Dpi(rl,z)*25**(j-rl) for j in range(max(R,Lm))]
 J=[0. if j<2 else min(U[j],pm[j]*x**(2*j)) for j in range(R)]
 C=[0. if j<2 else min(J[j],(Vpi(j,z)+ref['W'][j]-(24 if j==3 else 0))*x**(2*j)) if j<=rl else J[j] for j in range(R)]
 Js=2*sum(J);Cs=2*sum(C);Jl=2*min(co(R),pm[rl]*25**(R-rl))*x**(2*R)*A
 tms=T(x,a(.5));tma=T(x,a(1/(2*s)))
 Q=2*Dpi(Lm,z)*x**(2*Lm)
 Z=2*sum(min(finite(1,j),fo(j))*x**(2*j) for j in range(2,Lm))+Q*tms
 H=[4*min(coeff(j,1,True) if j<=10 else paired(1,j),pm[j])*x**(2*j) for j in range(4,Lm)]
 D0=sum(H)+4*x**4+2*Q*tms
 D=sum(H)+32*x**6+2*Q*tms
 def terminal(d,zero,t):
  return (sum(min(ps*2**d,4*pm[j]*x**(2*j)) for j,ps in enumerate(H,4))+(min(d+1,4)*4*x**4 if zero else 32*x**6))/(2*s)**d+2*Q*t
 D1=max(terminal(d,False,tma)for d in range(13));D2=max(terminal(d,True,tma)for d in range(13))
 b=(D2-D1)/(2*s-1)
 B=(D1+2*(Js+Jl)*b)/(2*s-1-2*X) if X<s-.5 else math.inf
 b0=D0-D
 B0=(D+2*(Js*b0+Jl*b+Ul*B))/(1-2*Us)
 P=Z+Us*B0+Cs*b0+Ul*B+Jl*b-.00009
 if verbose:
  for k,v in locals().copy().items():
   if isinstance(v,(float,int)):print(k,round(float(v),8))
 return (float(P),float(cap(beta,x)-P)) if math.isfinite(P) else (math.inf,-math.inf)
if __name__=="__main__":
 rule(verbose=True)
 for z in (-1,.004,.001,.0003):
  print('Z',z)
  for x in [.201,.2015,.202,.2025,.2028,.203,.2032,.2035,.2038]:
   print(x,min((v,s,R,w)for s in [t/100 for t in range(67,88)] for R in (32,36,40,44,48) for v,w in [rule(x,s,z,R=R)]))
