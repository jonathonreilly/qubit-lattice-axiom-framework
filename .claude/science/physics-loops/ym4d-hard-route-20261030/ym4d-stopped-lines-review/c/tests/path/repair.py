# Can the failure for SU(N>=3) be repaired by raising all couplings slowly along the path, b -> b s, s = 1 + kap u/b ?
# F_tot(x) = s F(x/s), s = 1 + kap x.  Need F_tot increasing up to the sheet end, and F_tot(end) <= 1.5 F(0) (Theorem T with p = 2).
import numpy as np, importlib.util, io, contextlib
spec=importlib.util.spec_from_file_location("cf","work/tests/path/check_F.py"); cf=importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(cf)
from scipy.interpolate import PchipInterpolator
for name,N,p in (("SU(2) Wilson",2,3.0),("SU(3) Wilson",3,4-4/9),("SU(4) Wilson",4,4-4/16),("SU(1000)",1000,4.0),("SU(2) adjoint",2,8.0)):
    ys=np.array([1,.99,.98,.95,.9,.85,.8,.75,.7,.65,.6,.55,.5,.45,.4,.35,.3,.25,.2,.15])
    F=np.array([(2/N)*(np.pi*(1-y)+y*cf.T0(max(y**p/y**2,cf.z[0]))) for y in ys]+[2*np.pi/N]); X=np.append((1-ys)*4*np.pi/N,4*np.pi/N)
    f=PchipInterpolator(X,F); F0=F[0]; xe=X[-1]; out=[]
    lo=None
    for kr in np.arange(0,0.60,0.002):         # kr = kap*xe
        kap=kr/xe
        if kr>=1: break
        xend=xe/(1-kap*xe); x=np.linspace(0,xend,4000); s=1+kap*x; T=s*f(x/s)
        if (np.diff(T)>0).all(): lo=(kr,T[-1]/F0,s[-1]); break
    print(name,"smallest kap*x_end %.3f : end exponent / 4D exponent = %.3f (budget 1.5), couplings raised by %.3f"%lo)
    kmax=1-(F[-1]/F0)/1.5; print("     budget allows kap*x_end up to %.3f"%kmax)
