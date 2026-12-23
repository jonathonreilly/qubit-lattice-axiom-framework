"""Row 2595 guide (floating point): bi-centred block score on (i) the rotating two-level family (zero speed),
(ii) one free oscillator mode, (iii) mode sum on (2D)^3 with m=D/u."""
import numpy as np
r=0.8; m=3; q=r**m
print("(i) rotating two-level family, alpha'(beta)=1, speed 0")
for al in (np.pi/4,0.70,0.60,0.40):
    c,s=np.cos(al),np.sin(al); Om=np.array([c,s]); ps=np.array([-s,c]); nu=Om**2; F=ps/Om
    pi=np.outer(nu,nu)*(1+q*np.outer(F,F))
    a=F.copy()                                   # d log Omega = alpha' F
    dpi_an=None
    def P(al_):
        c,s=np.cos(al_),np.sin(al_); O=np.array([c,s]); p=np.array([-s,c]); K=np.outer(O,O)+q*np.outer(p,p); return np.outer(O,O)*K
    h=1e-5; Sig=(np.log(P(al+h))-np.log(P(al-h)))/(2*h)
    g=2*a/(1+q)                                  # a is the F-mode, Q a = q a
    N=Sig-g[:,None]-g[None,:]
    EN2=(pi*N*N).sum(); t1=(pi*N*np.outer(F,F)).sum()/q; t2=2*(1-q)/(1+q)*(nu*a*F*F).sum()
    MPsi=(pi*(Sig-2*a[:,None])**2).sum()
    print("  alpha=%.3f  E[N^2]=%.4f  terms of (*): %.5f %+.5f sum %.1e | uncentred m Psi_m=%.4f, floor(2.12)=%.4f, new floor=%.4f"%(al,EN2,t1,t2,t1+t2,MPsi,4*(1-q)**2,4*(1-q)/(1+q)))
print("(ii) free mode, beta=1: centred q^2/(1+q^2), uncentred 1/2")
rng=np.random.default_rng(1)
for q in (0.9,0.5,0.1):
    x=rng.standard_normal(400000); y=q*x+np.sqrt(1-q*q)*rng.standard_normal(400000)
    Sig=0.5*(2-(x*x+y*y-2*q*x*y)/(1-q*q)); a=-(x*x-1)/4; ay=-(y*y-1)/4; g=2/(1+q*q)
    N=Sig-g*a-g*ay; print("  q=%.1f  MC centred %.4f (exact %.4f)  MC uncentred %.4f (exact 0.5)"%(q,(N*N).mean(),q*q/(1+q*q),((Sig-2*a)**2).mean()))
print("(iii) mode sum 6*sum_k q^2/(1+q^2), q=exp(-m w_k), m=D/u, k!=0, and uncentred 3*(number of modes), beta=1")
u=18.
for D in (18,36,72):
    n=np.arange(2*D); s2=4*np.sin(np.pi*n/(2*D))**2
    k2=(s2[:,None,None]+s2[None,:,None]+s2[None,None,:]).ravel()[1:]; w=2*np.arcsinh(np.sqrt(k2)/2); e=np.exp(-2*D/u*w)
    print("  D=%d  centred %.1f   uncentred %.0f"%(D,6*(e/(1+e)).sum(),3*k2.size))
