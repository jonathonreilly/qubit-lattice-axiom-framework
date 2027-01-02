import numpy as np
from column import run
f = lambda b: run(b, int(12*np.sqrt(b))+40)
lo, hi = 16.0, 20.0
for _ in range(30):
    mid = (lo+hi)/2; d = f(mid)
    if d['mu0'] > d['absa']: hi = mid
    else: lo = mid
print("column crossover mu0 = r^4(1+r1) at beta ~ %.4f (float guide)" % hi)
for b in [2.0, 32.0]:
    d = f(b)
    print("beta=%g: (mu0/lam0)^2=%.5e  lam1/lam0=%.5e  (trial/lam0)^2=%.5e  ((1-r1)/(1+r1))^2=%.5e  r^4(1+r1)^2/(1+3r1)=%.5e" % (
        b, (d['mu0']/d['lam0'])**2, d['lam1']/d['lam0'], (d['trial']/d['lam0'])**2, ((1-d['r1'])/(1+d['r1']))**2, d['r']**4*(1+d['r1'])**2/(1+3*d['r1'])))
