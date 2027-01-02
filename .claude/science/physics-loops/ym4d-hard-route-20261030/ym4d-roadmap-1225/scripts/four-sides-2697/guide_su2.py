# GUIDE only: S_tw of SU(2) on the brief's cube in the confined region from single flux sheets (sign -1 in the 3 space planes,
# 0 in the 3 planes with the time because of the projection) and free glueballs; masses in units of sqrt(sigma) quoted from memory (Teper): 0++ 3.75, 2++ 5.6 (5 states)
import numpy as np, math
from scipy.special import kn
def sheet(x):   # x = L sqrt(sigma): flux string of length L running for the time L, transverse momenta and Gaussian vibrations
    th=sum(math.exp(-2*math.pi**2*k*k/x**2) for k in range(-9,10))
    osc=np.prod([(1-math.exp(-2*math.pi*j))**-2 for j in range(1,8)])**2
    return math.exp(-x*x+math.pi/3)*th**2*osc
def glue(x):
    tot=0.0; r=range(-4,5)
    for m,g in ((3.75,1),(5.6,5)):
        for a in r:
            for b in r:
                for c in r:
                    for d in r:
                        q=a*a+b*b+c*c+d*d
                        if 0<q<=12: tot+=g*(m*x)**2/(4*math.pi**2)*kn(2,m*x*math.sqrt(q))/q
    return tot
S=lambda x:-3*sheet(x)+glue(x)
for x in (1.5,1.75,2,2.5,3,3.25,3.5,4,5): print("L sqrt(sigma)=%.2f  sheets -3s=%.2e  glueballs %.2e  S_tw=%.2e  D_tw=%.2e"%(x,-3*sheet(x),glue(x),S(x),16*S(x)-S(2*x)))
