# leading exponent F(x) of the longitudinal mass for u = x beta, my own integration of the flow, with the challenger's rate table (rates.txt: z, a, b for SU(2))
# general group: rates scale with N/2 in units of bhat = 4/g^2; sheets: mixed coupling falls by N/(2 pi) per log; (2,3) plaquette in the fundamental
# trace has anomalous factor y^(4 - 4/N^2) (= y^3 for N = 2), adjoint trace for SU(2): y^8.
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.integrate import solve_ivp
z,a,b=np.loadtxt('work/agents/challenge-c/rates.txt',unpack=True)
l=np.log(z); sa=CubicSpline(l,a); sb=CubicSpline(l,b)
def T0(z0):   # log length from couplings A=sqrt(z0), B=1 down to zero; s = -log B as the variable
    f=lambda s,Y:[ (lambda r: [ -float(sa(np.log(r)))/float(sb(np.log(r)))/np.sqrt(r)*1.0+1.0 , 1.0/float(sb(np.log(r))) ])(min(max(np.exp(2*Y[0]),z[0]),z[-1]))[0], np.exp(-s)/float(sb(np.log(min(max(np.exp(2*Y[0]),z[0]),z[-1])))) ]
    # Y0 = log(A/B); d log A/ds = -(a/A)/(b/B); d log B/ds = -1
    r=solve_ivp(f,(0,12),[0.5*np.log(z0),0.0],rtol=1e-8,atol=1e-10); return r.y[1,-1]
print("T0(1) = %.5f (3 pi^2/11 = %.5f)"%(T0(1.0),3*np.pi**2/11))
for name,N,p in (("SU(2) Wilson",2,3.0),("SU(3) Wilson",3,4-4/9),("SU(4) Wilson",4,4-4/16),("SU(2) adjoint",2,8.0)):
    ys=np.array([1,.99,.98,.95,.9,.85,.8,.75,.7,.65,.6,.55,.5,.45,.4,.35,.3,.25,.2])
    F=np.array([(2/N)*(np.pi*(1-y)+y*T0(y**p/y**2)) for y in ys]); xs=(1-ys)*4*np.pi/N
    d=np.diff(F)/np.diff(xs)
    print("%-14s F(0) %.4f  min %.4f at x=%.2f  end %.4f  slopes: %s"%(name,F[0],F.min(),xs[F.argmin()],2*np.pi/N," ".join("%.4f"%v for v in d)))
