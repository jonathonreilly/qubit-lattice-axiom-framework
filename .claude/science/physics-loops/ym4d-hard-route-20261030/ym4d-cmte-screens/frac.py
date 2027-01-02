# Net fraction of 2064 (3) with pinned outer walls, disk A, spatial density, continuum. c_H=1.
import numpy as np, warnings; warnings.filterwarnings("ignore")
from gslab import g, ginf
from scipy.integrate import quad
g1=11/(24*np.pi**2)
phi=lambda x:(ginf(x)-g(x,1.0))*x**3     # x=T|p|; b|p|^3(g_inf-g_b) depends on x only
xs=np.geomspace(0.5,48,40); ph=np.array([phi(x) for x in xs])
print("max phi on [4,400] =",ph[xs>=4].max(), "at x>=4 min",ph[xs>=4].min(), " min phi on [0.5,400] =",ph.min())
P=lambda x:np.interp(np.log(x),np.log(xs),ph) if x<=48 else 15/64
def frac(L,T_over_h,A=2*np.pi):
    x1=A*T_over_h/L; x2=A*T_over_h
    loss=quad(lambda x:P(x)/x**2,x1,x2,limit=200)[0]/(2*np.pi)
    return 1-loss/(g1*np.log(L))
for L in (2,3,4,8,16):
    print("L=%2d  T=Lh: %.4f   T=2Lh: %.4f   (7b) lower 35/44=%.4f; note's own bound 1-9(L-1)/(44 L log L)=%.4f"%(L,frac(L,L),frac(L,2*L),35/44,1-9*(L-1)/(44*L*np.log(L))))
