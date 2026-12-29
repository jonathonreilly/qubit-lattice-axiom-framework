# 2D, SU(n), w = 1: is "cheap twist => cold box" true?  smallest price F of the twist among the areas at which D_1 > .154
import math, numpy as np
from ym2d import Zall
def both(n,a):
    P,z=Zall(n,a); return math.log(z.sum()), math.log((z*np.cos(2*math.pi*P/n)).sum())
for n in (5,6,7,8,10,12,16,20,24,32):
    best=None
    for x in np.exp(np.linspace(math.log(1.0),math.log(9),45)):
        z0,z1=both(n,x/n); y0,y1=both(n,4*x/n)
        d=4*z1-y1; F=z0-z1
        if d>math.log(7/6) and (best is None or F<best[0]): best=(F,x,d,4*z0-y0)
    print(n,"none" if best is None else "F=%.4f at x=%.2f, D_tw=%.3f, D_0=%.3f"%best)
