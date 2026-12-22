# scales in section 10 of check.md: where the source's constants start to have content. Plain floating point, a guide only.
import math
def beta_for(r):                       # smallest beta with beta/log(beta) >= 262144 r^4
    t=262144*r**4; b=t*20
    for _ in range(200): b=t*math.log(b)
    return b
def rad(b):
    x=(b/(262144*math.log(b)))**0.25; return 2*int(x//2)
two_b0=11/(3*math.pi**2)               # standard one-loop value for SU(2), used only for this illustration
print("2 b0 = %.5f"%two_b0)
for r,why in ((2,"r(beta) >= 2, (K17) defined"),(4,"5/r^2 < 1 (second route)"),(6,"449/r^2 < 16, top of the free lattice spectrum"),(22,"449/r^2 < 1 (source)")):
    b=beta_for(r); print("  r=%2d  beta=%.3e  log(1/a)=%.3e   %s"%(r,b,b/two_b0,why))
for b in (1.8e12,1e13,1e15,1e20):
    r=rad(b); C=7.73e23
    lp=math.log(144*C)+4*math.log(r)+6*math.log(b)-b/(8192*r**4)
    print("  beta=%.1e r=%d theta=%.3g  log10 of the bound (K16)=%.1f  needed %.1f for beta^-25 | 898 beta/r^2=%.2e (must be <= 1 for (K12)) | r/(30 sqrt(beta))=%.1e | correction 12672 r^3/beta^8=%.1e"%(b,r,449/r**2,lp/math.log(10),-25*math.log10(b),898*b/r**2,r/(30*math.sqrt(b)),12672*r**3/b**8))
c0=(1-math.sin(1)*math.cos(1))/math.pi
print("  c0=%.4f  C=c0^-4 e^48=%.3e"%(c0,c0**-4*math.exp(48)))
