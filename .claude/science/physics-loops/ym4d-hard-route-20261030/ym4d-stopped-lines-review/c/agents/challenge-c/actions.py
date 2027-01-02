# Leading exponent of m_par along u = x*beta for different groups and plaquette weights:  m_par = exp(-bhat F(x)), bhat = 4/g^2.
# Stage 1 (sheets, scales a_par..a_perp): B = bhat*y, y = 1 - N x/(4 pi); (2,3) coupling at a_perp = bhat*h(y); (0,1) coupling = bhat (scaled units)
#   z = A^2/B^2 = h(y)/y^2.   h = y^(4-4/N^2) for the fundamental Wilson trace.
# Stage 2 (4D one-loop flow, group factor N/2): F = (2/N) [ pi (1-y) + y T0(z) ].
import numpy as np, importlib.util
spec=importlib.util.spec_from_file_location("af","work/agents/challenge-c/anisoflow.py"); af=importlib.util.module_from_spec(spec); spec.loader.exec_module(af)
from scipy.interpolate import CubicSpline
pi=np.pi
af.KS,af.WS=af.sphere(48,20)
zs=np.array([0.0005,0.001,0.002,0.004,0.008,0.015,0.03,0.06,0.1,0.15,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9,1.0,1.15,1.3,1.5,1.75,2.0,2.5,3.0])
ra=[];rb=[]
for z in zs:
    A=np.sqrt(z); kap=1.0 if z>0.1 else max(0.3,A)
    ra.append(-af.rate(af.bmat(A,A,1.),(0,1),kappa=kap,ns=40).real); rb.append(-af.rate(af.bmat(A,A,1.),(0,2),kappa=kap,ns=40).real)
ra=np.array(ra); rb=np.array(rb)
np.savetxt("work/agents/challenge-c/rates.txt",np.c_[zs,ra,rb],header="z a b (SU(2), per log L)")
print("z,a,b:"); 
for r in np.c_[zs,ra,rb]: print("  %.4f %.6f %.6f"%tuple(r))
lz=np.log(zs); sa=CubicSpline(lz,ra); sb=CubicSpline(lz,rb)
def T0(z0):
    A,B,T=np.sqrt(z0),1.0,0.0
    for _ in range(200000):
        z=(A/B)**2; z=min(max(z,zs[0]),zs[-1]); a,b=float(sa(np.log(z))),float(sb(np.log(z)))
        h=0.002*min(A/abs(a) if a!=0 else 9,B/b)
        Am,Bm=A-h/2*a,B-h/2*b; z=min(max((Am/Bm)**2,zs[0]),zs[-1]); a,b=float(sa(np.log(z))),float(sb(np.log(z)))
        A-=h*a;B-=h*b;T+=h
        if min(A,B)<3e-4: break
    return T
if __name__=="__main__":
    print("T0(z):"," ".join("%.3g:%.4f"%(z,T0(z)) for z in (0.0006,0.002,0.01,0.05,0.2,0.5,1.0,1.5,2.0)))
    ys=np.arange(1.0,0.02,-0.05)
    def table(N,h,name):
        F=[(2/N)*(pi*(1-y)+y*T0(h(y)/y**2)) for y in ys]
        print(name); print("   y :"," ".join("%7.2f"%y for y in ys)); print("   F :"," ".join("%7.4f"%f for f in F))
        F=np.array(F); d=np.diff(F); print("   monotone:",bool((d>0).all())," F(0)=%.4f F(end)=%.4f min F=%.4f max F=%.4f"%(F[0],2*pi/N,F.min(),F.max()))
    table(2,lambda y:y**3,"SU(2) Wilson")
    table(3,lambda y:y**(4-4/9),"SU(3) Wilson")
    table(4,lambda y:y**(4-4/16),"SU(4) Wilson")
    table(1000,lambda y:y**4,"SU(inf) Wilson, times N/2: see ratio")
    # SU(2) with adjoint trace in the (2,3) plaquettes: spin-1 character, rate 2 instead of 3/4
    table(2,lambda y:y**8,"SU(2) adjoint trace")
