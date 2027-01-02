"""Row 2595 guide D (floating point, never a proof step): numbers for Question 2.
Admissible K in (O) for the consumers III.3 and IV, and the thermal rate K_eff on the shell."""
import numpy as np
from scipy.optimize import brentq
kap=11/(3*np.pi**2); L=np.log(5041); al=1/1310
print("1/kappa=%.6f  log5041=%.6f"%(1/kap,L))
gm=lambda u: 2-L/u
print("\nIII.3: K must be < (1+alpha) log(gamma_max)/(kappa log2)")
for u in (9,12,18,35,100,1000,8064,1e4): print("  u=%-7g gamma_max=%.4f  allowed kappa*K/(1+alpha)=%.5f  allowed K=%.4f"%(u,gm(u),np.log(gm(u))/np.log(2),np.log(gm(u))/np.log(2)/kap))
print("  least u for K=1/kappa at alpha=1/1310: %.0f"%brentq(lambda u: np.log(2)/np.log(gm(u))-1-al,10,1e6))
# gas of one scalar particle of mass M in a periodic cube of side Ls: S(t)=sum_n exp(-t sqrt(M^2+(2 pi n/Ls)^2))
def gas(x0,asp):               # x0=M t, asp=Ls/t ; returns w, t dw/dt, Ls dw/dLs, <x^2>-type speed for (R)
    a=2*np.pi/asp; nmax=int(np.ceil(np.sqrt((x0+45)**2-x0**2)/a))+1; n=np.arange(-nmax,nmax+1)
    s=np.add.outer(np.add.outer(n*n,n*n),n*n).ravel(); s,c=np.unique(s,return_counts=True)
    e=np.sqrt(x0**2+a*a*s); W=c*np.exp(-(e-x0)); Z=W.sum(); w=x0-np.log(Z)
    tw=(W*e).sum()/Z; Lw=-(W*a*a*s/e).sum()/Z; k2=(W*(x0**2/e)**2).sum()/Z
    return w,tw,Lw,np.sqrt(k2)/w
def shell(u,asp):
    x0=brentq(lambda x: gas(x,asp)[0]-u,u,u+4*np.log(u)+12); return (x0,)+gas(x0,asp)
print("\nThermal rate in units of R(beta)=-dlog a/dbeta (-> 1/kappa) on the shell w=u:")
for u in (18,35,100,300):
    x0,w,tw,Lw,kR=shell(u,2.0); x1,w1,tw1,Lw1,_=shell(u,2*gm(u))
    print("  u=%-4g M t=%.2f  K_hyb/R at t=D: %.4f, at t=t_start: %.4f ; (R): V/(w sqrt S)/R = %.4f ; K_hyb*log2/log(gmax) = %.4f ; (R)-consumer %.4f"%(u,x0,1+Lw/tw,1+Lw1/tw1,kR,max(1+Lw/tw,1+Lw1/tw1)*np.log(2)/np.log(gm(u)),kR*np.log(2)/np.log(gm(u))))
def need(kind):
    def f(u):
        lam=1.5*np.log(2*u/np.pi)
        x0=u+lam
        for _ in range(60): x0=u+1.5*np.log(2*x0/np.pi)
        K=1-3/(x0+1.5) if kind=="hyb" else (x0-1.5)/u
        return K*np.log(2)/np.log(gm(u))-1-al
    return brentq(f,50,1e7)
print("  least u with alpha=1/1310, asymptotic gas formula: III.3 %.0f ; (R)+(H) %.0f"%(need("hyb"),need("R")))
print("\nIV: kappa*rho >= kappa*K_odd. Winding string with x=sigma L t: K_odd/R = 2(1-2/(x+1)) (two transverse modes)")
for x in (12,18,29,60,1000): print("  x=%-5g K_odd/R=%.3f"%(x,2*(1-2/(x+1))))
print("  gamma_max(u,780e^-u): u=18 %.4f, u=15 %.4f"%tuple(2*(u-L/2)/(u-np.log(1-780*np.exp(-u))) for u in (18,15)))
th=lambda b: min(1,1/np.log(4/b)) if b<4 else 1
for K in (1/kap,2.523,2.187,1.642):
    b=brentq(lambda b: th(b)/b-K,1e-3,1.47); print("  beta_min(K=%.4f)=%.4f  (2/19=%.4f)"%(K,b,2/19))
print("  sup slope on beta>=2/19: %.4f"%(th(2/19)/(2/19)))
