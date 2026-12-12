# Diagnostic only: prices with the exact Z^4 counts measured in walks_*.log (not a proof input).
from fractions import Fraction as Fr
x = Fr(24,125); d = 1-25*x**2
S = 2*(4*x**4+168*x**6+1428*x**8+29440*x**10+1026870*x**12/d)
Z = 2*(24*x**6+4*x**8+360*x**10+2808*x**12+768078*x**14/d)
H = 4*x**4+4*8*x**6+4*16*x**8+4*116*x**10+4*128950*x**12+4*768078*x**14/d
f = 48*x**6; Us=S-f; Uu=2*S-f
Ps = Z+Us*H/(1-Uu); Pu = Z+Uu*H/(1-Uu)
print("diag S,Z,H:", float(S), float(Z), float(H), " Ps:", float(Ps), " Pu:", float(Pu))
