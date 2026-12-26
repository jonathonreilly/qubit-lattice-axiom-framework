# GUIDE arithmetic. (a) leading strong-coupling terms; (b) weak-coupling log coefficients; (c) where the sheet bound becomes small.
import math
from math import log,exp,pi
def I(n,x):
    return sum((x/2)**(2*k+n)/(math.factorial(k)*math.factorial(k+n)) for k in range(80))
print("strong coupling: Phi_4 ~ 96 D^2 u^(D^2), S ~ 256 D^3 u^D, u = I_2(b)/I_1(b)")
for b in (.25,.5,1.0):
    u=I(2,b)/I(1,b)
    for D in (2,3,4): print(b,D,"Phi_4 %.3g  S %.3g ratio %.3g"%(96*D*D*u**(D*D),256*D**3*u**D,96*D*D*u**(D*D)/(256*D**3*u**D)))
print("weak coupling: S/log b -> 36 D^2; Gaussian part of Phi_4/log b -> 15*9/2 = 67.5, toron modes lower this")
print("D: 36 D^2 =",[36*D*D for D in (1,2,3)])
print("size comparison, one loop: sheet length exp(pi b), 4D length exp(3 pi^2 b/11); power of the physical length =",pi/(3*pi*pi/11))
