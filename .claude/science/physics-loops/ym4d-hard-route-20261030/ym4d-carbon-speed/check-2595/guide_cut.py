"""Row 2595 guide (floating point, never a proof step): Ward fields on the CUT slices.
One-link rotor T(b)(x,y)=e^{-(b/2)(1-cos x)} e^{-b(1-cos(x-y))} e^{-(b/2)(1-cos y)} on the circle.
K=T/lambda_0. N_b := (d_beta K^m - [G_b,K^m])/K^m,  G_b=b d/dx + b'/2, b transports the vacuum: d_beta nu=(b nu)'.
Claims: E[N_b|X_0]=0; k_i-k_0=(1/(m r_i^m)) E[N_b F_i(X_0)F_i(X_m)] for every i, no second term."""
import numpy as np
n=256; th=2*np.pi*np.arange(n)/n; h=2*np.pi/n
k=np.fft.fftfreq(n,1/n); k[n//2]=0
def Dx(F,axis=0): return np.real(np.fft.ifft(1j*(k[:,None] if axis==0 and F.ndim==2 else k)*np.fft.fft(F,axis=axis),axis=axis))
def parts(be):
    c=1-np.cos(th); C=1-np.cos(th[:,None]-th[None,:]); H=(c[:,None]+c[None,:])/2+C
    T=np.exp(-be*H)*h; return T,-H*T
for be in (0.7,2.0,6.0):
    T,Tp=parts(be); lam,U=np.linalg.eigh(T); o=np.argsort(-lam); lam=lam[o]; U=U[:,o]
    U0=U[:,0]*np.sign(U[:,0].sum()); U[:,0]=U0
    l0=lam[0]; l0p=U0@Tp@U0; K=T/l0; Kp=Tp/l0-(l0p/l0)*K
    ind=np.arange(1,n); c=(U[:,1:].T@Tp@U0)/(l0-lam[1:]); dU=U[:,1:]@c      # d Omega (grid-normalised)
    nu=U0**2; dnu=2*U0*dU
    # b nu = primitive of dnu, zero mean of dnu; b(0)=0 by symmetry
    ft=np.fft.fft(dnu); ik=np.where(k==0,1,1j*k); pr=np.real(np.fft.ifft(np.where(k==0,0,ft/ik))); pr-=pr[0]; b=pr/nu; bp=Dx(b)
    for m in (1,3):
        Km=np.linalg.matrix_power(K,m); dKm=sum(np.linalg.matrix_power(K,a)@Kp@np.linalg.matrix_power(K,m-1-a) for a in range(m))
        com=b[:,None]*Dx(Km,0)+0.5*bp[:,None]*Km+(b[:,None]*Dx(Km.T,0)).T+0.5*bp[None,:]*Km
        N=(dKm-com)/Km; Pi=U0[:,None]*Km*U0[None,:]
        a=dU/U0; M=dKm/Km+a[None,:]-a[:,None]                      # uncentred block score of (CC)
        cond=np.abs((Pi*N).sum(1)/nu)[nu>1e-10].max()
        err=0
        for i in range(1,5):
            F=U[:,i]/U0; r=lam[i]/l0; true=(U[:,i]@Kp@U[:,i])/r; est=(Pi*N*np.outer(F,F)).sum()/(m*r**m); err=max(err,abs(true-est)/abs(true))
        t=m+4; r=lam[1:40]/l0; kk=(np.linalg.matrix_power(K,t-m)/np.outer(U0,U0))-1
        dS=t*sum((lam[i]/l0)**(t-1)*(U[:,i]@Kp@U[:,i]) for i in range(1,40)); est=(t/m)*(Pi*N*kk).sum()
        cs=(t/m)*np.sqrt((Pi*N*N).sum()*(Pi*kk*kk).sum())
        print("beta=%.1f m=%d  max|E[N_b|X0]|=%.1e  rel.err of level identity=%.1e | dS(t)=%.5f, score form %.5f, C-S bound %.5f | E[N_b^2]=%.5f  E[M_proj^2]=%.5f"%(be,m,cond,err,dS,est,cs,(Pi*N*N).sum(),(Pi*M*M).sum()))
print("free mode: K_beta(x,y)=sqrt(beta)K_1(sqrt(beta)x,sqrt(beta)y); b=x/(2beta) gives N_b=0 identically (hand)")
