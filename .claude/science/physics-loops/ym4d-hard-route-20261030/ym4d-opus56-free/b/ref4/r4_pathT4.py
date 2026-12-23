# Independent test of Lemma T4 for SU(2), w = -1, and a GENERAL slowly varying twisted field F on (Z/m)^2.
# w_tau is found by relaxation of the covariant Dirichlet energy on (Z/m)^2 x {0,..,rho} with w_0 = 1, w_1 = -1
# (start: random).  Reported: rho * max covariant difference along the torus, rho * max step in tau.
import numpy as np, sys, time
def qm(a,b):
    a0,a1,a2,a3=np.moveaxis(a,-1,0); b0,b1,b2,b3=np.moveaxis(b,-1,0)
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2, a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0],-1)
def qc(a): return a*np.array([1,-1,-1,-1.])
def nor(a): return a/np.linalg.norm(a,axis=-1,keepdims=True)
def rot(F,w): return qm(qm(F,w),qc(F))
def qexp(h):
    t=np.linalg.norm(h,axis=-1,keepdims=True); s=np.where(t>1e-12,np.sin(t)/np.maximum(t,1e-300),1.0)
    return np.concatenate([np.cos(t),s*h],-1)
# twist eaters: conjugation by i sigma_1 on axis 1 and by i sigma_2 on axis 2:
S1=np.array([1,1,-1,-1.]); S2=np.array([1,-1,1,-1.])
def field(m,rho,amp,rg,K):
    x1,x2=np.meshgrid(np.arange(m),np.arange(m),indexing='ij')
    H=np.zeros((2,m,m,3))
    for mu in range(2):
        for a in range(3):                 # component a: sign under axis-1 period S1[a+1], under axis-2 period S2[a+1]
            for r in range(6):
                k1=rg.integers(-K,K+1)+(0 if S1[a+1]>0 else .5); k2=rg.integers(-K,K+1)+(0 if S2[a+1]>0 else .5)
                H[mu,...,a]+=rg.normal()*np.cos(2*np.pi*(k1*x1+k2*x2)/m+rg.uniform(0,2*np.pi))
    return qexp(H*amp/rho/np.sqrt(6)), H*amp/rho/np.sqrt(6)
def fwd(w,ax):   # value at x+e_ax with twisted boundary condition (ax = 1,2 for axes of array t,x1,x2)
    s=np.roll(w,-1,axis=ax); idx=[slice(None)]*4; idx[ax]=-1; s[tuple(idx)]=s[tuple(idx)]*(S1 if ax==1 else S2); return s
def bwd(w,ax):
    s=np.roll(w,1,axis=ax); idx=[slice(None)]*4; idx[ax]=0; s[tuple(idx)]=s[tuple(idx)]*(S1 if ax==1 else S2); return s
def run(rho,mf,amp,seed,sweeps,om=1.7):
    rg=np.random.default_rng(seed); m=int(mf*rho); m+=m%2; T=rho
    K=max(1,int(round(mf*0.32)))
    F,H=field(m,rho,amp,rg,K)
    # plaquette
    def f2(A,ax):
        s=np.roll(A,-1,axis=ax-1); ii=[slice(None)]*3; ii[ax-1]=-1; s[tuple(ii)]=s[tuple(ii)]*(S1 if ax==1 else S2); return s
    pl=qm(qm(F[0],f2(F[1],1)),qc(qm(F[1],f2(F[0],2))))
    eta=2*np.sqrt(np.maximum(0,(1-pl[...,0])/2)).max()
    w=nor(rg.normal(size=(T+1,m,m,4))); w[0]=[1,0,0,0]; w[T]=[-1,0,0,0]
    par=(np.add.outer(np.add.outer(np.arange(T+1),np.arange(m)),np.arange(m))%2)
    F1=np.broadcast_to(F[0],(T+1,m,m,4)); F2=np.broadcast_to(F[1],(T+1,m,m,4))
    # transports used for backward neighbours: F(x-e)^(-1)
    def b2(A,ax):
        s=np.roll(A,1,axis=ax-1); ii=[slice(None)]*3; ii[ax-1]=0; s[tuple(ii)]=s[tuple(ii)]*(S1 if ax==1 else S2); return s
    B1=np.broadcast_to(qc(b2(F[0],1)),(T+1,m,m,4)); B2=np.broadcast_to(qc(b2(F[1],2)),(T+1,m,m,4))
    def nb(w):
        s=np.zeros_like(w); s[1:-1]=w[2:]+w[:-2]
        s+=rot(F1,fwd(w,1))+rot(F2,fwd(w,2))+rot(B1,bwd(w,1))+rot(B2,bwd(w,2)); return s
    for it in range(sweeps):
        o=1.0 if (it<20 or it>sweeps-60) else om
        for p in (0,1):
            s=nor(nb(w)); u=nor(w+o*(s-w)) if o!=1.0 else s
            M=(par==p); M[0]=False; M[T]=False
            w=np.where(M[...,None],u,w)
    d1=np.linalg.norm(w-rot(F1,fwd(w,1)),axis=-1).max(); d2=np.linalg.norm(w-rot(F2,fwd(w,2)),axis=-1).max()
    dt=np.linalg.norm(w[1:]-w[:-1],axis=-1).max()
    return m,rho**2*eta,rho*max(d1,d2),rho*dt
if __name__=="__main__":
    print(' rho   m   rho^2 eta   rho*max|cov. difference|   rho*max|tau step|')
    for mf,amp in ((1.0,.6),(2.0,.6),(4.0,.6)):
        for rho in (6,12,24):
            for seed in (1,2):
                t=time.time(); m,e,c,d=run(rho,mf,amp,seed,int(60+14*max(rho,mf*rho/2)))
                print('%4d %4d  %8.3f   %8.3f   %8.3f   (%.0fs)'%(rho,m,e,c,d,time.time()-t)); sys.stdout.flush()
