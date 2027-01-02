"""GUIDE only. (1) sharpness of K*kappa >= 1 in a free massive particle model on the spatial torus (2D)^3:
levels are the multiparticle states of one species, m = exp(-beta/kappa) (unit prefactor). Prints
kappa*V_D(inf)/(w sqrt(S)) for one-particle levels (adequate at small S). Criterion: value >= 1 always (this is
the exact inequality x_i >= w when each energy scales as m; momentum levels break exact scaling, so the
dispersion is E=sqrt(m^2+k^2), whose log-derivative is m^2/E^2 times that of m)."""
import numpy as np
def ratio(mD,D=1.0):
    # box side 2D, momenta 2 pi n/(2D); D=1 units
    N=12; n=np.arange(-N,N+1); g=np.array(np.meshgrid(n,n,n)).reshape(3,-1)
    k2=(np.pi**2)*(g**2).sum(0); E=np.sqrt(mD**2+k2); x=E
    S=np.exp(-x).sum(); w=-np.log(S)
    dx=mD**2/E            # kappa*(k_i-k_0) = - d E D / d log m * (-1) = m^2 D/E
    V=np.sqrt((np.exp(-x)*dx**2).sum())
    return w,V/(w*np.sqrt(S)), (np.exp(-x)*dx).sum()/(w*S)
for mD in [3,5,8,12,20,40,80,140,300]:
    w,r,s=ratio(mD); print("mD=%5.0f  w=%8.3f  kappa*V/(w sqrt S)=%.4f  signed kappa*S'/(wS)=%.4f"%(mD,w,r,s))
