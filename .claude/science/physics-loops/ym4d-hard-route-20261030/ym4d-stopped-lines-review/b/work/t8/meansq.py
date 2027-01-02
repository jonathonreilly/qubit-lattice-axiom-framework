# s = Tr P^2 - 1 for a symmetric positive kernel on the circle, against  R = int int nu(dx) nu(dy) F(x,y)^2 , F = p W,
# where -(1/nu) d_y (nu F) = d_x p.  Claim: s <= R, and R = (1+s) * E_periodic[W^2] because p^2 nu nu/(1+s) is the law of two
# opposite slices of the periodic chain of two steps.  Equality for a translation invariant kernel and for a Gaussian chain.
import numpy as np
N=400; x=2*np.pi*np.arange(N)/N; h=2*np.pi/N
k=np.fft.fftfreq(N,1.0/N); D=lambda A:np.real(np.fft.ifft(1j*k[:,None]*np.fft.fft(A,axis=0),axis=0))   # d/dx along axis 0
rng=np.random.default_rng(1)
def run(kap,a,b,c):
    V=a*np.cos(x)+b*np.cos(2*x+0.7)+c*np.sin(3*x)
    K=np.exp(kap*np.cos(x[:,None]-x[None,:])+V[:,None]+V[None,:])*h
    lam,U=np.linalg.eigh(K); om=np.abs(U[:,-1]); lam0=lam[-1]
    r=lam/lam0; s=(r[:-1]**2).sum()
    Om=om/np.sqrt(h); nu=Om**2                                # density wrt dx, int nu dx = 1
    p=(K/h)/(lam0*np.outer(Om,Om))                            # density of P wrt nu
    dp=D(p)                                                   # derivative in x, columns y
    G=dp*nu[None,:]                                           # -(d/dy)(nu F) = nu dp
    # integrate in y by Fourier, constant fixed by minimising int F^2 nu dy
    Gh=np.fft.fft(G,axis=1); kk=np.where(k==0,1,k); H=-np.real(np.fft.ifft(np.where(k==0,0,Gh/(1j*kk)),axis=1))   # H = nu F + const
    c0=-(H/nu[None,:]).sum(1)/(1/nu).sum()
    F=(H+c0[:,None])/nu[None,:]
    R=((F**2)*nu[None,:]*nu[:,None]).sum()*h*h
    tr=((p**2)*nu[None,:]*nu[:,None]).sum()*h*h
    return s,R,tr
bad=0; out=[]
for t in range(300):
    kap=rng.uniform(0.3,12); a,b,c=rng.normal(0,1.2,3)
    s,R,tr=run(kap,a,b,c); assert abs(tr-1-s)<1e-6*(1+s),(tr,s)
    if s<1e-3: continue
    out.append(R/s); bad+= (R<s*(1-1e-6))
print("cases with s > 1e-3:",len(out),"of 300, violations of s<=R:",bad,"  R/s: min %.6f median %.3f max %.3f"%(min(out),np.median(out),max(out)))
print("translation invariant kernel: s, R = %.8f %.8f"%run(3.0,0,0,0)[:2])
