# referee 6: independent construction of Lemmas T4 and T5 (section 12.6) for SU(n), n=2,3, on a tube with a twisted thin torus.
# usage: vortex6.py n k rho m seed
import sys, numpy as np
n,k,rho,m,seed=[int(a) for a in sys.argv[1:6]]
rng=np.random.default_rng(seed)
L=int(2.4*rho)+6            # open box in the (0,3) plane, tube r<=1.2 rho inside
I=np.eye(n,dtype=complex)
z=np.exp(2j*np.pi/n)
if n==2:
    Pm=np.array([[1j,0],[0,-1j]]); Qm=np.array([[0,1],[-1,0]],dtype=complex)
else:
    Pm=np.diag([1,z,z**2]).astype(complex); Qm=np.roll(np.eye(3),1,axis=0).astype(complex)
zz=(Pm@Qm@Pm.conj().T@Qm.conj().T)[0,0]      # Pm Qm = zz Qm Pm
dag=lambda A:np.conj(np.swapaxes(A,-1,-2))
def exph(H):   # exp(i H), H hermitian
    w,v=np.linalg.eigh(H); return (v*np.exp(1j*w)[...,None,:])@dag(v)
def logu(V):   # hermitian H with V=exp(iH), angles < pi/2
    H=(V-dag(V))/2j; w,v=np.linalg.eigh(H); return (v*np.arcsin(np.clip(w,-1,1))[...,None,:])@dag(v)
def tl(H): return H-np.trace(H,axis1=-2,axis2=-1)[...,None,None]*I/n
# site array order: x0,x1,x2,x3 ; links U[mu]
sh=(L,m,m,L)
def flat():
    U=np.zeros((4,)+sh+(n,n),dtype=complex); U[...]=I
    U[1][:,m-1,:,:]=Pm; U[2][:,:,m-1,:]=Qm
    return U
def shift(A,mu): return np.roll(A,-1,axis=mu)
def plaq(U,mu,nu,twist=True):
    W=U[mu]@shift(U[nu],mu)@dag(shift(U[mu],nu))@dag(U[nu])
    if twist and (mu,nu)==(1,2): W[:,m-1,m-1,:]=W[:,m-1,m-1,:]*np.conj(zz)
    return W
def valid(mu,nu):   # plaquettes inside the open box
    v=np.ones(sh,bool)
    for a in (mu,nu):
        if a==0: v[L-1]=False
        if a==3: v[...,L-1]=False
    return v
def smooth(U,steps,eps=0.1):
    for _ in range(steps):
        inc=np.zeros_like(U)
        for mu in range(4):
            for nu in range(mu+1,4):
                W=plaq(U,mu,nu); H=(W-dag(W))/2j; H=tl(H); H[~valid(mu,nu)]=0
                # W based at x: links mu at x (+), nu at x+mu (+), mu at x+nu (-), nu at x (-)
                inc[mu]+=H
                inc[nu]-=H
                # link nu at x+mu: V based at x+mu = U_mu^+ W U_mu
                T=dag(U[mu])@H@U[mu]; inc[nu]+=np.roll(T,1,axis=mu)
                T=dag(U[nu])@H@U[nu]; inc[mu]-=np.roll(T,1,axis=nu)
        for mu in range(4): U[mu]=exph(-eps*inc[mu])@U[mu]
    return U
def dist(W): # operator norm distance from 1
    return np.linalg.norm(W-I,axis=(-2,-1))
def maxpl(U,mask=None):
    b=0
    for mu in range(4):
        for nu in range(mu+1,4):
            d=dist(plaq(U,mu,nu)); v=valid(mu,nu)
            if mask is not None: v&=mask
            b=max(b,d[v].max())
    return b
# --- typical field U and its smoothing F, with rho^2 eta = 1 (largest plaquette of F)
sig=0.05
for it in range(4):
    U=flat(); r2=np.random.default_rng(seed)
    for mu in range(4):
        X=r2.normal(size=sh+(n,n))+1j*r2.normal(size=sh+(n,n)); X=tl((X+dag(X))/2)
        U[mu]=exph(sig*X)@U[mu]
    F=smooth(U.copy(),12)
    eta=maxpl(F)
    if abs(eta*rho**2-1)<.03: break
    sig*=1/(eta*rho**2)
qmax=max(np.linalg.norm(logu(U[mu]@dag(F[mu])),axis=(-2,-1)).max() for mu in range(4))
print("n",n,"k",k,"rho",rho,"m",m,"sigma",round(sig,4),"rho^2 eta",round(eta*rho**2,3),"max |q|",round(qmax,3),"max plaq U",round(maxpl(U),3))
# --- Lemma T4 on the thin torus over the corner y0
c=L//2; y0=(c,c); p=(c+.5,c+.5)
f1=F[1][c,:,:,c]; f2=F[2][c,:,:,c]      # links on (Z/m)^2
kk=max(1,m//rho); cuts=[(m*i)//kk for i in range(kk+1)]
def vec(P):
    w,v=np.linalg.eigh(P); return v[:,-1]
def geod(u,v,t):
    s=np.vdot(u,v); 
    if abs(s)>1e-14: v=v*np.conj(s)/abs(s)
    th=np.arccos(min(1,abs(s)))
    if th<1e-9: return u
    return (np.sin((1-t)*th)*u+np.sin(t*th)*v)/np.sin(th)
Pr=np.zeros((m,m,n,n),complex); done=np.zeros((m,m),bool)
def rnd():
    v=rng.normal(size=n)+1j*rng.normal(size=n); return v/np.linalg.norm(v)
for a in cuts[:-1]:
    for b in cuts[:-1]:
        v=rnd(); Pr[a,b]=np.outer(v,v.conj()); done[a,b]=True
def edge(a,b,axis,q):
    T=I.copy(); Ts=[T]
    for i in range(q):
        x=((a+i)%m,b) if axis==1 else (a,(b+i)%m)
        T=T@(f1[x] if axis==1 else f2[x]); Ts.append(T)
    e=((a+q)%m,b) if axis==1 else (a,(b+q)%m)
    u=vec(Pr[a,b]); v=vec(Ts[q]@Pr[e]@dag(Ts[q]))
    for i in range(1,q):
        x=((a+i)%m,b) if axis==1 else (a,(b+i)%m)
        w=dag(Ts[i])@geod(u,v,i/q); Pr[x]=np.outer(w,w.conj()); done[x]=True
for i in range(kk):
    for j in range(kk):
        edge(cuts[i],cuts[j],1,cuts[i+1]-cuts[i]); edge(cuts[i],cuts[j],2,cuts[j+1]-cuts[j])
dmin=9
for i in range(kk):
    for j in range(kk):
        a,b=cuts[i],cuts[j]; q1,q2=cuts[i+1]-a,cuts[j+1]-b
        T=np.zeros((q1+1,q2+1,n,n),complex); T[0,0]=I
        for s in range(q1): T[s+1,0]=T[s,0]@f1[(a+s)%m,b%m]
        for s in range(q1+1):
            for t in range(q2): T[s,t+1]=T[s,t]@f2[(a+s)%m,(b+t)%m]
        bd={}
        for s in range(q1+1):
            for t in range(q2+1):
                if s in (0,q1) or t in (0,q2):
                    x=((a+s)%m,(b+t)%m); bd[(s,t)]=T[s,t]@Pr[x]@dag(T[s,t])
        best=None
        for _ in range(400):
            v=rnd(); val=min(np.linalg.norm(Q@v) for Q in bd.values())
            if best is None or val>best[0]: best=(val,v)
        dmin=min(dmin,best[0]); av=best[1]
        for s in range(1,q1):
            for t in range(1,q2):
                X,Y=s/q1-.5,t/q2-.5; r=2*max(abs(X),abs(Y))
                if r<1e-12: w=av
                else:
                    X1,Y1=(X/r+.5)*q1,(Y/r+.5)*q2
                    if abs(abs(X/r)-.5)<1e-9:
                        s0=int(round(X1)); t0=min(int(np.floor(Y1+1e-12)),q2-1); fr=Y1-t0; A,Bm=bd[(s0,t0)],bd[(s0,t0+1)]
                    else:
                        t0=int(round(Y1)); s0=min(int(np.floor(X1+1e-12)),q1-1); fr=X1-s0; A,Bm=bd[(s0,t0)],bd[(s0+1,t0)]
                    uu=geod(vec(A),vec(Bm),fr); pv=uu*np.vdot(uu,av); w=(1-r)*av+r*pv/np.linalg.norm(pv); w=w/np.linalg.norm(w)
                u2=dag(T[s,t])@w; x=((a+s)%m,(b+t)%m); Pr[x]=np.outer(u2,u2.conj()); done[x]=True
assert done.all()
cd=max(np.linalg.norm(Pr-f1@np.roll(Pr,-1,0)@dag(f1),axis=(-2,-1)).max(),np.linalg.norm(Pr-f2@np.roll(Pr,-1,1)@dag(f2),axis=(-2,-1)).max())
print("T4: delta_n",round(dmin,3),"rho * max covariant difference of P",round(cd*rho,3))
# --- extension by transport: along axis 0 to x0=c, then along axis 3 to x3=c
PP=np.zeros(sh+(n,n),complex); PP[c,:,:,c]=Pr
for x3 in range(c,L-1): PP[c,:,:,x3+1]=dag(F[3][c,:,:,x3])@PP[c,:,:,x3]@F[3][c,:,:,x3]
for x3 in range(c,0,-1): PP[c,:,:,x3-1]=F[3][c,:,:,x3-1]@PP[c,:,:,x3]@dag(F[3][c,:,:,x3-1])
for x0 in range(c,L-1): PP[x0+1]=dag(F[0][x0])@PP[x0]@F[0][x0]
for x0 in range(c,0,-1): PP[x0-1]=F[0][x0-1]@PP[x0]@dag(F[0][x0-1])
X0,X3=np.meshgrid(np.arange(L)-p[0],np.arange(L)-p[1],indexing='ij')
R=np.hypot(X0,X3); ang=(np.arctan2(X3,X0)/(2*np.pi))%1.0
R4=np.broadcast_to(R[:,None,None,:],sh); A4=np.broadcast_to(ang[:,None,None,:],sh)
wz=np.exp(2j*np.pi*k/n)
g=np.exp(2j*np.pi*k*A4/n)[...,None,None]*(I+(np.exp(-2j*np.pi*k*A4)-1)[...,None,None]*PP)
print("det g -1:",abs(np.linalg.det(g)-1).max())
cen=np.ones((4,)+sh,complex); cross=(X0>0)&(X3<0)&(X3+1>0); cen[3][np.broadcast_to(cross[:,None,None,:],sh)]=np.conj(wz)
tube=(R4<=1.2*rho)
def lk(mu): # links whose both ends are in the open box and tube, start with r>=rho/4
    v=tube&np.roll(tube,-1,mu)
    if mu==0: v=v.copy(); v[L-1]=False
    if mu==3: v=v.copy(); v[...,L-1]=False
    return v
ramp=lambda x: np.clip(x,0,1)
chi=ramp((R4-rho/3)/(rho/2-rho/3)); chp=ramp((R4-.6*rho)/(.3*rho))
Fv=F.copy(); Uv=F.copy(); bmax=0
V=U.copy(); Vf=F.copy(); inn=(R4<.9*rho)
gi=np.where(inn[...,None,None],I,dag(g))
err=0
for mu in range(4):
    v=lk(mu); b=np.zeros(sh+(n,n),complex)
    W=g@(cen[mu][...,None,None]*F[mu])@dag(np.roll(g,-1,mu))@dag(F[mu])
    sel=v&(R4>=rho/4)
    b[sel]=logu(W[sel]); bmax=max(bmax,np.linalg.norm(b[sel],axis=(-2,-1)).max())
    Fv[mu][v]=(exph(chi[...,None,None]*b)@F[mu])[v]
    q=logu(U[mu]@dag(F[mu]))
    Uv[mu]=exph(chp[...,None,None]*(g@q@dag(g)))@Fv[mu]
    v2=v&(inn|np.roll(inn,-1,mu))
    N=gi@(np.conj(cen[mu])[...,None,None]*Uv[mu])@dag(np.roll(gi,-1,mu))
    NF=gi@(np.conj(cen[mu])[...,None,None]*Fv[mu])@dag(np.roll(gi,-1,mu))
    # consistency: in the tube, links with both ends r>=.9rho: formula gives U
    v3=v&~inn&~np.roll(inn,-1,mu)
    err=max(err,np.linalg.norm(N[v3]-U[mu][v3],axis=(-2,-1)).max())
    V[mu][v2]=N[v2]; Vf[mu][v2]=NF[v2]
print("rho*max|b|",round(bmax*rho,3),"| formula for V equals U for r>=.9rho: error",err)
def pls(U,what):
    big=0; at={}
    for mu in range(4):
        for nu in range(mu+1,4):
            W=plaq(U,mu,nu); v=valid(mu,nu)
            allin=tube&np.roll(tube,-1,mu)&np.roll(tube,-1,nu)&np.roll(np.roll(tube,-1,mu),-1,nu); v&=allin
            if (mu,nu)==(0,3):
                pp=np.zeros(sh,bool); pp[c,:,:,c]=True
                at['p']=W[c,:,:,c]; v=v&~pp
            big=max(big,dist(W)[v].max())
    return big,at['p']
b,wp=pls(Fv,"F^v")
print("F^v: rho^2 * largest plaquette distance (p excluded)",round(b*rho**2,3),"; at p",round(dist(wp).max()*rho**2,3))
b,wp=pls(Vf,"V without fluctuations")
print("smooth part of V: rho^2*max away from p",round(b*rho**2,3),"; over p: dist to w",round(np.linalg.norm(wp-wz*I,axis=(-2,-1)).max(),4),"to w^-1",round(np.linalg.norm(wp-np.conj(wz)*I,axis=(-2,-1)).max(),4))
b,wp=pls(V,"V")
tw=min(np.linalg.norm(wp-wz*I,axis=(-2,-1)).max(),np.linalg.norm(wp-np.conj(wz)*I,axis=(-2,-1)).max())
print("V with fluctuations: max plaquette away from p",round(b,3),"over p (after twist)",round(tw,3),"; U:",round(maxpl(U),3))
