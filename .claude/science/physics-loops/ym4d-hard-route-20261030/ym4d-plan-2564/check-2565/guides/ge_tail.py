# Continuum check of the box cut in G-E: part of the BPST action density inside the box of ge.py. Guide only.
import numpy as np
# plaquettes of ge.py fill the box from -9 to 10 (sites), centre at (z,.5,.5,.5): half widths about 9.5
h=0.5; x=np.arange(-9.5+h/2,9.5,h)
for s in (2.0,2.5,3.0,3.5):
    r2=(x[:,None]**2+x[None,:]**2).ravel()
    tot=0.
    for a in r2: tot+=(s**4/(a+r2+s*s)**4).sum()
    frac=tot*h**4*6/np.pi**2           # total integral of s^4/(x^2+s^2)^4 over R^4 is pi^2/6
    S0=2*np.pi**2
    print('size %.1f  inside %.4f  expected action %.3f'%(s,frac,S0*(frac-1/(5*s*s))))
