"""Guide only.  T2 thin tail, T3 smoothed threshold, and two separating examples of the checker.
Criteria (fixed first):
 T2 A/d at the largest t within 0.01 of (2^(5/3)-1-3^(2/3))/(2^(2/3)-1)=0.1612; h_k>0.15 for all levels k>=5; no t0 qualifies in (2).
 T3 h_k*2^(k/2) max/min<3 over the top five levels; (2) holds.
 E1 (unbounded d without late dip): min over t>=T of Y/Y_ref does not tend to 0 while d at successive peaks grows.
 E2 (M and entry with Y increasing without bound): waiting time (in doublings) from every visit to [d*+1,d*+3] to a reading >= d*+4
    stays bounded over the whole ladder, peaks above any level recur, and log Y at the end is far above its start.
"""
from spectral import *
import time
t0=time.time()
lim=(2**(5/3)-1-3**(2/3))/(2**(2/3)-1)
# T2: s range from 2^-26 to 2^8
pts=density(lambda s: math.log(1-0.3/math.log(math.e+math.sqrt(s)))-1.0/s,-10*M,8*M)
sp=Spec("g*exp(-1/s)",pts,0.0)
lev,rows=analyse(sp,-5*M,17*M)
i,d,A=rows[-1]
print("T2: t=2^%.1f d=%.2f A/d=%.5f limit=%.5f"%(i/M,d,A/d,lim), "h_k>0.15 for k>=5:",all(v>0.15 for k,v in lev.items() if k>=5), "criterion", abs(A/d-lim)<0.01)
print("    d*t^(-2/3)/(b(2^(2/3)-1)) at end:", d/((2.0**(i/M))**(2/3)*3*2**(-2/3)*(2**(2/3)-1)))
# T3: threshold exp(-1/(s-1)), direct quadrature in u=s-1 on log grid
class Smooth:
    name="exp(-1/(s-1)) above s=1"; mW=1.0
    def __init__(self):
        self.p=[]
        for n in range(-9*24,8*24+1):
            u=2.0**(n/24); s=1+u
            self.p.append((math.sqrt(s),-1/u+math.log(u)+4*math.log(s)))
    def f(self,i,q=1):
        t=q*2.0**(i/M)
        return lse([lw+logkappa(t*r) for r,lw in self.p])
sm=Smooth()
lev,rows=analyse(sm,-3*M,11*M)
ks=sorted(lev)[-6:-1]
v=[lev[k]*2**(k/2) for k in ks]
print("T3: h_k*2^(k/2) for k in",ks,["%.3f"%x for x in v],"ratio %.2f"%(max(v)/min(v)))
print("elapsed %.1f s"%(time.time()-t0))
