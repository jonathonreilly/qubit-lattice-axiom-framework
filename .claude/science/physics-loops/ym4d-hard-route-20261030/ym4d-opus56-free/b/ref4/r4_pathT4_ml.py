# Follow-up of r4_pathT4.py: the same continuum field at rho = 6, 12, 24, 48 and a coarse-to-fine start, so that all rho follow
# ONE branch of the relaxation; also the residual of the relaxation.  m = 4 rho.
import numpy as np, sys, time
from r4_pathT4 import qm,qc,nor,rot,field,fwd,bwd,S1,S2
def relax(F,w,sweeps,om=1.8,tail=80):
    T=w.shape[0]-1; m=w.shape[1]
    par=(np.add.outer(np.add.outer(np.arange(T+1),np.arange(m)),np.arange(m))%2)
    def b2(A,ax):
        s=np.roll(A,1,axis=ax-1); ii=[slice(None)]*3; ii[ax-1]=0; s[tuple(ii)]=s[tuple(ii)]*(S1 if ax==1 else S2); return s
    sh=(T+1,m,m,4)
    F1=np.broadcast_to(F[0],sh); F2=np.broadcast_to(F[1],sh); B1=np.broadcast_to(qc(b2(F[0],1)),sh); B2=np.broadcast_to(qc(b2(F[1],2)),sh)
    def nb(w):
        s=np.zeros_like(w); s[1:-1]=w[2:]+w[:-2]
        s+=rot(F1,fwd(w,1))+rot(F2,fwd(w,2))+rot(B1,bwd(w,1))+rot(B2,bwd(w,2)); return s
    for it in range(sweeps):
        o=1.0 if it>sweeps-tail or it<10 else om
        for p in (0,1):
            s=nor(nb(w)); u=nor(w+o*(s-w)) if o!=1.0 else s
            M=(par==p); M[0]=False; M[T]=False; w=np.where(M[...,None],u,w)
    s=nor(nb(w)); res=np.linalg.norm((s-w)[1:-1],axis=-1).max()
    c1=np.linalg.norm(w-rot(F1,fwd(w,1)),axis=-1).max(); c2=np.linalg.norm(w-rot(F2,fwd(w,2)),axis=-1).max(); dt=np.linalg.norm(w[1:]-w[:-1],axis=-1).max()
    return w,res,max(c1,c2),dt
def refine(w):       # trilinear interpolation to twice the resolution, twisted in x1, x2
    T=w.shape[0]-1; m=w.shape[1]; W=np.zeros((2*T+1,2*m,2*m,4))
    a=w; ax1=(a+fwd(a,1))/2; ax2=(a+fwd(a,2))/2; ax12=(ax1+fwd(ax1,2))/2
    E=np.zeros((T+1,2*m,2*m,4)); E[:,::2,::2]=a; E[:,1::2,::2]=ax1; E[:,::2,1::2]=ax2; E[:,1::2,1::2]=ax12
    W[::2]=E; W[1::2]=(E[1:]+E[:-1])/2; return nor(W)
print(' seed rho   m   rho^2 eta   rho*max|cov. diff.|  rho*max|tau step|  residual')
for seed in (1,2,3):
    w=None
    for rho in (6,12,24):
        t=time.time(); mf=4.0; m=4*rho; rg=np.random.default_rng(seed); F,H=field(m,rho,.6,rg,max(1,int(round(mf*0.32))))
        def f2(A,ax):
            s=np.roll(A,-1,axis=ax-1); ii=[slice(None)]*3; ii[ax-1]=-1; s[tuple(ii)]=s[tuple(ii)]*(S1 if ax==1 else S2); return s
        pl=qm(qm(F[0],f2(F[1],1)),qc(qm(F[1],f2(F[0],2)))); eta=2*np.sqrt(np.maximum(0,(1-pl[...,0])/2)).max()
        if w is None:
            r2=np.random.default_rng(seed+100); w=nor(r2.normal(size=(rho+1,m,m,4)))
        else: w=refine(w)
        w[0]=[1,0,0,0]; w[-1]=[-1,0,0,0]
        w,res,c,d=relax(F,w,{6:1500,12:900,24:500}[rho])
        print('%4d %4d %4d  %8.3f   %8.3f   %8.3f     %.1e  (%.0fs)'%(seed,rho,m,rho**2*eta,rho*c,rho*d,res,time.time()-t)); sys.stdout.flush()
