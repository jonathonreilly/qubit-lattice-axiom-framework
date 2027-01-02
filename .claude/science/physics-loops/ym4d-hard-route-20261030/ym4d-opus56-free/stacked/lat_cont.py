# normalized slope B = d(c_1/T)/d(N/S), T = V^2 beta^2 (<E;E>+<B;B>)(N/2) at tree level, against the continuum value (536/9)/(64 pi^2)
import numpy as np, sys, lat_levels as L
from slope_c1 import T
from slope_fit2 import shells
for S in [int(x) for x in sys.argv[1:]]:
    w,B,ng,ns=L.run(S); N0=40*S+1
    t=T(N0,S)/(N0*S**3)**2*np.exp(w*N0)
    print('S=%d  B\'=%.6e  B=%.6f  B/continuum=%.4f'%(S,B.real,B.real*S/t,B.real*S/t/(536/9/(64*np.pi**2))),flush=True)
