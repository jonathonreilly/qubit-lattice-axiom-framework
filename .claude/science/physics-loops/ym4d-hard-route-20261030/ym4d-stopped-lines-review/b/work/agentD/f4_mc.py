# F4: plaquette on n^4 against (2n)^4, SU(2) Wilson, Kennedy-Pendleton heat bath + 1 overrelaxation. Float guide only.
import os,sys,time,math
for o in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","VECLIB_MAXIMUM_THREADS"): os.environ[o]="1"
import numpy as np
def mul(p,q):
    a0,a1,a2,a3=p; b0,b1,b2,b3=q
    return np.stack((a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2, a0*b2+a2*b0+a3*b1-a1*b3, a0*b3+a3*b0+a1*b2-a2*b1))
S=np.array([1,-1,-1,-1],np.float32).reshape(4,1,1,1,1,1)
def dag(p): return p*S
def sh(p,mu,d): return np.roll(p,-d,axis=2+mu)
def staple(U,mu):
    out=0
    for nu in range(4):
        if nu==mu: continue
        a=U[nu]; b=U[mu]
        # links completing the plaquettes: x+mu,nu ; x+nu,mu^ ; x,nu^
        out=out+mul(mul(sh(a,mu,1),dag(sh(b,nu,1))),dag(a))
        am=sh(a,nu,-1); bm=sh(b,nu,-1)
        out=out+mul(mul(dag(sh(am,mu,1)),dag(bm)),am)
    return out
def plaq(U):
    t=0
    for mu in range(4):
        for nu in range(mu+1,4):
            t+=mul(mul(U[mu],sh(U[nu],mu,1)),dag(mul(U[nu],sh(U[mu],nu,1))))[0].mean(axis=(1,2,3,4),dtype=np.float64)
    return t/6
def run(n,reps,beta,tmax,seed):
    rng=np.random.default_rng(seed); shp=(reps,)+(n,)*4
    U=[np.zeros((4,)+shp,np.float32) for _ in range(4)]
    for u in U: u[0]=1
    par=np.indices((n,)*4).sum(0)%2
    masks=[np.broadcast_to(par==p,shp) for p in (0,1)]
    t0=time.time(); meas=[]; sw=0
    while time.time()-t0<tmax:
        for mu in range(4):
            for m in masks:
                V=staple(U,mu)[:,m]; k=np.sqrt((V*V).sum(0)); Vh=V/k; bk=beta*k
                N=k.size; x0=np.empty(N,np.float32); todo=np.arange(N)
                while todo.size:
                    r=1-rng.random((4,todo.size),np.float32); b=bk[todo]
                    lam=-(np.log(r[0])+np.cos(2*np.pi*r[1])**2*np.log(r[2]))/(b)
                    ok=r[3]**2<=1-lam/2
                    x0[todo[ok]]=1-lam[ok]; todo=todo[~ok]
                v=rng.normal(size=(3,N)).astype(np.float32); v*=np.sqrt(np.maximum(0,1-x0*x0))/np.sqrt((v*v).sum(0))
                X=np.concatenate((x0[None],v)); Vd=Vh*np.array([1,-1,-1,-1],np.float32)[:,None]
                Unew=mul(X,Vd); Unew/=np.sqrt((Unew*Unew).sum(0)); U[mu][:,m]=Unew
        for mu in range(4):
            for m in masks:
                V=staple(U,mu)[:,m]; Vd=V/np.sqrt((V*V).sum(0))*np.array([1,-1,-1,-1],np.float32)[:,None]
                Ud=U[mu][:,m]*np.array([1,-1,-1,-1],np.float32)[:,None]
                Un=mul(mul(Vd,Ud),Vd); U[mu][:,m]=Un/np.sqrt((Un*Un).sum(0))
        sw+=1
        if sw>60: meas.append(plaq(U).mean())
    m=np.array(meas); B=max(1,len(m)//20); bl=m[:B*20].reshape(20,B).mean(1)
    return sw,m.mean(),bl.std(ddof=1)/math.sqrt(20)
beta=float(sys.argv[1]); T=float(sys.argv[2])
a=run(4,16,beta,T,1); b=run(8,1,beta,T,2)
print("beta",beta,"4^4:",a,"8^4:",b,"diff P(4)-P(8) = %.5f +- %.5f"%(a[1]-b[1],math.hypot(a[2],b[2])))
