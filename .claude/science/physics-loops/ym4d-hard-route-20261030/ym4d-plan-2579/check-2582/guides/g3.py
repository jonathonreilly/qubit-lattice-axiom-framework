# G3: exact chain, one SU(2) link per slice. Mode chi_n at a cut: exact increment 1-r_n(beta)^2, r_n = I_{n+1}/I_1.
# (19) summand: L/(L+24 beta), L=n(n+2).  (21): transverse part, (24): radial + transverse, exact average over the two neighbours.
import numpy as np
def ratios(l,N=12):                       # rho_k=I_{k+1}/I_k by continued fraction, k=1..N
    l=np.asarray(l,float); out={}
    f=np.zeros_like(l); top=int(3*l.max())+80
    for k in range(top,0,-1):
        f=1/(2*(k)/l+f) if k>0 else f     # f = I_k/I_{k-1}
        if k<=N+1: out[k-1]=f.copy()      # out[k]=I_{k+1}/I_k
    return out
def r(n,l,rho):                           # I_{n+1}/I_1
    p=np.ones_like(l)
    for k in range(1,n+1): p=p*rho[k]
    return p
def dr(n,l,rho):                          # derivative of I_{n+1}/I_1 in lambda: I_v'/I_v = I_{v+1}/I_v + v/l
    return r(n,l,rho)*((rho[n+1]+(n+1)/l)-(rho[1]+1/l))
def logI1(l):                             # log(I_1(l) e^{-l}) by quadrature
    t=(np.arange(4000)+.5)*np.pi/4000
    return np.log((np.exp(np.outer(l,np.cos(t)-1))*np.cos(t)).mean(1))
bad=0
print(" beta  n   increment   EVar(cond)   (24)      (21)      (19)      (24)/inc  (21)/inc  (19)/inc")
for beta in (0.3,1.,3.,10.,40.,200.):
    x,w=np.polynomial.legendre.leggauss(400)         # A in (0,pi): c=cos A angle between the two neighbours
    A=(x+1)*np.pi/2; H=np.sqrt(2+2*np.cos(A)); l=beta*H
    W=w*np.sin(A)**2*np.exp(logI1(l)+l-2*beta)/l; W/=W.sum()
    rho=ratios(l); rb=ratios(np.array([beta]))
    bt=rho[1]/l; bp=1-3*bt-rho[1]**2
    for n in (1,2,5):
        L=n*(n+2); inc=1-float(r(n,np.array([beta]),rb)[0])**2
        rn=r(n,l,rho); ev=1-(W*rn**2).sum()
        par=(W*dr(n,l,rho)**2/bp).sum(); per=(W*L*rn**2/(l*l*bt)).sum()
        J=L/(L+24*beta)
        ok=par+per<=ev*(1+1e-6)+1e-9 and ev<=inc*(1+1e-6)+1e-9 and J<=inc*(1+1e-6) and per<=par+per
        bad+=not ok
        print("%5.1f %2d  %.6e %.6e %.3e %.3e %.3e   %.4f   %.4f   %.4f %s"%(beta,n,inc,ev,par+per,per,J,(par+per)/inc,per/inc,J/inc,"" if ok else "VIOLATION"))
print("violations:",bad,"PASS" if not bad else "FAIL")
