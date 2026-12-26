# outer part: torons c (spatial, |c|=w per unit time, L_t = 1) and temporal holonomy C0 in (-pi,pi)
import numpy as np
from numpy.polynomial.legendre import leggauss
def integrand(w,C,t):
    ch=np.cosh(w); D=ch-np.cos(C)
    wt=w**2/(4*D**2)
    b=w*np.sinh(w)/D
    z=np.exp(-w+1j*C)
    g=-np.exp(-w*t)/(1-np.conj(z))+np.exp(1j*C)*np.exp(-w*(1-t))/(1-z)
    wick=0.5*w**2*np.abs(g)**2     # 2 w^2 |G_t|^2, G_t = g/2
    return wt*(wick-(b-1.5)**2), wt*wick, wt*(b-1.5)
def Kouter(t,n=200,eps=1e-4,R0=1.0):
    x,W=leggauss(n)
    # inner disc eps<r<R0 in polar coordinates (w=r sin f, C=r cos f), log grid in r
    l=0.5*(np.log(R0)-np.log(eps))*x+0.5*(np.log(R0)+np.log(eps)); wl=0.5*(np.log(R0)-np.log(eps))*W
    f=0.5*np.pi*(x+1); wf=0.5*np.pi*W
    r=np.exp(l)[:,None]; F=f[None,:]
    I,_,_=integrand(r*np.sin(F),r*np.cos(F),t)
    tot=np.sum(wl[:,None]*wf[None,:]*r**2*I)
    # outside the disc: w in (0,wmax), |C|<pi, minus disc
    # region A: |C|>R0 ; region B: |C|<R0, w>sqrt(R0^2-C^2)
    wmax=40.0
    def wgrid(a,b,m=6):
        edges=np.linspace(0,1,m+1)**1.5*(b-a)+a
        xs=[];ws=[]
        for i in range(m):
            h=0.5*(edges[i+1]-edges[i]); xs.append(h*x+0.5*(edges[i+1]+edges[i])); ws.append(h*W)
        return np.concatenate(xs),np.concatenate(ws)
    ww,wq=wgrid(1e-9,wmax)
    Cg=0.5*(np.pi-R0)*x+0.5*(np.pi+R0); Cw=0.5*(np.pi-R0)*W
    I,_,_=integrand(ww[:,None],Cg[None,:],t); tot+=2*np.sum(wq[:,None]*Cw[None,:]*I)
    Cg=0.5*R0*(x+1); Cw=0.5*R0*W
    for c,cw in zip(Cg,Cw):
        ww,wq=wgrid(np.sqrt(R0**2-c*c),wmax)
        I,_,_=integrand(ww,c,t); tot+=2*cw*np.sum(wq*I)
    return tot
Kc=np.pi/32
if __name__=="__main__":
    for eps in (1e-2,1e-3,1e-4): print("eps",eps,"K_outer(1/2)=",Kouter(0.5,eps=eps))
    print("  t     K_outer      K_total")
    for t in (0.02,0.05,0.1,0.2,0.3,0.4,0.5): 
        k=Kouter(t); print("%.2f  %+.6f  %+.6f"%(t,k,k+Kc))
