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
L=14; s=12; beta=12.; par=np.indices((L,)*4).sum(0)%2
co=np.indices((L,)*4); inside=np.all((co>=1)&(co<=s),axis=0)
free=np.stack([inside&np.roll(inside,-1,axis=mu) for mu in range(4)])
print("free links",int(free.sum()),"expected 4(s-1)s^3 =",4*(s-1)*s**3)
def heatbox(U,beta):
    for mu in range(4):
        for p in (0,1):
            m=(par==p)&free[mu]
            h=sum(staples(U,mu).values()); hh=h[m]; H=np.linalg.norm(hh,axis=-1); n=hh/H[:,None]; lam=beta*H
            x=np.empty(len(lam)); todo=np.arange(len(lam))
            while len(todo):
                k=len(todo); r=1-rng.random((3,k)); l=lam[todo]
                d=-(np.log(r[0])+np.cos(2*np.pi*r[1])**2*np.log(r[2]))/l
                ok=(rng.random(k)**2<=1-d/2)&(d<=2)
                x[todo[ok]]=1-d[ok]; todo=todo[~ok]
            v=rng.normal(size=(len(lam),3)); v/=np.linalg.norm(v,axis=-1)[:,None]
            U[mu][m]=mul(np.concatenate([x[:,None],np.sqrt(np.maximum(0,1-x*x))[:,None]*v],1),n)
    U/=np.linalg.norm(U,axis=-1)[...,None]
U=rng.normal(size=(4,)+(L,)*4+(4,)); U/=np.linalg.norm(U,axis=-1)[...,None]
for mu in range(4): U[mu][free[mu]]=np.array([1.,0,0,0])        # cold start inside, Haar outside
core=np.all((co>=1+4)&(co<=s-4),axis=0)
print("core base points",int(core.sum()))
K_=[];D_=[]
for sweep in range(220):
    heatbox(U,beta)
    if sweep>=100 and sweep%6==0:
        for mu in (1,2,3):
            st=staples(U,mu); h=sum(st.values()); H=np.sqrt(dot(h,h)); n=h/H[...,None]
            R=ratio(beta*H); bt=R/(beta*H); bp=1-3*bt-R*R
            ha=st[(0,1)]; hb=st[(1 if mu!=1 else 2,1)]; na,nb=dot(n,ha),dot(n,hb)
            K=beta**2*(bp*na*nb+bt*(dot(ha,hb)-na*nb))
            D=np.stack([1-dot(U[mu],v) for v in st.values()])
            K_.append(K[core]); D_.append(D[:,core].ravel())
k=np.concatenate(K_); d=np.concatenate(D_)
print("beta=s=12, Haar exterior: beta<1-p> core %.3f   frac(b2K>=.02) %.4f   frac(b2K<=-.02) %.4f   samples %d"%(beta*d.mean(),(k>=.02).mean(),(k<=-.02).mean(),len(k)))
