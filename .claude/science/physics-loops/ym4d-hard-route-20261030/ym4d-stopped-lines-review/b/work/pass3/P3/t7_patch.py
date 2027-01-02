# Own check of three constants of test T7: relax the SU(2) slab whose far end slice is the vacuum with a 2x2 patch of parallel links -1.
# Links are quaternions (..,4). Slices t=0..T fixed at both ends. Action = sum (1 - Re plaquette).
import numpy as np, sys
def mul(x,y):
    a0,a1,a2,a3=np.moveaxis(x,-1,0); b0,b1,b2,b3=np.moveaxis(y,-1,0)
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2, a0*b2+a2*b0+a3*b1-a1*b3, a0*b3+a3*b0+a1*b2-a2*b1],-1)
def dag(x):
    y=x.copy(); y[...,1:]*=-1; return y
def sh(x,m,d):   # value at site + d*m_hat ; axes 0=t,1..3 space
    return np.roll(x,-d,axis=m)
def run(n,T,rho,seed,sweeps,om=1.8,both=False,relslice=False):
    rng=np.random.default_rng(seed)
    U=np.zeros((T+1,n,n,n,4,4)); U[...,0]=1.0
    pin=np.zeros((T+1,n,n,n,4),bool)
    pin[0]=True; pin[T]=True; pin[T,...,0]=True
    U[T,0,:rho,:rho,1]=np.array([-1.0,0,0,0])
    eps=rng.normal(size=U.shape)*0.02; eps[...,0]=1
    eps/=np.linalg.norm(eps,axis=-1,keepdims=True)
    free=~pin; free[T,...,0]=False; free[0,...,0]=True   # temporal links live on t=0..T-1
    V=mul(eps,U); U[free]=V[free]
    par=np.indices((T+1,n,n,n)).sum(0)%2
    def staple(m):
        r=np.zeros(U.shape[:4]+(4,))
        for k in range(4):
            if k==m: continue
            Uk=U[...,k,:]; Um=U[...,m,:]
            # forward: U_m(x) U_k(x+m) U_m(x+k)^+ U_k(x)^+
            f=mul(mul(sh(Uk,m,1),dag(sh(Um,k,1))),dag(Uk))
            # backward: U_m(x) U_k(x+m-k)^+ U_m(x-k)^+ U_k(x-k)
            Ukm=sh(Uk,k,-1); b=mul(mul(dag(sh(Ukm,m,1)),dag(sh(Um,k,-1))),Ukm)
            if k==0:   # time is not periodic: no temporal plaquette above t=T or below t=0
                f[T]=0; b[0]=0
            r+=f+b
        return r
    for s in range(sweeps):
        mx=0
        for m in range(4):
            for p in (0,1):
                S=staple(m); nr=np.linalg.norm(S,axis=-1,keepdims=True)
                w=dag(S)/np.maximum(nr,1e-14)
                cur=U[...,m,:]; d=mul(w,dag(cur)); c=np.clip(d[...,0],-1,1); sn=np.linalg.norm(d[...,1:],axis=-1)
                th=np.arctan2(sn,c); q=1.0 if s<30 else om
                g=np.zeros_like(d); g[...,0]=np.cos(q*th); g[...,1:]=d[...,1:]*(np.sin(q*th)/np.maximum(sn,1e-300))[...,None]
                new=mul(g,cur); new/=np.linalg.norm(new,axis=-1,keepdims=True)
                msk=free[...,m]&(par==p); cur=cur.copy(); cur[msk]=new[msk]; U[...,m,:]=cur
                if msk.any(): mx=max(mx,th[msk].max())
        if mx<1e-9: break
    Sfree=0.0; Send=0.0
    for m in range(1,4):
        for k in range(m+1,4):
            P=mul(mul(U[...,m,:],sh(U[...,k,:],m,1)),mul(dag(sh(U[...,m,:],k,1)),dag(U[...,k,:])))[...,0]
            Sfree+=(1-P[1:T]).sum(); Send+=(1-P[T]).sum()
    Stemp=0.0
    for k in range(1,4):
        P=mul(mul(U[...,0,:],sh(U[...,k,:],0,1)),mul(dag(sh(U[...,0,:],k,1)),dag(U[...,k,:])))
        Stemp+=(1-P[:T,...,0]).sum()
    # hop angles at the patch links
    P=mul(mul(U[...,0,:],sh(U[...,1,:],0,1)),mul(dag(sh(U[...,0,:],1,1)),dag(U[...,1,:])))
    ang=[np.arccos(np.clip(P[t,0,0,0,0],-1,1)) for t in range(T-1,-1,-1)]
    u=P[T-1,0,:rho,:rho,1:].reshape(-1,3); 
    return Sfree+Stemp,Send,s+1,mx,ang,u
for n,T,rho in ((8,6,2),(8,6,1),(8,4,2),(8,6,3)):
    out=[]
    for seed in (1,2,3):
        S,Se,it,mx,ang,u=run(n,T,rho,seed,1500)
        out.append(S)
        print("n=%d T=%d rho=%d seed=%d: S(free part)=%.4f, spatial plaquettes of the end slice=%.1f, sweeps=%d, max step=%.1e"%(n,T,rho,seed,S,Se,it,mx))
        print("    hop angles from the pin:"," ".join("%.3f"%a for a in ang),"| |Im| of the first hop per patch link:"," ".join("%.3f"%np.linalg.norm(v) for v in u))
        sys.stdout.flush()
