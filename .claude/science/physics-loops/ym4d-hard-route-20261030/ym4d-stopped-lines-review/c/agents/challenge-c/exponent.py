# Leading exponent F(x) of the longitudinal mass: m_par = exp(-beta F(x)), u = x beta, 0<x<2 pi.
# Stage 1 (2D sheets run): B = beta*y, y = 1-x/(2 pi), z = A^2/B^2 = y at the scale a_perp.  Stage 2: 4D one-loop flow with z != 1.
import numpy as np, importlib.util, sys
spec=importlib.util.spec_from_file_location("af","work/agents/challenge-c/anisoflow.py"); af=importlib.util.module_from_spec(spec); spec.loader.exec_module(af)
from scipy.interpolate import CubicSpline
pi=np.pi; b1=11/(3*pi**2)
af.KS,af.WS=af.sphere(24,20)
zs=np.array([0.02,0.04,0.07,0.1,0.15,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9,1.0,1.1])
ra=[];rb=[]
for z in zs:
    A=np.sqrt(z)
    ra.append(-af.rate(af.bmat(A,A,1.),(0,1),kappa=max(0.3,A),ns=32).real); rb.append(-af.rate(af.bmat(A,A,1.),(0,2),kappa=max(.3,A),ns=32).real)
ra=np.array(ra); rb=np.array(rb)
print("  z      a(z)      b(z)     (a+2b)/3")
for z,a,b in zip(zs,ra,rb): print(f"{z:5.2f} {a:9.6f} {b:9.6f} {(a+2*b)/3:9.6f}")
q=np.sqrt(zs)
# flow of r=A/B: dA=-a, dB=-b per unit log L (one-loop: rates depend on r only)
sa=CubicSpline(q,ra); sb=CubicSpline(q,rb)
def T0(r0):
    A,B,T=r0,1.0,0.0
    while True:
        r=A/B
        if r<q[0]*1.02: return T,('A',B)
        a,b=sa(r),sb(r)
        h=0.002*min(A/a if a>0 else 9,B/b if b>0 else 9)
        rm=(A-h/2*a)/(B-h/2*b); a,b=sa(rm),sb(rm)
        A-=h*a;B-=h*b;T+=h
        if min(A,B)<1e-4: return T,('both' if max(A,B)<1e-2 else 'one',A,B)
print("   x      y      T0(y)     F(x)     dF/dx(num)")
prev=None
for y in np.arange(1.0,0.01,-0.05):
    t,why=T0(np.sqrt(y)) if y>0.03 else (0,None)
    F=pi*(1-y)+y*t
    x=2*pi*(1-y)
    print(f"{x:6.3f} {y:6.3f} {t:8.5f} {F:9.5f} "+("" if prev is None else f"{(F-prev[1])/(x-prev[0]):9.5f}"),why)
    prev=(x,F)
print("pi=",pi," 3pi^2/11=",3*pi**2/11)
