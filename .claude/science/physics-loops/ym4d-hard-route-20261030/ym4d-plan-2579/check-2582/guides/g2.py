# G2: sign test (26) on the SU(2) Wilson law, periodic L^4, weight exp(beta sum ReTr/2). Float only.
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["OMP_NUM_THREADS"]="1"; os.environ["VECLIB_MAXIMUM_THREADS"]="1"
import numpy as np, sys
rng=np.random.default_rng(2582)
L=6
def mul(a,b):
    a0,a1,a2,a3=np.moveaxis(a,-1,0); b0,b1,b2,b3=np.moveaxis(b,-1,0)
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3,a0*b1+a1*b0+a2*b3-a3*b2,a0*b2-a1*b3+a2*b0+a3*b1,a0*b3+a1*b2-a2*b1+a3*b0],-1)
def conj(a): return a*np.array([1.,-1.,-1.,-1.])
def sh(a,mu,d): return np.roll(a,-d,axis=mu)          # value at x + d mu
def staples(U,mu):
    """list of six h_l with plaquette = u . h_l; order (nu,+),(nu,-) for nu != mu"""
    out={}
    for nu in range(4):
        if nu==mu: continue
        up=mul(mul(sh(U[nu],mu,1),conj(sh(U[mu],nu,1))),conj(U[nu]))
        dn=mul(mul(conj(sh(sh(U[nu],mu,1),nu,-1)),conj(sh(U[mu],nu,-1))),sh(U[nu],nu,-1))
        out[(nu,1)]=conj(up); out[(nu,-1)]=conj(dn)
    return out
par=np.indices((L,)*4).sum(0)%2
def heat(U,beta):
    for mu in range(4):
        for p in (0,1):
            st=staples(U,mu); h=sum(st.values()); m=par==p
            hh=h[m]; H=np.linalg.norm(hh,axis=-1); n=hh/H[:,None]; lam=beta*H
            x=np.empty(len(lam)); todo=np.arange(len(lam))
            while len(todo):                                  # Kennedy-Pendleton
                k=len(todo); r=1-rng.random((3,k)); l=lam[todo]
                d=-(np.log(r[0])+np.cos(2*np.pi*r[1])**2*np.log(r[2]))/l
                ok=(rng.random(k)**2<=1-d/2)&(d<=2)
                x[todo[ok]]=1-d[ok]; todo=todo[~ok]
            v=rng.normal(size=(len(lam),3)); v/=np.linalg.norm(v,axis=-1)[:,None]
            w=np.concatenate([x[:,None],np.sqrt(np.maximum(0,1-x*x))[:,None]*v],1)
            U[mu][m]=mul(w,n)                                # w about identity, times n : u.n = w_0
    U/=np.linalg.norm(U,axis=-1)[...,None]
def ratio(l):                                                # I_2/I_1 by continued fraction
    f=np.zeros_like(l)
    for k in range(int(3*l.max())+60,1,-1): f=1/(2*k/l+f)
    return f
dot=lambda a,b:(a*b).sum(-1)
print("beta  <1-p>*beta  frac(b2K>=.02)  frac(b2K<=-.02)  mean b2K  median|b2K-(27)|  weak-cell fractions (all six defects <= 6/beta)")
for beta in (8.,16.,32.,64.):
    U=np.zeros((4,)+(L,)*4+(4,)); U[...,0]=1
    for _ in range(80): heat(U,beta)
    acc=[];defs=[];wk=[]
    for c in range(25):
        for _ in range(4): heat(U,beta)
        for mu in (1,2,3):
            st=staples(U,mu); h=sum(st.values()); H=np.sqrt(dot(h,h)); n=h/H[...,None]
            R=ratio(beta*H); bt=R/(beta*H); bp=1-3*bt-R*R
            ha=st[(0,1)]; hb=st[(1 if mu!=1 else 2,1)]
            na,nb=dot(n,ha),dot(n,hb); K=bp*na*nb+bt*(dot(ha,hb)-na*nb)
            u=U[mu]; X={k:np.sqrt(beta)*(v-dot(u,v)[...,None]*u) for k,v in st.items()}
            Xb=sum(X.values())/6
            app=1/24+dot(X[(0,1)]-Xb,X[(1 if mu!=1 else 2,1)]-Xb)/6
            D=np.stack([1-dot(u,v) for v in st.values()]); weak=(D.max(0)<=6/beta)
            acc.append(np.stack([beta**2*K,app]).reshape(2,-1)); defs.append(D.mean()); wk.append(weak.ravel())
    A=np.concatenate(acc,1); W=np.concatenate(wk); k,ap=A
    print("%4.0f  %.4f      %.4f          %.4f           %+.4f   %.4f            all %.3f  pos&weak %.4f  neg&weak %.4f"%(beta,beta*np.mean(defs),(k>=.02).mean(),(k<=-.02).mean(),k.mean(),np.median(abs(k-ap)),W.mean(),((k>=.02)&W).mean(),((k<=-.02)&W).mean()))
    sys.stdout.flush()
