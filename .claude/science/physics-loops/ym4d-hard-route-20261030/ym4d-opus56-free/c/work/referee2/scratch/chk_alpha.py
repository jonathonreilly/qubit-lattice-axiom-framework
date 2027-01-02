# Leading strong-coupling check of the coefficient 1/2 alpha_Y |Y| nN varpi (Props 5.1/6.1).
# One sheet y->y', one (0,1)-plaquette: beta^4 * <prod of four 1/2 tr> = beta^4/64 * (1/2 tr P_y)(1/2 tr P_y').
import sys, math, random
sys.path.insert(0,"(SSD)/Mac Storage/Work/Codex/ym4d/opus-free-c/work/referee2/scratch")
from su2 import *
random.seed(21)
P=e(1.1,(0.3,-.7,.5)); Pp=e(.8,(.9,.2,-.4))
A1=haar(); B1=haar()                       # A_y(x,t), A_y'(x,t);   A_y(x,t+1)=P^-1 A_y etc.
A2=mul(inv(P),A1); B2=mul(inv(Pp),B1)
n=400000; s=s2=0
for _ in range(n):
    U1,U2,U3,U4=haar(),haar(),haar(),haar()
    x=(htr(prod(A1,U2,inv(B1),inv(U1))).real*htr(mul(U3,inv(U2))).real*
       htr(prod(A2,U3,inv(B2),inv(U4))).real*htr(mul(U4,inv(U1))).real)
    s+=x; s2+=x*x
m=s/n; err=math.sqrt((s2/n-m*m)/n)
print("MC <prod> = %.6f +- %.6f,  (1/64)(1/2trP)(1/2trP') = %.6f"%(m,err,htr(P).real*htr(Pp).real/64))
for d in (1,2):
    # shift per (plaquette, y): d sheets per y, each (1-x)^2, x=varpi/8 ; response: 2 end plaquettes, 2d sheets each, 1-cos(v/2)=v^2/8
    shift=(2/8)*d/64; alpha=2*(2*d)*(1/8)/64
    print("dbar=%d: true shift/(beta^4 varpi) = %.8f ,  alpha_Y/2 / beta^4 = %.8f"%(d,shift,alpha/2))
