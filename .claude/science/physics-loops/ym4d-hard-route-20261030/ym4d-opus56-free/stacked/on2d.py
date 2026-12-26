# 2D O(N) model, N=infinity, exact 1/N covariance of bond energies on an Lt x Ls torus (GUIDE)
import numpy as np, sys
def setup(Lt,Ls,m2):
    p0=2*np.pi*np.arange(Lt)/Lt; p1=2*np.pi*np.arange(Ls)/Ls
    ph=4*np.sin(p0/2)[:,None]**2+4*np.sin(p1/2)[None,:]**2
    Gp=1/(ph+m2); beta=Gp.mean(); Gp=Gp/beta
    G=np.fft.ifft2(Gp).real      # G(0)=1
    return beta,G
def cov(G):
    f=np.fft.fft2; r=lambda A,m,n: np.roll(np.roll(A,-m,0),-n,1)  # r(A,m,n)(x)=A(x+(m,n))
    S=f(G*G).real
    C0=f(G*r(G,1,0)); C1=f(G*r(G,0,1))
    A01=G*r(G,1,-1)+r(G,0,-1)*r(G,1,0)
    A00=G*G+r(G,-1,0)*r(G,1,0); A11=G*G+r(G,0,-1)*r(G,0,1)
    c=lambda A,Cm,Cn: np.fft.ifft2(f(A)-2*Cm*np.conj(Cn)/S).real
    return c(A00,C0,C0),c(A11,C1,C1),c(A01,C0,C1)
if __name__=="__main__":
    for Lt,Ls,m in [(256,256,.05),(256,256,.1),(256,256,.3),(128,128,1.0),(512,512,.03)]:
        beta,G=setup(Lt,Ls,m*m)
        EE,BB,EB=cov(G)
        ts=[1,2,3,4,6,8,12,16,24,32,48,64,96,128]
        ts=[t for t in ts if t<=Lt//2]
        print("Lt=%d Ls=%d m=%.2f beta=%.4f  min over t of EB on axis: %.3e at t=%d"%(Lt,Ls,m,beta,EB[1:Lt//2+1,0].min(),1+EB[1:Lt//2+1,0].argmin()))
        print("   t :  EB(t)          EB/sqrt(EE*BB)")
        for t in ts: print("   %3d  %+.3e   %+.4f"%(t,EB[t,0],EB[t,0]/np.sqrt(abs(EE[t,0]*BB[t,0]))))
