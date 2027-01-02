"""Row 2595 guide (floating point, never a proof step): admissible range of (O) for each consumer.
Rates: exact one-particle gas on (2D)^3, units R = 1/kappa.  S(t)=(L/t)^3 z^2 K_2(z)/(2 pi^2), z=Mt.
 K_hyb/R = z K1/(3 K2 + z K1)            [energy-weighted, (R_hyb)]
 K_R/R   = V_D/(w sqrt S)/R at t=D       [quadratic, (R)]
Constants C with S(D;(4D)^3) <= C s:  71 (NOTE), C1=8(1+18 e^-u) (Theorem OF chain), F^3 (Lemma E2, t'=3D/2)."""
import numpy as np
from scipy.special import kve
from scipy.optimize import brentq
from scipy.integrate import quad
kap=11/(3*np.pi**2); al=1/1310; l2=np.log(2)
logS=lambda z,asp: 3*np.log(asp)+2*np.log(z)+np.log(kve(2,z))-z-np.log(2*np.pi**2)
z_of=lambda u,asp: brentq(lambda z: logS(z,asp)+u,0.5,u+60+5*np.log(u+2))
Khyb=lambda z: z*kve(1,z)/(3*kve(2,z)+z*kve(1,z))
def KR(u):
    z=z_of(u,2.0)                       # t=D, L=2D
    f=lambda p,k: p*p*np.exp(-(np.hypot(z,p)-z))*(z*z/np.hypot(z,p))**k
    P=12*np.sqrt(z)+60
    a=quad(f,0,P,args=(2,),limit=400)[0]; b=quad(f,0,P,args=(0,),limit=400)[0]
    return np.sqrt(a/b)/u
def F3(x):
    for _ in range(3): x=np.expm1(2*np.log1p(x)+4*x**1.5)
    return x
L71=lambda u: np.log(71.); L1=lambda u: np.log(8*(1+18*np.exp(-u)))
LF=lambda u: np.log(8.) if u>60 else np.log(F3(np.exp(-u)))+u
gam=lambda u,L: 2-2*L(u)/u
def worst(u,L):                          # sup over t in [t_start,D] of K_hyb on w(t)=u
    g=gam(u,L); return max(Khyb(z_of(u,2.0)),Khyb(z_of(u,2.0*g)))
kr=lambda u,L: worst(u,L)*l2/np.log(gam(u,L))
krR=lambda u,L: KR(u)*l2/np.log(gam(u,L))
print("kappa=%.6f 1/kappa=%.6f"%(kap,1/kap))
print("   u | gamma: 71     C1     F3   | allowed kK (alpha=0): 71   C1 | thermal K_hyb/R: t=D  worst(C1) | K_R/R | kappa*rho: III.3(71)  III.3#(C1)  (R)(71)  (R)(C1)")
for u in (5.3,6,7,9,12,18,35,100,200,300,1000,5000):
    n=gam(u,L71); s=gam(u,L1); f=gam(u,LF); ok=n>1
    print("%5g | %s %.4f %s | %s %.4f | %.4f %.4f | %.4f | %s %.5f %s %.5f"%(u,"%.4f"%n if ok else "  -   ",s,"%.4f"%f if f>1 else "  -   ","%.4f"%(np.log(n)/l2) if ok else "  -   ",np.log(s)/l2,Khyb(z_of(u,2.)),worst(u,L1),KR(u),"%.5f"%kr(u,L71) if ok else "   -   ",kr(u,L1),"%.5f"%krR(u,L71) if ok else "   -   ",krR(u,L1)))
r=lambda f,a,b: brentq(lambda u: f(u)-1-al,a,b)
print("least u at alpha=1/1310: III.3 thermal K: 71 -> %.0f, C1 -> %.1f, F3 -> %.1f"%(r(lambda u: kr(u,L71),20,2e4),r(lambda u: kr(u,L1),20,2e4),r(lambda u: kr(u,LF),20,2e4)))
print("least u at alpha=1/1310: K=1/kappa: 71 -> %.0f, C1 -> %.0f"%(r(lambda u: l2/np.log(gam(u,L71)),20,1e5),r(lambda u: l2/np.log(gam(u,L1)),20,1e5)))
print("least u at alpha=1/1310: (R)+(H) thermal K_R: 71 -> %.0f, C1 -> %.0f"%(r(lambda u: krR(u,L71),20,1e6),r(lambda u: krR(u,L1),20,1e6)))
print("min over 5.3<=u<=1e5 of kappa*rho (C1, thermal) - 1: %.2e (positive: with alpha=0 no fixed u closes)"%min(kr(u,L1)-1 for u in np.geomspace(5.3,1e5,400)))
# Theorem IV: odd shell x = 2u-log 780, torelon rate 2(1-2/(x+1))  (string sigma L t, t-derivative sum)
for u in (9,12,18,35,100): 
    x=2*u-np.log(780); print("IV u=%-4g odd shell %.2f  K_odd/R=%.3f  sigma*L*t at the visited coupling ~ %.0f"%(u,x,2*(1-2/(x+1)),0.292*u*u))
print("floor of (Z5) at u=18, in units c0: x1=w: %.2f ; x1=z_gas=%.2f: %.2f"%((lambda w,x: 8*np.sqrt(2)/(w*x)*(np.exp(w/2-3*x/16)-np.exp(w/2-5*x/16)))(18,18),z_of(18,2.),(lambda w,x: 8*np.sqrt(2)/(w*x)*(np.exp(w/2-3*x/16)-np.exp(w/2-5*x/16)))(18,z_of(18,2.))))
