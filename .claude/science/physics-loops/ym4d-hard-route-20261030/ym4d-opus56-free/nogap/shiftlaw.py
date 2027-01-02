# Test of beta_c(N_t) = beta* - c N_t^(-1/nu) (world U; Grady: nu = 1.71, beta* = 3.11(4)) against growth like log N_t.
# Data: Berg-Clarke 1612.07347 Tables I, II (N_t = 4..12), Fingberg-Heller-Karsch hep-lat/9208012 (N_t = 16).
import numpy as np
from scipy.optimize import least_squares
N=np.array([4,6,8,10,12,16.]); b=np.array([2.299188,2.426366,2.510363,2.57826,2.63625,2.7395]); e=np.array([.000061,.000052,.000071,.00014,.00035,.0100])
print("increment per doubling between neighbours (gap world: .2575 in the end; finite beta*: must fall to 0)")
for i in range(5):
    l=np.log2(N[i+1]/N[i]); print("  %2d->%2d  %.4f(%.4f)"%(N[i],N[i+1],(b[i+1]-b[i])/l,np.hypot(e[i],e[i+1])/l))
nu=1.71; x=N**(-1/nu)
print("intercept beta* from neighbours at nu = 1.71:")
for i in range(5):
    s=(b[i+1]-b[i])/(x[i]-x[i+1]); d=np.hypot(e[i+1]*(1+x[i+1]/(x[i]-x[i+1])),e[i]*x[i+1]/(x[i]-x[i+1])); print("  %2d,%2d  %.3f(%.3f)"%(N[i],N[i+1],b[i+1]+s*x[i+1],d))
def fit(f,p0,m):
    r=least_squares(lambda p:(f(p,N[m])-b[m])/e[m],p0,xtol=1e-14,ftol=1e-14,max_nfev=20000); return r.x,(r.fun**2).sum(),m.sum()-len(p0)
for lo in (4,6,8):
    m=N>=lo
    p,c,d=fit(lambda p,n:p[0]-p[1]*n**(-1/nu),[3.1,1.8],m); print("N_t>=%d nu=1.71: beta*=%.3f chi2=%.1f dof=%d"%(lo,p[0],c,d))
    p,c,d=fit(lambda p,n:p[0]+p[1]*np.log2(n),[1.8,.2],m); print("N_t>=%d log law : slope per doubling=%.4f chi2=%.1f dof=%d"%(lo,p[1],c,d))
    if lo<8:
        p,c,d=fit(lambda p,n:p[0]+p[1]*np.log2(n)+p[2]/n**2,[1.8,.22,1.],m); print("N_t>=%d log law + 1/N_t^2: slope=%.4f chi2=%.2f dof=%d"%(lo,p[1],c,d))
# box side in units of the string tension
B=np.array([2.2986,2.3714,2.427,2.452,2.509,2.60,2.65,2.70,2.75,2.80]);A=np.log([.36590,.28779,.23750,.21791,.17857,.13279,.11342,.09698,.08375,.07242])
s=(B[-1]-B[-3])/(A[-3]-A[-1])
for L in (16,24,40,80):
    la=np.log(1/L); be=B[-1]+s*(A[-1]-la) if la<A[-1] else np.interp(la,A[::-1],B[::-1]); print("L=%d: L a sqrt(sigma) = 1 at beta = %.3f"%(L,be))
